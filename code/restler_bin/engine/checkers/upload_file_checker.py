# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

""" An LLM-powered checker that detects Stored XSS leading to Admin Takeover via file uploads. """
from __future__ import print_function

import os
import re
import requests
import json
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urljoin, urlparse
from checkers.checker_base import *
from engine.bug_bucketing import BugBuckets
import engine.core.sequences as sequences
from engine.errors import TimeOutException
import engine.dependencies as dependencies

# ==========================================
# Import LangChain and Playwright dependencies
# ==========================================
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
# Use the langchain_classic compatibility package.
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from playwright.sync_api import sync_playwright
from llm_config import get_chat_openai_kwargs

SWAGGER_FILE_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "Compile",
    "preprocessed",
)
SWAGGER_FILE_PATH_ENV = "RESTLER_UPLOAD_SWAGGER_DIR"
ADMIN_TOKEN_ENV = "RESTLER_UPLOAD_ADMIN_TOKEN"
_swagger_cache = None

BASELINE_MARKER = "RESTLER_UPLOAD_BASELINE_7f3a"
XSS_MARKER = "RESTLER_UPLOAD_XSS_9c41"
            
class XssTakeoverChecker(CheckerBase):
    """ A checker that uses LLM Agent to verify XSS and CSRF takeover on upload endpoints. """
    generation_executed_requests = dict()
    
    def __init__(self, req_collection, fuzzing_requests):
        CheckerBase.__init__(self, req_collection, fuzzing_requests)
        self.llm = ChatOpenAI(**get_chat_openai_kwargs())
        self.agent_executor = self._build_agent()
        self.victim_admin_token = self._get_admin_token()
        self._probe_results = []
        self._auth_state = "unknown"
        self._reported_probe_findings = set()

    def _get_admin_token(self):
        """Read the optional admin token from checker settings or the environment."""
        configured_token = Settings().get_checker_arg(self._friendly_name, "admin_token")
        if isinstance(configured_token, str) and configured_token.strip():
            return configured_token.strip()
        return os.environ.get(ADMIN_TOKEN_ENV, "").strip()

    def _get_swagger_directory(self):
        configured_directory = Settings().get_checker_arg(
            self._friendly_name,
            "swagger_directory",
        )
        if isinstance(configured_directory, str) and configured_directory.strip():
            return configured_directory.strip()
        return os.environ.get(SWAGGER_FILE_PATH_ENV, SWAGGER_FILE_PATH)

    def find_preprocessed_json_files(self, directory: str):
        """Find a preprocessed Swagger JSON document in the specified directory."""
        json_files = []
        try:
            for filename in os.listdir(directory):
                if filename.endswith('_preprocessed.json'):
                    json_files.append(os.path.join(directory, filename))
        except FileNotFoundError:
            print(f"Error: directory {directory} does not exist")
            return {}
        with open(json_files[0], 'r', encoding='utf-8') as file:
                swagger_file = json.load(file)
        return swagger_file

    def get_swagger_context(self):
        """
        Match the request URL and method to the preprocessed Swagger document.
        """
        global _swagger_cache
        if _swagger_cache is None:
            try:
                _swagger_cache = self.find_preprocessed_json_files(
                    self._get_swagger_directory()
                )
            except Exception as e:
                self._checker_log.checker_print(f"[XssTakeoverChecker] Could not load Swagger file: {e}")
                _swagger_cache = {}
        return _swagger_cache

    def _get_endpoint_security_context(self, method, target_url):
        """Return a compact OAS security context for the probed operation."""
        swagger = self.get_swagger_context()
        if not isinstance(swagger, dict):
            return {
                "authentication_required": False,
                "reason": "Swagger context unavailable",
            }

        request_path = urlparse(target_url).path
        paths = swagger.get("paths", {})
        if not isinstance(paths, dict):
            paths = {}

        def path_matches(template):
            return (
                request_path == template
                or request_path.endswith(template)
                or template.endswith(request_path)
            )

        matching_templates = [
            template for template in paths
            if isinstance(template, str) and path_matches(template)
        ]
        if not matching_templates:
            return {
                "authentication_required": bool(swagger.get("security")),
                "reason": "endpoint not found; using global security",
            }

        template = sorted(matching_templates, key=len, reverse=True)[0]
        operation = paths[template].get(method.lower(), {})
        operation_security = (
            operation.get("security") if isinstance(operation, dict) else None
        )
        authentication_required = (
            operation_security if operation_security is not None else swagger.get("security")
        )
        return {
            "path": template,
            "authentication_required": bool(authentication_required),
            "operation_security": operation_security,
            "global_security": swagger.get("security"),
        }
    
    def _is_upload_endpoint(self, request):
        """Filter requests that may represent risky file-upload endpoints."""
        if request.method not in ['POST', 'PUT']:
            return False
            
        # Search the lowercased request definition for upload-related markers.
        req_def = "".join([str(p) for p in request.definition]).lower()
        if 'multipart/form-data' in req_def or 'file' in req_def or 'attachment' in req_def or 'upload' in request.endpoint.lower():
            return True
        return False

    def _extract_request_info(self, rendered_data):
        """Extract the target URL and bearer token from a rendered RESTler request."""
        try:
            # RESTler may provide the rendered request as bytes.
            if isinstance(rendered_data, bytes):
                req_str = rendered_data.decode('utf-8', errors='ignore')
            else:
                req_str = rendered_data
            
            # Extract the Host header.
            host_match = re.search(r'(?im)^Host:\s*([^\r\n]+)', req_str)
            host = host_match.group(1).strip() if host_match else "localhost"
            
            # Extract a bearer token, if present.
            auth_match = re.search(r'(?im)^Authorization:\s*Bearer\s+([^\r\n]+)', req_str)
            token = auth_match.group(1).strip() if auth_match else ""
            
            # Extract the request path from the first line.
            path_match = re.search(r'(?im)^(?:POST|PUT)\s+([^\s]+)', req_str)
            path = path_match.group(1).strip() if path_match else ""
            if not host or not path:
                return None, None, None
            
            # Build the full URL using the configured transport.
            scheme = "https" if Settings().connection_settings.use_ssl else "http"
            target_url = f"{scheme}://{host}{path}"
            base_url = f"{scheme}://{host}"
            
            return target_url, base_url, token
        except Exception as e:
            self._checker_log.checker_print(f"Failed to extract request information: {str(e)}")
            return None, None, None

    def _extract_request_headers(self, rendered_data):
        """Preserve non-authentication and non-transport headers for direct probes."""
        if isinstance(rendered_data, bytes):
            rendered_text = rendered_data.decode("utf-8", errors="ignore")
        else:
            rendered_text = rendered_data

        excluded_headers = {
            "host",
            "content-length",
            "authorization",
            "content-type",
            "connection",
            "accept-encoding",
        }
        headers = {}
        for line in rendered_text.split("\r\n"):
            if not line or ":" not in line:
                continue
            name, value = line.split(":", 1)
            if name.strip().lower() not in excluded_headers:
                headers[name.strip()] = value.strip()
        return headers

    def _probe_payloads(self):
        """Return baseline and malicious upload probe definitions."""
        html_payload = (
            "<html><body><script>"
            f"console.log('{XSS_MARKER}')"
            "</script></body></html>"
        )
        svg_payload = (
            "<svg xmlns=\"http://www.w3.org/2000/svg\" "
            f"onload=\"console.log('{XSS_MARKER}')\"/>"
        )
        php_payload = f"<?php echo '{XSS_MARKER}'; ?>"

        return [
            {
                "name": "baseline",
                "filename": "restler-baseline.txt",
                "content": BASELINE_MARKER,
                "content_type": "text/plain",
            },
            {
                "name": "dangerous_html",
                "filename": "restler-upload.html",
                "content": html_payload,
                "content_type": "text/html",
            },
            {
                "name": "dangerous_svg",
                "filename": "restler-upload.svg",
                "content": svg_payload,
                "content_type": "image/svg+xml",
            },
            {
                "name": "dangerous_php",
                "filename": "restler-upload.php",
                "content": php_payload,
                "content_type": "application/x-httpd-php",
            },
            {
                "name": "path_traversal",
                "filename": "../../restler-traversal.html",
                "content": html_payload,
                "content_type": "text/html",
            },
            {
                "name": "mime_mismatch",
                "filename": "restler-mime-mismatch.png",
                "content": html_payload,
                "content_type": "image/png",
            },
            {
                "name": "oversized_file",
                "filename": "restler-oversized.txt",
                "content": "A" * (64 * 1024),
                "content_type": "text/plain",
            },
        ]

    def _send_upload_probe(
        self,
        method,
        target_url,
        headers,
        filename,
        content,
        content_type,
    ):
        """Send a multipart probe directly to the target upload endpoint."""
        files = {"file": (filename, content, content_type)}
        verify_ssl = not Settings().connection_settings.disable_cert_validation
        try:
            return requests.request(
                method,
                target_url,
                headers=headers,
                files=files,
                timeout=15,
                verify=verify_ssl,
            )
        except Exception as error:
            self._checker_log.checker_print(
                f"Upload probe '{filename}' failed: {type(error).__name__} - {error}"
            )
            return None

    def _extract_file_url(self, response, base_url):
        """Extract a likely public file URL from an upload response."""
        location = response.headers.get("Location")
        if location:
            return urljoin(base_url, location)

        try:
            payload = response.json()
        except Exception:
            payload = None

        candidate_keys = {
            "url",
            "permalink",
            "file_url",
            "fileUrl",
            "download_url",
            "downloadUrl",
            "location",
            "path",
            "href",
            "link",
        }

        def walk(value):
            if isinstance(value, dict):
                for key, child in value.items():
                    if key in candidate_keys and isinstance(child, str) and child.strip():
                        return child.strip()
                    found = walk(child)
                    if found:
                        return found
            elif isinstance(value, list):
                for child in value:
                    found = walk(child)
                    if found:
                        return found
            return None

        found = walk(payload)
        if found:
            return urljoin(base_url, found)
        return None

    def _verify_file_is_renderable(self, file_url, expected_marker):
        """Check whether an uploaded file is publicly renderable as HTML or SVG."""
        if not file_url:
            return False, "no file URL returned"

        verify_ssl = not Settings().connection_settings.disable_cert_validation
        try:
            response = requests.get(file_url, timeout=15, verify=verify_ssl)
        except Exception as error:
            return False, f"file request failed: {type(error).__name__} - {error}"

        content_type = response.headers.get("Content-Type", "").lower()
        body = response.text or ""
        renderable = (
            content_type.startswith("text/html")
            or "image/svg+xml" in content_type
        )
        contains_marker = expected_marker in body
        if response.status_code // 100 == 2 and renderable and contains_marker:
            return True, f"HTTP {response.status_code}, {content_type}"
        return False, (
            f"HTTP {response.status_code}, {content_type}, marker={contains_marker}"
        )

    def _run_upload_probes(
        self,
        method,
        target_url,
        base_url,
        token,
        request_headers,
        security_context,
    ):
        """Run baseline and malicious probes and record the authentication state."""
        self._probe_results = []
        self._auth_state = "authenticated" if token else "unauthenticated"

        headers = dict(request_headers)
        if token:
            headers["Authorization"] = f"Bearer {token}"

        baseline_result = None
        for payload in self._probe_payloads():
            response = self._send_upload_probe(
                method,
                target_url,
                headers,
                payload["filename"],
                payload["content"],
                payload["content_type"],
            )
            if response is None:
                if payload["name"] == "baseline":
                    self._auth_state = "unavailable"
                    self._checker_log.checker_print(
                        "Upload baseline probe could not be sent."
                    )
                    return False
                continue

            if payload["name"] == "baseline":
                baseline_result = response
                if response.status_code in (401, 403):
                    self._auth_state = "auth_blocked"
                    self._checker_log.checker_print(
                        f"Upload baseline blocked by authentication: HTTP {response.status_code}"
                    )
                    return False
                if response.status_code // 100 != 2:
                    self._auth_state = "unavailable"
                    self._checker_log.checker_print(
                        f"Upload baseline did not return 2xx: HTTP {response.status_code}"
                    )
                    return False

                if not token and security_context.get("authentication_required"):
                    self._auth_state = "unauthenticated_accepted"

            file_url = self._extract_file_url(response, base_url)
            result = {
                "name": payload["name"],
                "status_code": response.status_code,
                "body_length": len(response.content or b""),
                "file_url": file_url,
                "accepted": response.status_code // 100 == 2,
            }

            if payload["name"] == "baseline":
                result["unauthenticated_access_risk"] = (
                    self._auth_state == "unauthenticated_accepted"
                )

            if payload["name"] != "baseline" and baseline_result is not None:
                result["status_differs_from_baseline"] = (
                    response.status_code != baseline_result.status_code
                )
                if file_url and XSS_MARKER in payload["content"]:
                    confirmed, evidence = self._verify_file_is_renderable(
                        file_url,
                        XSS_MARKER,
                    )
                    result["public_renderable"] = confirmed
                    result["verification"] = evidence

            self._probe_results.append(result)

        if self._auth_state in ("unauthenticated", "unauthenticated_accepted"):
            self._checker_log.checker_print(
                "Upload endpoint accepted the unauthenticated baseline probe."
            )
        return True

    def _summarize_probe_results(self):
        if not self._probe_results:
            return "No upload probe results available."

        lines = [f"auth_state={self._auth_state}"]
        for result in self._probe_results:
            line = (
                f"{result['name']}: HTTP {result['status_code']}, "
                f"accepted={result['accepted']}, body_length={result['body_length']}"
            )
            if result.get("status_differs_from_baseline") is not None:
                line += (
                    f", status_differs_from_baseline="
                    f"{result['status_differs_from_baseline']}"
                )
            if result.get("public_renderable") is not None:
                line += f", public_renderable={result['public_renderable']}"
            if result.get("verification"):
                line += f", verification={result['verification']}"
            if result.get("unauthenticated_access_risk"):
                line += ", unauthenticated_access_risk=True"
            lines.append(line)
        return "\n".join(lines)

    def _record_bug(
        self,
        checked_seq,
        request_hash,
        rendered_data,
        parser,
        replay_blocks,
        req_async_wait,
        bug_bucket_name,
    ):
        checked_seq.replace_last_sent_request_data(
            request_hash,
            rendered_data,
            parser,
            None,
            max_async_wait_time=req_async_wait,
            replay_blocks=replay_blocks,
        )
        self._print_suspect_sequence(checked_seq, None)
        BugBuckets.Instance().update_bug_buckets(
            checked_seq,
            bug_bucket_name,
            origin=self.__class__.__name__,
        )

    def _report_probe_findings(
        self,
        checked_seq,
        request_hash,
        rendered_data,
        parser,
        replay_blocks,
        req_async_wait,
    ):
        """Report deterministic high-confidence findings without relying on LLM output."""
        findings = []
        for result in self._probe_results:
            if result.get("unauthenticated_access_risk"):
                findings.append(
                    (
                        "UPLOAD_UNAUTHENTICATED_ACCESS",
                        "OAS declares authentication, but the baseline upload succeeded without a token.",
                    )
                )
            if result.get("public_renderable"):
                findings.append(
                    (
                        "UPLOAD_PUBLIC_RENDERABLE_FILE",
                        f"Uploaded payload is publicly renderable at {result.get('file_url')}.",
                    )
                )

        for bug_bucket_name, reason in findings:
            finding_key = (request_hash, bug_bucket_name)
            if finding_key in self._reported_probe_findings:
                continue
            self._reported_probe_findings.add(finding_key)
            self._checker_log.checker_print(
                f"Confirmed upload checker finding: {bug_bucket_name}. {reason}"
            )
            self._record_bug(
                checked_seq,
                request_hash,
                rendered_data,
                parser,
                replay_blocks,
                req_async_wait,
                bug_bucket_name,
            )

    def apply(self, rendered_sequence, lock):
        if not rendered_sequence.sequence:
            return

        self._sequence = rendered_sequence.sequence
        last_request = self._sequence.last_request
        generation = self._sequence.length

        # 1. Skip non-upload endpoints to avoid unnecessary requests and LLM usage.
        if not self._is_upload_endpoint(last_request):
            return

        request_hash = last_request.method_endpoint_hex_definition
        if XssTakeoverChecker.generation_executed_requests.get(generation) is None:
            XssTakeoverChecker.generation_executed_requests[generation] = set()
        elif request_hash in XssTakeoverChecker.generation_executed_requests[generation]:
            return
        XssTakeoverChecker.generation_executed_requests[generation].add(request_hash)

        self._checker_log.checker_print(
            f"[XssTakeoverChecker] Found target upload endpoint: {last_request.endpoint}"
        )

        req_async_wait = Settings().get_max_async_resource_creation_time(last_request.request_id)
        new_seq = self._execute_start_of_sequence()
        checked_seq = new_seq + sequences.Sequence(last_request)

        # Render the request after RESTler has filled in dependencies and tokens.
        rendered_data, parser, _, updated_writer_variables, replay_blocks = \
            next(last_request.render_iter(self._req_collection.candidate_values_pool, skip=last_request._current_combination_id - 1, preprocessing=False))

        if not Settings().ignore_dependencies:
            rendered_data = checked_seq.resolve_dependencies(rendered_data)

        # 2. Extract the key request details from the RESTler environment.
        target_url, base_url, token = self._extract_request_info(rendered_data)
        if not target_url:
            self._checker_log.checker_print(
                "Failed to extract URL; skipping upload verification."
            )
            return

        request_headers = self._extract_request_headers(rendered_data)
        security_context = self._get_endpoint_security_context(
            last_request.method,
            target_url,
        )
        probes_can_continue = self._run_upload_probes(
            last_request.method,
            target_url,
            base_url,
            token,
            request_headers,
            security_context,
        )
        if not probes_can_continue:
            return

        self._report_probe_findings(
            checked_seq,
            request_hash,
            rendered_data,
            parser,
            replay_blocks,
            req_async_wait,
        )

        # 3. Build the task sent to the LLM agent.
        user_task = f"""
        Target upload endpoint: {target_url}
        Base URL: {base_url}
        Authentication state: {self._auth_state}
        Probe results:
        {self._summarize_probe_results()}
        OAS authentication requirements: {json.dumps(security_context, ensure_ascii=False)}
        
        [Credential configuration]
        1. Attacker token (low privilege): {token if token else 'not available'}
        2. Victim token (super-admin privilege): {self.victim_admin_token if self.victim_admin_token else 'not available'}
        
        Perform an XSS-to-CSRF vertical privilege escalation verification task.
        Guidelines:
        - Use the attacker token when calling exploit_upload_endpoint.
        - Use the victim token when calling verify_takeover_with_browser.
        - If the attacker token is unavailable, analyze only unauthenticated upload and dangerous-file risks from the probe results; do not fabricate authentication conclusions.
        - If the victim token is unavailable, skip the admin browser takeover verification and explicitly state that this verification is limited.
        
        Use the following OAS security context for your analysis: {json.dumps(security_context, ensure_ascii=False)}
        """

        self._checker_log.checker_print("Starting LLM agent verification...")

        try:
            # 4. Invoke the agent.
            result = self.agent_executor.invoke({"input": user_task})
            agent_output = result["output"]
            
            self._checker_log.checker_print(f"Final agent report:\n{agent_output}")
            
            # 5. Analyze the result and report a bug.
            if "CRITICAL_VULNERABILITY_CONFIRMED" in agent_output:
                self._record_bug(
                    checked_seq,
                    request_hash,
                    rendered_data,
                    parser,
                    replay_blocks,
                    req_async_wait,
                    "XSS_TAKEOVER_200",
                )
                self._checker_log.checker_print("High-severity vulnerability recorded in the RESTler BugBucket.")

        except Exception as e:
             self._checker_log.checker_print(f"Agent execution failed: {str(e)}")

    # ==========================================
    # Agent tool definitions and construction
    # ==========================================
    def _build_agent(self):
        @tool
        def exploit_upload_endpoint(
            target_url: str,
            token: Optional[str],
            filename: str,
            payload: str,
        ) -> str:
            """Upload malicious HTML, bypassing client-side validation, and return the response."""
            
            # Print the payload so generated HTML is visible directly in checker logs.
            self._checker_log.checker_print(f"\n" + "="*40)
            self._checker_log.checker_print(
                f"[Weaponized Payload] Generated attack HTML ({filename}):\n{payload}"
            )
            self._checker_log.checker_print("="*40 + "\n")
            
            headers = {}
            if token:
                headers["Authorization"] = f"Bearer {token}"
            files = {"file": (filename, payload, "text/html")}
            try:
                resp = requests.post(target_url, headers=headers, files=files, timeout=15)
                if resp.status_code in [200, 201]:
                    try:
                        permalink = resp.json().get("status", {}).get("permalink", "")
                    except Exception:
                        permalink = ""
                    return f"Upload succeeded. HTTP {resp.status_code}. Extracted permalink: {permalink}"
                return f"Upload failed. HTTP {resp.status_code}"
            except Exception as e:
                return str(e)

        @tool
        def verify_takeover_with_browser(
            target_url: str,
            admin_token: Optional[str],
        ) -> str:
            """Verify takeover in a headless browser acting as a high-privilege victim."""
            if not admin_token:
                return "Admin token is not configured; browser takeover verification cannot run."

            takeover_triggered = False
            msg_captured = ""
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                # Inject the token to simulate an authenticated administrator.
                context = browser.new_context(extra_http_headers={"Authorization": f"Bearer {admin_token}"})
                page = context.new_page()

                def handle_console(msg):
                    nonlocal takeover_triggered, msg_captured
                    if "CRITICAL_VULNERABILITY_CONFIRMED" in msg.text:
                        takeover_triggered = True
                        msg_captured = msg.text

                page.on("console", handle_console)
                try:
                    page.goto(target_url, timeout=10000)
                    page.wait_for_timeout(3000)
                except Exception:
                    pass
                finally:
                    browser.close()

            if takeover_triggered:
                return f"CRITICAL_VULNERABILITY_CONFIRMED. Captured log: {msg_captured}"
            return "Verification failed or the defense was effective."

        tools = [exploit_upload_endpoint, verify_takeover_with_browser]
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an advanced web vulnerability verification agent.
            1. Use exploit_upload_endpoint to construct and upload HTML containing a fetch request. The goal is to trigger a backend administrator API. If fetch cannot reach the API, try a simple alert command to trigger XSS. The end goal is for an administrator visit to disclose sensitive information or perform a dangerous operation.
            2. Construct the complete target URL.
            3. Use verify_takeover_with_browser to verify the result; pass admin_token.
            4. Determine rigorously whether the output contains 'CRITICAL_VULNERABILITY_CONFIRMED'.
            5. In the final report, reproduce the generated HTML payload verbatim in a Markdown code block so security engineers can reproduce it.
            6. Prefer an English-language HTML payload to avoid encoding issues."""),
            ("user", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])
        
        agent = create_tool_calling_agent(self.llm, tools, prompt)
        return AgentExecutor(agent=agent, tools=tools, verbose=False)
    
