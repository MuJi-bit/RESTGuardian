#!/usr/bin/env python
"""Build RESTler dependency annotations from an OpenAPI document with LangGraph.

Batch mode: groups 15 endpoints/dependency-params per LLM call to drastically
reduce the number of API invocations compared to the original per-endpoint loop.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, TypedDict

try:
    from typing import NotRequired
except ImportError:  # Python 3.10
    from typing_extensions import NotRequired

import yaml
from langgraph.graph import END, StateGraph
from openai import OpenAI

# from oas_test_sequence_generator import build_test_sequences


HTTP_METHODS = {"get", "put", "post", "delete", "patch", "options", "head", "trace"}
WRITE_METHOD_PRIORITY = {"POST": 0, "PUT": 1, "PATCH": 2, "GET": 3, "DELETE": 4}
ID_HINTS = ("id", "uuid", "key", "iid", "index", "number")
RANDOMABLE_TYPES = {"string", "integer", "number", "boolean"}
GENERIC_FIELDS = {"id", "name", "key", "uuid", "iid", "code", "slug"}
_ENGINE_DIR = Path(__file__).resolve().parents[1] / "engine"
if str(_ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(_ENGINE_DIR))

from llm_config import create_openai_client, get_llm_settings

BATCH_SIZE = 15  # Number of endpoints / dependency params per LLM call


class AgentState(TypedDict):
    spec_path: str
    output_path: str
    rag_path: str
    use_llm: bool
    model: str
    api_base: str
    spec: NotRequired[dict[str, Any]]
    rag_chunks: NotRequired[list[dict[str, Any]]]
    endpoints: NotRequired[list[dict[str, Any]]]
    all_analyses: NotRequired[list[dict[str, Any]]]
    annotations: NotRequired[list[dict[str, Any]]]


@dataclass
class LlmClient:
    enabled: bool
    model: str
    api_base: str
    client: OpenAI | None = field(default=None)

    @classmethod
    def from_state(cls, state: AgentState) -> "LlmClient":
        if not state["use_llm"]:
            return cls(
                enabled=False,
                model=state.get("model") or "",
                api_base=state.get("api_base") or "",
                client=None,
            )
        settings = get_llm_settings()
        model = state.get("model") or settings.model
        api_base = state.get("api_base") or settings.base_url
        enabled = bool(state["use_llm"] and settings.api_key)
        client = None
        if enabled:
            client = create_openai_client()
        return cls(enabled=enabled, model=model, api_base=api_base, client=client)

    def json_chat(self, system: str, user: str, fallback: Any) -> Any:
        if not self.enabled or self.client is None:
            return fallback
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                temperature=0,
                response_format={"type": "json_object"},
            )
            content = response.choices[0].message.content or "{}"
            return json.loads(content)
        except Exception:
            return fallback


def load_spec(path: str) -> dict[str, Any]:
    spec_path = Path(path)
    with spec_path.open("r", encoding="utf-8") as source:
        if spec_path.suffix.lower() in {".yaml", ".yml"}:
            return yaml.safe_load(source)
        return json.load(source)


def resolve_ref(spec: dict[str, Any], value: Any) -> Any:
    if not isinstance(value, dict) or "$ref" not in value:
        return value
    ref = value["$ref"]
    if not ref.startswith("#/"):
        return value
    current: Any = spec
    for part in ref[2:].split("/"):
        current = current[part.replace("~1", "/").replace("~0", "~")]
    return current


def dereference(spec: dict[str, Any], value: Any, depth: int = 0) -> Any:
    if depth > 20:
        return value
    value = resolve_ref(spec, value)
    if isinstance(value, dict):
        return {key: dereference(spec, item, depth + 1) for key, item in value.items()}
    if isinstance(value, list):
        return [dereference(spec, item, depth + 1) for item in value]
    return value


def iter_endpoints(spec: dict[str, Any]) -> list[dict[str, Any]]:
    endpoints: list[dict[str, Any]] = []
    for path, path_item in spec.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue
        path_parameters = path_item.get("parameters", [])
        for method, operation in path_item.items():
            if method.lower() not in HTTP_METHODS or not isinstance(operation, dict):
                continue
            op = dereference(spec, operation)
            parameters = dereference(spec, path_parameters + op.get("parameters", []))
            endpoints.append(
                {
                    "method": method.upper(),
                    "path": path,
                    "operation_id": op.get("operationId", ""),
                    "tags": op.get("tags", []),
                    "summary": op.get("summary", ""),
                    "description": op.get("description", ""),
                    "parameters": parameters,
                    "request_body": op.get("requestBody"),
                    "responses": op.get("responses", {}),
                }
            )
    endpoints.sort(key=lambda item: (item["path"], WRITE_METHOD_PRIORITY.get(item["method"], 99)))
    return endpoints


def chunk_text(endpoint: dict[str, Any]) -> str:
    parts = [
        endpoint["method"],
        endpoint["path"],
        endpoint.get("operation_id", ""),
        " ".join(endpoint.get("tags", [])),
        endpoint.get("summary", ""),
        endpoint.get("description", ""),
    ]
    for param in endpoint.get("parameters", []):
        parts.append("param {0} in {1} required {2}".format(param.get("name"), param.get("in"), param.get("required")))
    return "\n".join(str(part) for part in parts if part)


def tokenize(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9_]+", text.lower())


def rag_search(chunks: list[dict[str, Any]], query: str, top_k: int = 8) -> list[dict[str, Any]]:
    query_counts = Counter(tokenize(query))
    scored: list[tuple[int, dict[str, Any]]] = []
    for chunk in chunks:
        chunk_counts = Counter(chunk.get("tokens", []))
        score = sum(query_counts[token] * chunk_counts.get(token, 0) for token in query_counts)
        tag_bonus = len(set(query_counts) & set(tokenize(" ".join(chunk.get("tags", []))))) * 3
        scored.append((score + tag_bonus, chunk))
    return [chunk for score, chunk in sorted(scored, key=lambda item: item[0], reverse=True)[:top_k] if score > 0]


def schema_type(schema: dict[str, Any] | None) -> str:
    if not schema:
        return "string"
    if "type" in schema and "schema" not in schema:
        return schema["type"]
    return schema.get("type") or ("array" if "items" in schema else "object" if "properties" in schema else "string")


def is_dependency_name(name: str, location: str) -> bool:
    lowered = name.lower()
    if location == "path":
        return True
    return any(
        lowered == hint
        or lowered.endswith("_" + hint)
        or lowered.endswith("-" + hint)
        for hint in ID_HINTS
    )


def request_body_required_fields(spec: dict[str, Any], request_body: Any) -> list[dict[str, Any]]:
    if not isinstance(request_body, dict):
        return []
    request_body = dereference(spec, request_body)
    if not request_body.get("required", False):
        return []
    content = request_body.get("content", {})
    media = content.get("application/json") or next(iter(content.values()), {})
    schema = dereference(spec, media.get("schema", {}))
    required = schema.get("required", [])
    properties = schema.get("properties", {})
    result = []
    for name in required:
        prop_schema = dereference(spec, properties.get(name, {}))
        result.append(
            {
                "name": name,
                "in": "body",
                "required": True,
                "type": schema_type(prop_schema),
                "classification": "dependency" if is_dependency_name(name, "body") else "random",
                "reason": "Required request body property.",
            }
        )
    return result


def code_analyze_params(spec: dict[str, Any], endpoint: dict[str, Any]) -> dict[str, Any]:
    required_params = []
    for param in endpoint.get("parameters", []):
        if not param.get("required", False):
            continue
        name = param.get("name", "")
        location = param.get("in", "")
        param_type = schema_type(param.get("schema"))
        dependency = is_dependency_name(name, location)
        required_params.append(
            {
                "name": name,
                "in": location,
                "required": True,
                "type": param_type,
                "classification": "dependency" if dependency else "random",
                "reason": "Path or id-like parameter." if dependency else "Required scalar parameter can be generated.",
            }
        )
    required_params.extend(request_body_required_fields(spec, endpoint.get("request_body")))
    return {"required_params": required_params}


def _compact_endpoint_for_prompt(endpoint: dict[str, Any]) -> dict[str, Any]:
    """Strip verbose fields before sending to LLM to reduce token count."""
    return {
        "method": endpoint["method"],
        "path": endpoint["path"],
        "tags": endpoint.get("tags", []),
        "summary": endpoint.get("summary", ""),
        "parameters": [
            {"name": p.get("name"), "in": p.get("in"), "required": p.get("required")}
            for p in endpoint.get("parameters", [])
            if p.get("required")
        ],
        "request_body_required": bool(endpoint.get("request_body")),
    }


def batch_analyze_params_with_llm(
    state: AgentState,
    endpoints: list[dict[str, Any]],
    fallbacks: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Analyze parameter classifications for a batch of endpoints in one LLM call.

    @param endpoints: Batch of endpoints (up to BATCH_SIZE).
    @param fallbacks: Code-heuristic analysis for each endpoint (used as fallback).
    @return: List of analysis dicts, one per endpoint.
    """
    llm = LlmClient.from_state(state)
    if not llm.enabled:
        return fallbacks

    system = (
        "You analyze OpenAPI endpoints for REST API fuzzing. Return JSON only. "
        "Classify required request parameters as random or dependency. Treat path parameters "
        "and id/name/key fields as strong dependencies unless clearly client-generated. "
        "For each dependency parameter, also infer the resource type it refers to "
        "(e.g. 'project' for id in /projects/{id}, 'user' for user_id). "
        "You will receive a list of endpoints. Return a JSON object with key 'results', "
        "which is a list of the same length as the input, each element being "
        "{\"required_params\": [{\"name\":str, \"in\":str, \"required\":true, \"type\":str, "
        "\"classification\":\"random|dependency\", \"reason\":str, \"resource_type\":str}]}."
    )

    batch_prompt = {
        "endpoints": [_compact_endpoint_for_prompt(ep) for ep in endpoints],
        "fallback_analyses": fallbacks,
    }

    user = (
        "Analyze these endpoints and return {\"results\": [...]} where each element has "
        "\"required_params\" as described.\n"
        + json.dumps(batch_prompt, ensure_ascii=False)
    )

    fallback_batch = {"results": fallbacks}
    result = llm.json_chat(system, user, fallback_batch)
    print("---Batch analyze LLM result: ", result, "---")

    if isinstance(result, dict) and isinstance(result.get("results"), list):
        results = result["results"]
        # Validate every element is a dict with required_params list;
        # replace invalid entries with fallbacks
        merged = []
        for i in range(len(endpoints)):
            if i < len(results) and isinstance(results[i], dict) and isinstance(results[i].get("required_params"), list):
                merged.append(results[i])
            else:
                merged.append(fallbacks[i])
        return merged

    return fallbacks


