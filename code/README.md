# RESTGuardian

RESTGuardian is a RESTful API security testing tool modified and extended from
[Microsoft RESTler](https://github.com/microsoft/restler-fuzzer). Its overall
workflow is the same as RESTler: first compile a test grammar from an
OpenAPI/Swagger specification, then fuzz the target service.

On top of the original RESTler, this project mainly adds:

- Automated OpenAPI compilation: `scripts/build_compile.py` handles
  compilation, annotation, token module generation, multipart upload endpoint
  fixes, and artifact validation.
- Large language model assistance: used for API classification, dependency
  annotation, request correction, multipart inference, and upload endpoint
  checking.
- Authentication token support: generates RESTler-compatible
  `token/get_path.py` and `token/tokens.json` from a JSON configuration.
- Custom checkers: including the resource existence checker and the file
  upload checker.
- PPO sequence routing: uses PPO to select request sequences during the later
  stage of fuzzing.

## Environment Requirements

### System

64-bit Linux

### Python Version

Python 3.10 or later

### .NET Platform

.NET 8.0 or later is required. If you do not have a .NET environment, install
it as follows.

```bash
  # Add the Microsoft package repository
  wget https://packages.microsoft.com/config/ubuntu/20.04/packages-microsoft-prod.deb -O packages-microsoft-prod.deb
  sudo dpkg -i packages-microsoft-prod.deb
  rm packages-microsoft-prod.deb

  # Install the .NET 8 SDK
  sudo apt-get update
  sudo apt-get install -y dotnet-sdk-8.0

  # Verify the installation
  dotnet --list-sdks
```

### Docker Environment

If you do not have Docker installed, install it as follows.

```bash
  # Add Docker's official key
  curl -fsSL https://download.docker.com/linux/debian/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

  # Import the key information into the system
  echo "deb [arch=amd64 signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/debian bullseye stable" | sudo tee /etc/apt/sources.list.d/docker.list

  # Switch the package source to the Tsinghua mirror and enable the Docker repository
  echo "deb [arch=amd64] https://mirrors.tuna.tsinghua.edu.cn/docker-ce/linux/debian bullseye stable" | sudo tee /etc/apt/sources.list.d/docker.list

  # Update package sources and install Docker
  apt-get update
  sudo apt install -y docker-ce docker-ce-cli containerd.io
```

After installing Docker, build the Docker environment for RESTler:

```bash
  docker build -t restler .
```

### Python Dependencies

Install the Python dependencies directly from `requirements.txt`:

```bash
python3 -m pip install -r requirements.txt
```

`requirements.txt` already contains `torch` and `numpy` required by PPO
sequence routing. If you use the file upload checker, also install the
Playwright browser runtime:

```bash
python3 -m playwright install chromium
```

The repository already includes published files such as
`restler_bin/restler/Restler.dll`. To rebuild the RESTler binary from source,
run the following command from the repository root:

```bash
python3 build-restler.py --dest_dir restler_bin
```

## Pre-Run Configuration

### 1. Configure the LLM

Locate and edit the following file:

```text
  restler_bin/engine/llm_config.json
```

The core fields are:

```json
{
  "api_key": "YOUR_LLM_API_KEY",
  "api_key_env": "YOUR_LLM_API_KEY_ENV",
  "base_url": "YOUR_LLM_URL",
  "model": "YOUR_MODEL"
}
```

Change `base_url` and `model` according to the service you actually use. The
environment variable specified by `api_key_env` takes precedence over the
`api_key` field. For experiments, you can fill in `api_key` directly and leave
`api_key_env` empty.

All engine LLM clients read `restler_bin/engine/llm_config.json`.

#### Key fields

- `api_key`: optional inline API key.
- `api_key_env`: environment variable checked before `api_key`. `OPENAI_API_KEY` is used as a fallback.
- `base_url`: OpenAI-compatible API endpoint.
- `model`: model name sent to the provider.
- `timeout_seconds` and `max_retries`: client transport settings.
- `temperatures`: per-use temperature values. `null` uses the provider default.
- `response_format`: provider response-format option, or `null` to disable JSON mode.
- `extra_body`: provider-specific request body extensions.
- `agent_max_tokens`: token limit for the LangChain checker agent.
- `default_headers`: optional HTTP headers passed to the provider.

#### Call sites

- `utils/readJson.py`: `clusteringAPI` and `determineAPICategory` classify Swagger operations.
- `engine/core/llm_guide_module.py`: correction generation, correction regeneration, and immediate request or URL repair.
- `checkers/upload_file_checker.py`: LangChain tool-calling agent for upload-endpoint verification.

The config loader is `llm_config.py`. Existing code should use `create_openai_client()`, `get_chat_openai_kwargs()`, or `get_llm_request_options()` rather than constructing clients directly.

### 2. Configure Authentication Tokens

If the service under test requires authentication tokens, edit the following
configuration file and fill in the tokens for the roles created by that
service:

```text
  scripts/token_config.json
```

Then fill in the target service's tokens:

```json
{
  "refresh_interval": 3600,
  "tokens": [
    {
      "role": "user",
      "value": "<low-privilege-token>"
    },
    {
      "role": "root",
      "value": "<admin-token>"
    }
  ]
}
```

Notes:

- `refresh_interval` is measured in seconds.
- If `header_template` is not configured, the script infers the authentication
  header from the OpenAPI security definitions.
- To specify the authentication header explicitly, add:

```json
{
  "header_template": "Authorization: Bearer {token}"
}
```

## Demo Test: Fuzzing the Online Petstore API

During testing, we recommend cloning the repository under your home directory.
This is how we ran it, and some code may still contain hard-coded paths,
although most path dependencies have already been removed.

The Petstore API does not require an authentication token for access; therefore, 
you can run the code immediately after setting up the environment and configuring 
the LLM parameters. Specifically, once the environment setup is complete, 
update the LLM configuration details in the locations indicated below.

```text
  restler_bin/engine/llm_config.json
```

We’ve provided an API key in `Artifact Credentials` of `submission`; it only has about $2 in credit, but that’s sufficient
 for demo testing.

The following repository path contains the precompiled Petstore API files,
generated from the official Petstore API documentation:

```text
  restler_bin/Compile_petstoreAPI
```

Run the following command from the repository root to start the demo test. It
fuzzes the Petstore API for 3 hours.

```bash
  dotnet restler_bin/restler/Restler.dll fuzz --grammar_file restler_bin/Compile_petstoreAPI/grammar.py --dictionary_file restler_bin/Compile_petstoreAPI/dict.json --settings restler_bin/Compile_petstoreAPI/engine_settings.json --target_ip petstore.swagger.io --target_port 443 --time_budget 3
```

After the test, enter the following directory to view the final results:

```text
  restler_bin/restler/Fuzz
```

The following path provides reference results from a 3-hour Petstore API fuzzing
run. RESTGuardian covered all Petstore API endpoints:

```text
  restler_bin/Result
```

## General Usage

### 1. Compile an OpenAPI Specification

In our experiments, parsing OpenAPI 2.0 specifications could be problematic, so
we recommend testing with OpenAPI 3.0.

Run the following command from the repository root:

```bash
  python3 scripts/build_compile.py \
    --api-spec <path-to-openapi.json> \
    --token-file scripts/token_config.json
```

The default output directory is `restler_bin/Compile`. To use another output
directory, pass `--output-dir`:

```bash
  python3 scripts/build_compile.py \
    --api-spec <path-to-openapi.json> \
    --token-file scripts/token_config.json \
    --output-dir restler_bin/Compile-test
```

Common options:

| Option | Description |
|---|---|
| `--api-spec` | Required. Path to the OpenAPI JSON/YAML file |
| `--token-file` | Path to the authentication token JSON configuration |
| `--output-dir` | Final Compile directory. Defaults to `restler_bin/Compile` |
| `--dependency-analysis` | Runs dependency analysis, generates RESTler annotations, and recompiles |
| `--no-llm` | Uses heuristic annotation and multipart inference during compilation, without calling the LLM |
| `--dictionary` | Custom RESTler dictionary |
| `--llm-config` | Overrides the default LLM configuration file path |
| `--keep-build` | Keeps the intermediate build directory for troubleshooting |

`--dependency-analysis` invokes the LLM to build dependencies over a long
period and consumes many tokens, so it is not recommended. We are still
optimizing this algorithm. It describes the dependency-building approach from
the paper in a prompt and lets the LLM output the dependency analysis result.

After compilation, the `Compile` directory contains:

```text
  grammar.py
  grammar.json
  dict.json
  dependencies.json
  engine_settings.json
  token/get_path.py
  token/tokens.json
```

Here, `grammar.py` represents each endpoint as Python script syntax,
`dict.json` contains the predefined parameter dictionary, and
`engine_settings.json` stores the fuzzing experiment settings. The `token`
folder contains the authentication tokens used for testing.

### 2. Run Fuzzing

Enter the RESTler binary directory:

```bash
  cd restler_bin/restler
```

Fuzz using the default `restler_bin/Compile` artifacts:

```bash
  dotnet Restler.dll fuzz \
    --grammar_file ../Compile/grammar.py \
    --dictionary_file ../Compile/dict.json \
    --settings ../Compile/engine_settings.json
    --time_budget 12
```

The unit of `--time_budget` is hours. If `engine_settings.json` already
contains the target address and token module, these parameters normally do not
need to be repeated on the command line.

### 3. View Results

Fuzzing results are saved in experiment directories under
`restler_bin/restler/Fuzz/RestlerResults/`. Common files include:

- `network.tmp` / `network.json`: request and response logs
- `bug_buckets.txt`: summary of discovered issues
- `bug_buckets/`: replay logs for each discovered issue
- `main.txt`: run summary

Experiment directory names contain the experiment number and timestamp. The
actual runtime output is authoritative.

### 4. Notes

- Fuzzing sends a large number of requests to the target service and may
  create, modify, or delete data. Run it only against test or disposable
  environments.
- `build_compile.py` infers the target address from the OpenAPI `servers` field
  or the Swagger 2.0 `host`/`schemes` fields. If inference fails, check or edit
  `engine_settings.json`.
- `--no-llm` only skips LLM calls during compilation. Runtime LLM-assisted
  request correction and upload checking still read `llm_config.json`.
- API keys, authentication tokens, network logs, and generated
  `token/tokens.json` are sensitive and should not be committed to the
  repository.
- For more native RESTler usage, see the
  [Microsoft RESTler user guide](https://github.com/microsoft/restler-fuzzer/tree/main/docs/user-guide).

## Other Experiment Addresses

We summarize the GitHub addresses of the benchmarks used in the paper.

| Benchmark | Repository |
| --- | --- |
| REST Countries | [apilayer/restcountries](https://github.com/apilayer/restcountries) |
| User Management | [andreagiassi/microservice-rbac-user-management](https://github.com/andreagiassi/microservice-rbac-user-management) |
| Market | [aleksey-lukyanets/market](https://github.com/aleksey-lukyanets/market) |
| Project Tracking System | [SelimHorri/project-tracking-system-backend-app](https://github.com/SelimHorri/project-tracking-system-backend-app) |
| Features Service | [JavierMF/features-service](https://github.com/JavierMF/features-service) |
| Genome-Nexus | [genome-nexus/genome-nexus](https://github.com/genome-nexus/genome-nexus) |
| LanguageTool | [languagetool-org/languagetool](https://github.com/languagetool-org/languagetool) |
| Halo API | [halo-dev](https://github.com/halo-dev/halo) |
| GitLab | [gitlab-org](https://gitlab.com/gitlab-org/gitlab) |
| Petstore API | [swagger-petstore](https://github.com/swagger-api/swagger-petstore) |

## Acknowledgements and Citations

RESTGuardian is modified from Microsoft's open-source RESTler. We thank the
following papers for their foundational work:

- RESTler: Stateful REST API Fuzzing, ICSE 2019
- Checking Security Properties of Cloud Service REST APIs, ICST 2020
- Differential Regression Testing for REST APIs, ISSTA 2020
- Intelligent REST API Data Fuzzing, FSE 2020