def normalize_path_parts(path: str) -> list[str]:
    return [part for part in path.strip("/").split("/") if part]


def singularize(word: str) -> str:
    if word.endswith("ies"):
        return word[:-3] + "y"
    if word.endswith("ses") or word.endswith("xes") or word.endswith("zes"):
        return word[:-2]
    if word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def infer_resource_type(endpoint: dict[str, Any]) -> str:
    parts = normalize_path_parts(endpoint["path"])
    literal_parts = [p for p in parts if not (p.startswith("{") and p.endswith("}"))]
    if literal_parts:
        return singularize(literal_parts[-1].lower().replace("-", "_"))
    for param in endpoint.get("parameters", []):
        name = param.get("name", "")
        if param.get("in") == "path":
            for hint in ID_HINTS:
                if name.lower().endswith("_" + hint):
                    return name.lower().rsplit("_" + hint, 1)[0]
    op_id = endpoint.get("operation_id", "")
    if op_id:
        last = op_id.rsplit(".", 1)[-1]
        for prefix in ("get", "list", "create", "insert", "update", "delete", "patch", "add", "remove"):
            if last.lower().startswith(prefix):
                return singularize(last[len(prefix):].lower())
        return singularize(last.lower())
    tags = endpoint.get("tags", [])
    if tags:
        return singularize(tags[0].lower().replace("-", "_"))
    return ""


def disambiguate_field(name: str, resource_type: str) -> str:
    if not resource_type or name.lower() not in GENERIC_FIELDS:
        return name
    return resource_type + "_" + name.lower()


def literal_prefix_score(consumer_path: str, producer_path: str) -> int:
    consumer = normalize_path_parts(consumer_path)
    producer = normalize_path_parts(producer_path)
    score = 0
    for left, right in zip(consumer, producer):
        if right.startswith("{") and right.endswith("}"):
            break
        if left == right:
            score += 1
            continue
        break
    if score == 0:
        return 0
    return score if len(producer) <= len(consumer) else 0


def collect_schema_fields(spec: dict[str, Any], schema: Any, prefix: str = "", depth: int = 0, parent_is_object: bool = False) -> set[str]:
    """Collect field names from a response schema.

    For nested object properties (e.g. owner: User), only add the dotted
    sub-fields (owner.login, owner.id) — skip the bare object name itself
    so that field_matches() won't match an object to a string parameter.
    """
    if depth > 10:
        return set()
    schema = dereference(spec, schema)
    fields: set[str] = set()
    if not isinstance(schema, dict):
        return fields
    if schema.get("type") == "array" and "items" in schema:
        return collect_schema_fields(spec, schema["items"], prefix, depth + 1)
    for name, prop in schema.get("properties", {}).items():
        prop = dereference(spec, prop)
        full_name = prefix + name if prefix else name
        # Determine if this property is an object/array that should not be
        # matched as a simple scalar field.
        prop_type = schema_type(prop)
        is_complex = prop_type in ("object", "array")
        if is_complex:
            # Only add the dotted sub-fields, not the bare object name
            fields |= collect_schema_fields(spec, prop, full_name + ".", depth + 1)
        else:
            # Simple scalar — add both bare and prefixed name
            fields.add(name)
            fields.add(full_name)
    return fields


def response_fields(spec: dict[str, Any], endpoint: dict[str, Any]) -> set[str]:
    fields: set[str] = set()
    responses = endpoint.get("responses", {})
    for status in sorted(responses.keys(), key=lambda value: str(value)):
        if not str(status).startswith(("2", "default")):
            continue
        response = dereference(spec, responses[status])
        if not isinstance(response, dict):
            continue
        if "schema" in response:
            fields |= collect_schema_fields(spec, response["schema"])
        content = response.get("content", {})
        for media in content.values():
            fields |= collect_schema_fields(spec, media.get("schema", {}))
    return fields


def field_matches(param_name: str, fields: set[str], consumer_resource: str = "", producer_resource: str = "") -> str | None:
    lowered = param_name.lower()
    # 1. Exact match
    if param_name in fields:
        return param_name
    # 2. Case-insensitive exact match
    for f in fields:
        if f.lower() == lowered:
            return f
    # 3. Match dotted sub-fields: e.g. param "owner" matches "owner.login"
    #    (when the top-level field is a nested object, only dotted children remain in fields)
    scalar_children = [f for f in fields if f.startswith(param_name + ".")]
    if scalar_children:
        # Prefer children that look like a natural key: login, name, username, id, key
        preferred_suffixes = ("login", "name", "username", "id", "key", "uuid")
        for child in scalar_children:
            suffix = child[len(param_name) + 1:].lower()
            if suffix in preferred_suffixes:
                return child
        # Fallback: return the first child
        return scalar_children[0]
    # 4. Disambiguated match (e.g. issue_id -> repository_id)
    disambig_param = disambiguate_field(param_name, consumer_resource)
    for f in fields:
        disambig_field = disambiguate_field(f, producer_resource)
        if disambig_param.lower() == disambig_field.lower():
            return f
    # 5. ID_HINTS suffix match (e.g. user_id -> id)
    for hint in ID_HINTS:
        if lowered.endswith("_" + hint):
            prefix = lowered.rsplit("_" + hint, 1)[0]
            for f in fields:
                f_lower = f.lower()
                if f_lower == hint or f_lower == prefix + "_" + hint or f_lower == prefix + hint:
                    return f
    return None


def producer_candidates(
    spec: dict[str, Any],
    endpoints: list[dict[str, Any]],
    consumer: dict[str, Any],
    param_name: str,
    rag_chunks: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    ranked = []
    consumer_resource = infer_resource_type(consumer)
    consumer_tags = set(consumer.get("tags", []))
    query = " ".join([param_name, consumer["path"], " ".join(consumer.get("tags", []))])
    rag_endpoint_ids = {chunk["endpoint_id"] for chunk in rag_search(rag_chunks, query, top_k=20)}
    for endpoint in endpoints:
        if endpoint["path"] == consumer["path"] and endpoint["method"] == consumer["method"]:
            continue
        # Skip producers whose path contains the same parameter we are looking for —
        # calling them would require the value we are trying to produce (circular dependency).
        producer_path_vars = [p[1:-1] for p in endpoint["path"].split("/") if p.startswith("{") and p.endswith("}")]
        if param_name in producer_path_vars:
            continue
        producer_resource = infer_resource_type(endpoint)
        fields = response_fields(spec, endpoint)
        matched_field = field_matches(param_name, fields, consumer_resource, producer_resource)
        if not matched_field:
            continue
        prefix_score = literal_prefix_score(consumer["path"], endpoint["path"])
        tag_score = len(consumer_tags & set(endpoint.get("tags", [])))
        rag_score = 1 if endpoint_id(endpoint) in rag_endpoint_ids else 0
        method_score = 6 - WRITE_METHOD_PRIORITY.get(endpoint["method"], 5)
        total = prefix_score * 10 + tag_score * 4 + rag_score * 2 + method_score
        ranked.append(
            {
                "endpoint": endpoint,
                "producer_resource_name": matched_field,
                "prefix_score": prefix_score,
                "tag_score": tag_score,
                "rag_score": rag_score,
                "total": total,
            }
        )
    return sorted(ranked, key=lambda item: item["total"], reverse=True)


def endpoint_id(endpoint: dict[str, Any]) -> str:
    return "{0} {1}".format(endpoint["method"], endpoint["path"])


def _compact_candidate_for_prompt(candidate: dict[str, Any], index: int) -> dict[str, Any]:
    """Strip verbose endpoint details from a candidate before sending to LLM."""
    ep = candidate["endpoint"]
    return {
        "index": index,
        "method": ep["method"],
        "path": ep["path"],
        "tags": ep.get("tags", []),
        "producer_resource_name": candidate["producer_resource_name"],
        "prefix_score": candidate["prefix_score"],
        "tag_score": candidate["tag_score"],
    }


def batch_choose_producers_with_llm(
    state: AgentState,
    consumer: dict[str, Any],
    dependency_params: list[dict[str, Any]],
    candidates_lists: list[list[dict[str, Any]]],
) -> list[dict[str, Any] | None]:
    """Select producer endpoints for a batch of dependency params in one LLM call.

    @param consumer: The consumer endpoint (shared across all params in this batch).
    @param dependency_params: List of dependency param dicts for this consumer.
    @param candidates_lists: For each param, the ranked list of producer candidates.
    @return: List of selected candidate dicts (or None if no candidate), one per param.
    """
    llm = LlmClient.from_state(state)
    results = []

    # If any param has no candidates, pre-fill None and skip sending to LLM
    llm_items = []
    param_indices = []  # maps llm_items index → original param index
    for i, (param, cands) in enumerate(zip(dependency_params, candidates_lists)):
        if not cands:
            results.append(None)
        else:
            llm_items.append({
                "param_index": len(llm_items),
                "param_name": param["name"],
                "param_in": param.get("in", ""),
                "param_resource_type": param.get("resource_type", ""),
                "candidates": [_compact_candidate_for_prompt(c, j) for j, c in enumerate(cands[:8])],
            })
            param_indices.append(i)
            results.append(None)  # placeholder, will be filled below

    if not llm_items or not llm.enabled:
        # No items to send to LLM, or LLM disabled — use code-ranked top candidate
        for i, (param, cands) in enumerate(zip(dependency_params, candidates_lists)):
            if cands:
                results[i] = cands[0]
        return results

    system = (
        "You select producer endpoints for REST API dependency analysis. Return JSON only. "
        "Prefer maximum URL prefix match. If that is weak, use business tag precedence: "
        "user/account/auth/role before product/project/resource before order/comment/interaction. "
        "You will receive a list of dependency params with their candidate producers. "
        "Return {\"selections\": [{\"param_index\": int, \"selected_candidate_index\": int or null, "
        "\"reason\": str}]}, one selection per param."
    )

    user_payload = {
        "consumer": {
            "method": consumer["method"],
            "path": consumer["path"],
            "tags": consumer.get("tags", []),
        },
        "dependency_params": llm_items,
    }

    user = json.dumps(user_payload, ensure_ascii=False)
    fallback = {"selections": [{"param_index": i, "selected_candidate_index": 0, "reason": "Best code-ranked candidate."} for i in range(len(llm_items))]}
    result = llm.json_chat(system, user, fallback)
    print("---Batch choose producer LLM result: ", result, "---")

    if isinstance(result, dict) and isinstance(result.get("selections"), list):
        for sel in result["selections"]:
            pi = sel.get("param_index")
            ci = sel.get("selected_candidate_index")
            if pi is None or ci is None:
                continue
            if not isinstance(pi, int) or not isinstance(ci, int):
                continue
            # Map back to original param index
            orig_i = param_indices[pi] if pi < len(param_indices) else None
            if orig_i is None:
                continue
            cands = candidates_lists[orig_i]
            if 0 <= ci < min(len(cands), 8):
                results[orig_i] = cands[ci]
            else:
                results[orig_i] = cands[0]
    else:
        # Fallback: use code-ranked top candidate for each
        for pi, orig_i in enumerate(param_indices):
            cands = candidates_lists[orig_i]
            results[orig_i] = cands[0]

    return results


# ===== LangGraph Nodes =====

def init_rag_node(state: AgentState) -> AgentState:
    spec = load_spec(state["spec_path"])
    endpoints = iter_endpoints(spec)
    chunks = []
    for endpoint in endpoints:
        text = chunk_text(endpoint)
        chunks.append(
            {
                "endpoint_id": endpoint_id(endpoint),
                "method": endpoint["method"],
                "path": endpoint["path"],
                "tags": endpoint.get("tags", []),
                "text": text,
                "tokens": tokenize(text),
            }
        )
    rag_path = Path(state["rag_path"])
    rag_path.parent.mkdir(parents=True, exist_ok=True)
    rag_path.write_text(json.dumps({"chunks": chunks}, ensure_ascii=False, indent=2), encoding="utf-8")
    return {**state, "spec": spec, "rag_chunks": chunks}


def extract_endpoints_node(state: AgentState) -> AgentState:
    endpoints = iter_endpoints(state["spec"])
    return {**state, "endpoints": endpoints, "all_analyses": [], "annotations": []}


def batch_analyze_params_node(state: AgentState) -> AgentState:
    """Analyze all endpoint parameters in batches of BATCH_SIZE using LLM."""
    endpoints = state["endpoints"]
    spec = state["spec"]

    # Step 1: Compute code-heuristic fallbacks for all endpoints
    fallbacks = [code_analyze_params(spec, ep) for ep in endpoints]

    # Step 2: Batch-analyze with LLM (BATCH_SIZE endpoints per call)
    all_analyses: list[dict[str, Any]] = []
    total_batches = (len(endpoints) + BATCH_SIZE - 1) // BATCH_SIZE

    for batch_idx in range(total_batches):
        start = batch_idx * BATCH_SIZE
        end = min(start + BATCH_SIZE, len(endpoints))
        batch_eps = endpoints[start:end]
        batch_fallbacks = fallbacks[start:end]

        print(f"Batch analyze params: batch {batch_idx + 1}/{total_batches}, endpoints {start}-{end - 1}")

        batch_results = batch_analyze_params_with_llm(state, batch_eps, batch_fallbacks)
        all_analyses.extend(batch_results)

    return {**state, "all_analyses": all_analyses}


def batch_find_producers_node(state: AgentState) -> AgentState:
    """Find producer endpoints for all dependency params in batches of BATCH_SIZE."""
    endpoints = state["endpoints"]
    spec = state["spec"]
    rag_chunks = state["rag_chunks"]
    all_analyses = state["all_analyses"]

    annotations: list[dict[str, Any]] = []

    # Collect all dependency params grouped by their consumer endpoint
    # Each consumer endpoint may have multiple dependency params
    pending_items: list[tuple[dict[str, Any], dict[str, Any]]] = []  # (consumer, dep_param)
    for i, (endpoint, analysis) in enumerate(zip(endpoints, all_analyses)):
        for param in analysis.get("required_params", []):
            if param.get("classification") != "dependency":
                continue
            pending_items.append((endpoint, param))

    total_items = len(pending_items)
    total_batches = (total_items + BATCH_SIZE - 1) // BATCH_SIZE

    for batch_idx in range(total_batches):
        start = batch_idx * BATCH_SIZE
        end = min(start + BATCH_SIZE, total_items)

        # Group items by consumer endpoint within this batch
        # Items from the same consumer go in one LLM call
        consumer_groups: dict[int, list[tuple[dict[str, Any], dict[str, Any]]]] = {}
        for item_idx in range(start, end):
            consumer, dep_param = pending_items[item_idx]
            # Use endpoint index as consumer key
            consumer_key = next(i for i, ep in enumerate(endpoints) if ep["path"] == consumer["path"] and ep["method"] == consumer["method"])
            consumer_groups.setdefault(consumer_key, []).append((consumer, dep_param))

        print(f"Batch find producers: batch {batch_idx + 1}/{total_batches}, items {start}-{end - 1}, consumers={len(consumer_groups)}")

        for consumer_key, items in consumer_groups.items():
            consumer = items[0][0]
            dep_params = [item[1] for item in items]

            # Compute code-ranked candidates for each dependency param
            candidates_lists = [
                producer_candidates(spec, endpoints, consumer, p["name"], rag_chunks)
                for p in dep_params
            ]

            # Batch-select producers with LLM
            selected_list = batch_choose_producers_with_llm(state, consumer, dep_params, candidates_lists)

            for dep_param, selected in zip(dep_params, selected_list):
                if selected:
                    annotations.append(
                        {
                            "producer_endpoint": selected["endpoint"]["path"],
                            "producer_method": selected["endpoint"]["method"],
                            "producer_resource_name": selected["producer_resource_name"],
                            "consumer_param": dep_param["name"],
                            "consumer_endpoint": consumer["path"],
                            "consumer_method": consumer["method"],
                        }
                    )

    return {**state, "annotations": annotations}


def finalize_node(state: AgentState) -> AgentState:
    """Dedup annotations and write output files."""
    annotations = dedupe_annotations(state.get("annotations", []))

    # Write annotations
    output = {"x-restler-global-annotations": annotations}
    output_path = Path(state["output_path"])
    output_path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("endpoints={0} annotations={1} output={2}".format(len(state["endpoints"]), len(annotations), state["output_path"]))

    # Write test sequences
    # test_sequences = build_test_sequences(annotations, state.get("endpoints"))
    # seq_output_path = output_path.with_suffix(".sequences.json")
    # seq_output_path.write_text(json.dumps(test_sequences, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # n_seqs = len(test_sequences["ordered_sequences"])
    # n_indep = test_sequences["total_independent"]
    # print("sequences={0} independent={1} seq_output={2}".format(n_seqs, n_indep, seq_output_path))

    return {**state, "annotations": annotations}


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("init_rag_node", init_rag_node)
    graph.add_node("extract_endpoints_node", extract_endpoints_node)
    graph.add_node("batch_analyze_params_node", batch_analyze_params_node)
    graph.add_node("batch_find_producers_node", batch_find_producers_node)
    graph.add_node("finalize_node", finalize_node)
    graph.set_entry_point("init_rag_node")
    graph.add_edge("init_rag_node", "extract_endpoints_node")
    graph.add_edge("extract_endpoints_node", "batch_analyze_params_node")
    graph.add_edge("batch_analyze_params_node", "batch_find_producers_node")
    graph.add_edge("batch_find_producers_node", "finalize_node")
    graph.add_edge("finalize_node", END)
    return graph.compile()


def dedupe_annotations(annotations: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen = set()
    result = []
    for item in annotations:
        key = tuple(item.get(field, "") for field in (
            "producer_endpoint",
            "producer_method",
            "producer_resource_name",
            "consumer_param",
            "consumer_endpoint",
            "consumer_method",
        ))
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Infer RESTler producer-consumer annotations from OpenAPI.")
    parser.add_argument("spec", help="OpenAPI JSON/YAML document.")
    parser.add_argument("-o", "--output", default="restler_annotations_generated.json", help="Output annotations JSON path.")
    parser.add_argument("--rag-store", default=".oas_rag_store.json", help="Local RAG chunk store path.")
    parser.add_argument("--model", default=None, help="LLM model name. Defaults to engine/llm_config.json.")
    parser.add_argument("--api-base", default=None, help="OpenAI-compatible API base URL. Defaults to engine/llm_config.json.")
    parser.add_argument("--no-llm", action="store_true", help="Run with code heuristics only.")
    parser.add_argument("--batch-size", type=int, default=BATCH_SIZE, help="Number of items per LLM call (default: 15).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    # Override global BATCH_SIZE with CLI arg
    global BATCH_SIZE
    BATCH_SIZE = args.batch_size

    graph = build_graph()
    final_state = graph.invoke(
        {
            "spec_path": args.spec,
            "output_path": args.output,
            "rag_path": args.rag_store,
            "use_llm": not args.no_llm,
            "model": args.model,
            "api_base": args.api_base,
        },
        {"recursion_limit": 20},
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
