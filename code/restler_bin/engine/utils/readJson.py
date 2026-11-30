import json
import os
from typing import Dict, List, Any
from openai import OpenAI
import time
from llm_config import LLMConfigError, create_openai_client, get_llm_request_options


HTTP_METHODS = {
    "get", "put", "post", "delete", "options", "head", "patch", "trace"
}

_llm_unavailable_reason = None


class PreprocessedJsonNotFound(RuntimeError):
    """Raised when the preprocessed API schema cannot be located."""


def _preprocessed_directory_from_grammar_schema(grammar_schema: str) -> str:
    """Return the preprocessed directory associated with a grammar.json path."""
    compile_dir = os.path.dirname(os.path.abspath(grammar_schema))
    return os.path.join(compile_dir, "preprocessed")


def _resolve_preprocessed_directory() -> str:
    """Resolve the compile directory from the grammar passed to RESTler."""
    from restler_settings import Settings

    grammar_schema = Settings().grammar_schema
    if not grammar_schema:
        raise PreprocessedJsonNotFound(
            "Cannot resolve the preprocessed API schema because no grammar schema is configured."
        )
    return _preprocessed_directory_from_grammar_schema(grammar_schema)


def _as_text(value: Any, default: str = "") -> str:
    if value is None:
        return default
    text = str(value).strip()
    return text or default


def _local_resource_category(url: str, fallback_tag: str) -> str:
    """Infer a stable resource name when the LLM classifier is unavailable."""
    tag = _as_text(fallback_tag)
    if tag:
        return tag

    segments = [
        segment for segment in _as_text(url).strip("/").split("/")
        if segment and not segment.startswith("{")
    ]
    for segment in segments:
        normalized_segment = segment.lower()
        if normalized_segment == "api":
            continue
        if normalized_segment.startswith("v") and normalized_segment[1:].isdigit():
            continue
        return segment
    return "unknown"


def _local_crud_category(method: str, url: str, summary: str) -> str:
    """Classify an operation with deterministic OpenAPI heuristics."""
    normalized_method = _as_text(method).lower()
    searchable_text = f"{url} {summary}".lower()

    if normalized_method == "get":
        return "read"
    if normalized_method == "delete":
        return "delete"
    if normalized_method in {"put", "patch"}:
        return "update"
    if normalized_method == "post":
        read_hints = ("search", "query", "list", "statistics", "metrics", "export")
        if any(hint in searchable_text for hint in read_hints):
            return "read"
        return "create"
    return "other_op"


def _safe_category(category: str) -> str:
    """Keep generated tags compatible with downstream dot-splitting."""
    return _as_text(category, "unknown").replace(".", "_")


def _first_operation_tag(details: Dict[str, Any]) -> str:
    operation_tags = details.get('tags') or []
    if isinstance(operation_tags, str):
        return operation_tags.strip()
    if isinstance(operation_tags, list) and operation_tags:
        return _as_text(operation_tags[0])
    return ""


def _is_retryable_llm_error(error: Exception) -> bool:
    if isinstance(error, LLMConfigError):
        return False
    status_code = getattr(error, "status_code", None)
    if isinstance(status_code, int):
        if status_code == 429 or status_code >= 500:
            return True
        if 400 <= status_code < 500:
            return False
    return True


def _disable_llm(reason: str) -> None:
    global _llm_unavailable_reason
    if _llm_unavailable_reason is None:
        _llm_unavailable_reason = reason
        print(f"LLM分类已切换为本地规则: {reason}")


def clusteringAPI(title: str, method: str, url: str, tag: str, summary: str, client: OpenAI = None, max_retries: int = 3) -> str:
    local_category = _local_crud_category(method, url, summary)
    if client is None or _llm_unavailable_reason is not None:
        return local_category

    prompt = f"""
    We are working on classifying APIs. It is known that the following API belongs to the API interface of the "{title}" cloud service, and the calling method of this interface is "{method} {url}".
    This interface belongs to the interface for the object "{tag}", and the function description is "{summary}".
    Please classify and identify the interface based on the above information. We believe that the interface should belong to one of the four operations of adding, deleting, modifying, and querying objects.
    Please tell me the operation category of this interface.
    
    Requirements:
    1. If the interface is an add operation, please return "create";
    2. If the interface is a delete operation, please return "delete";
    3. If the interface is a modification operation, please return "update";
    4. If the interface is a query operation, please return "read";
    5. If unsure, return "other_op".
    Please return only one of the five results above without adding any additional description.
    """
    
    for attempt in range(max_retries):
        try:
            request_options = get_llm_request_options(temperature_key="classification")
            response = client.chat.completions.create(
                **request_options,
                messages=[
                    {"role": "system", "content": "You are a professional cloud service API developer. Help me classify and identify the following API interfaces."},
                    {"role": "user", "content": prompt}
                ]
            )
            operation_category = response.choices[0].message.content.strip()
            operation_category = _as_text(operation_category).lower()
            if operation_category in {"create", "read", "update", "delete", "other_op"}:
                return operation_category
            print(f"LLM返回了未知的操作类型: {operation_category!r}，使用本地规则")
            return local_category

        except Exception as e:
            print(f"API错误 (尝试 {attempt + 1}/{max_retries}): {e}")
            if not _is_retryable_llm_error(e):
                _disable_llm(f"不可重试的LLM错误 ({e})")
                return local_category
            if attempt + 1 < max_retries:
                time.sleep(2 ** attempt)

    print("LLM操作分类失败，使用本地规则")
    _disable_llm(f"LLM操作分类连续失败 {max_retries} 次")
    return local_category

def determineAPICategory(title: str, tags: list, method: str, url: str, tag: str, summary: str, client: OpenAI = None, max_retries: int = 3) -> str:
    local_category = _local_resource_category(url, tag)
    if client is None or _llm_unavailable_reason is not None:
        return local_category

    prompt = f"""
    We are working on classifying APIs. It is known that the following API belongs to the API interface of the "{title}" cloud service. The endpoints of this API primarily target the following tags: {tags}. And the calling method of this interface is "{method} {url}".
    This interface belongs to the interface for the object "{tag}", and the function description is "{summary}".
    I want to know what resources this API operates on. Please return me a result.
    Example: The endpoint "GET group/group_id/user/user_id", then it operates on "group_user".
             But the endpoint "GET group/group_id/milestones", then it operates on "group". "Milestones" is not the object defined in our tags.

    Requirements:
    1. Only a resource name needs to be returned, no other descriptions need to be added. For example, for the example, only "group_user" can be returned.
    2. If unsure, return "unknown".
    3. After categorizing, the words connected by "_" must be objects defined in {tags}, and cannot be other words.
    """
    
    for attempt in range(max_retries):
        try:
            request_options = get_llm_request_options(temperature_key="classification")
            response = client.chat.completions.create(
                **request_options,
                messages=[
                    {"role": "system", "content": "You are a professional cloud service API developer. Help me classify and identify the following API interfaces."},
                    {"role": "user", "content": prompt}
                ]
            )
            resource_category = response.choices[0].message.content.strip()
            resource_category = _as_text(resource_category)
            if resource_category and resource_category.lower() != "unknown":
                return resource_category
            return local_category

        except Exception as e:
            print(f"API错误 (尝试 {attempt + 1}/{max_retries}): {e}")
            if not _is_retryable_llm_error(e):
                _disable_llm(f"不可重试的LLM错误 ({e})")
                return local_category
            if attempt + 1 < max_retries:
                time.sleep(2 ** attempt)

    print("LLM资源分类失败，使用本地规则")
    _disable_llm(f"LLM资源分类连续失败 {max_retries} 次")
    return local_category
                        
def load_json_file(file_path: str) -> Dict[str, Any]:
    """加载JSON文件"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"错误: 文件 {file_path} 不存在")
        return {}
    except json.JSONDecodeError as e:
        print(f"错误: JSON解析失败 - {e}")
        return {}
    except (OSError, UnicodeError) as e:
        print(f"错误: 无法读取JSON文件 - {e}")
        return {}

def extract_api_paths(swagger_data: Dict[str, Any], client: OpenAI) -> List[Dict[str, Any]]:
    """从Swagger数据中提取API路径信息"""
    api_paths = []
    
    if not isinstance(swagger_data, dict):
        print("警告: JSON根节点不是对象")
        return api_paths

    paths = swagger_data.get('paths')
    if not isinstance(paths, dict):
        print("警告: 未找到paths字段")
        return api_paths

    tags = swagger_data.get('tags', [])
    
    info = swagger_data.get('info') or {}
    title = _as_text(info.get('title') if isinstance(info, dict) else None, 'unknown')

    for path, methods in paths.items():
        if not isinstance(methods, dict):
            continue
        for method, details in methods.items():
            if not isinstance(method, str):
                continue
            if method.lower() not in HTTP_METHODS or not isinstance(details, dict):
                continue
            operation_tag = _first_operation_tag(details)
            summary = details.get('summary') or details.get('description') or ''
            api_info = {
                'path': path,
                'method': method.upper(),
                'category': _as_text(operation_tag, _local_resource_category(path, '')),
                'summary': _as_text(summary),
                'crud_type': None,
                'tag': None
            }
            tag = generateTag(title, tags, api_info, client)
            api_info['tag'] = tag
            api_info['crud_type'] = tag.split('.')[-1]  # 提取CRUD类型
            api_paths.append(api_info)
    
    return api_paths

def generateTag(title: str, tags: list, api_info: dict, client: OpenAI) -> str:
    """根据summary字段中的关键字信息生成标签"""
    readKeyword = ['read', 'find', 'search', 'get']
    addKeyword = ['add', 'create', 'place']
    deleteKeyword = ['delete']
    updateKeyword = ['update', 'upload', 'replace']
    loginKeyword = ['login', 'log', 'sign']
    logoutKeyword = ['logout', 'log', 'sign', 'logs out']
    
    summary = _as_text(api_info.get('summary')).lower()
    method = _as_text(api_info.get('method'))
    path = _as_text(api_info.get('path'), 'unknown')
    category = _as_text(api_info.get('category'), 'unknown')

    op = clusteringAPI(title, method, path, category, api_info.get('summary'), client)
    op_lower = _as_text(op, 'other_op').lower()
    llm_category = determineAPICategory(
        title, tags, method, path, category, api_info.get('summary'), client
    )
    category = _safe_category(_as_text(llm_category, category))
        
    # 先根据op查找关键字列表
    if op_lower in readKeyword:
        return category + '.' + 'R'

    if op_lower in addKeyword:
        return category + '.' + 'C'

    if op_lower in deleteKeyword:
        return category + '.' + 'D'

    if op_lower in updateKeyword:
        return category + '.' + 'U'

    if op_lower in loginKeyword:
        return category + '.' + 'Login'

    if op_lower in logoutKeyword:
        return category + '.' + 'Logout'

    # 如果op不在关键字列表中，再判断summary中是否出现关键字
    for keyword in readKeyword:
        if keyword in summary:
            return category + '.' + 'R'

    for keyword in addKeyword:
        if keyword in summary:
            return category + '.' + 'C'

    for keyword in deleteKeyword:
        if keyword in summary:
            return category + '.' + 'D'

    for keyword in updateKeyword:
        if keyword in summary:
            return category + '.' + 'U'

    for keyword in loginKeyword:
        if keyword in summary and 'into' in summary:
            return category + '.' + 'Login'

    for keyword in logoutKeyword:
        if keyword in summary and 'out' in summary:
            return category + '.' + 'Logout'

    # 如果summary中也没有关键字，那么返回category + '.' + op
    return category + '.' + op

def extract_parameters(parameters: List[Dict]) -> List[Dict]:
    """提取参数信息"""
    extracted_params = []
    
    for param in parameters:
        param_info = {
            'name': param.get('name', ''),
            'in': param.get('in', ''),
            'description': param.get('description', ''),
            'required': param.get('required', False),
            'type': param.get('type', ''),
            'format': param.get('format', ''),
            'enum': param.get('enum', []),
            'schema': extract_schema(param.get('schema', {}))
        }
        extracted_params.append(param_info)
        
    return extracted_params


def extract_schema(schema: Dict) -> Dict:
    """提取schema信息"""
    if not schema:
        return {}
    
    schema_info = {
        'type': schema.get('type', ''),
        'format': schema.get('format', ''),
        'ref': schema.get('$ref', ''),
        'items': extract_schema(schema.get('items', {}))
    }
    
    if 'properties' in schema:
        schema_info['properties'] = schema['properties']
    
    return schema_info


def extract_responses(responses: Dict) -> Dict:
    """提取响应信息"""
    extracted_responses = {}
    
    for status_code, response in responses.items():
        response_info = {
            'description': response.get('description', ''),
            'schema': extract_schema(response.get('schema', {}))
        }
        extracted_responses[status_code] = response_info
    
    return extracted_responses

def find_preprocessed_json_files(directory: str) -> List[str]:
    """查找目录下所有满足{}_preprocessed.json格式的文件"""
    json_files = []
    try:
        for filename in os.listdir(directory):
            if filename.endswith('_preprocessed.json'):
                file_path = os.path.join(directory, filename)
                if os.path.isfile(file_path):
                    json_files.append(file_path)
    except OSError as e:
        print(f"错误: 无法访问目录 {directory} - {e}")
    json_files.sort()
    return json_files

def organize_json() -> list | None:
    """根据Restler生成的Compile文件分析API数据"""
    # RESTler derives grammar_schema from the --restler_grammar argument, so its
    # directory identifies the compile directory passed by --grammar_file.
    compile_dir = _resolve_preprocessed_directory()
    # OpenAI客户端初始化失败时仍继续运行，分类使用本地规则。
    try:
        client = create_openai_client()
    except Exception as e:
        _disable_llm(f"LLM客户端初始化失败 ({e})")
        client = None
    
    # 自动查找匹配格式的JSON文件
    json_files = find_preprocessed_json_files(compile_dir)
    if not json_files:
        raise PreprocessedJsonNotFound(
            f"No *_preprocessed.json files were found in {compile_dir}."
        )
    json_file = json_files[0]  # 使用找到的第一个文件
    print(f"找到JSON文件: {json_file}")
    
    print("正在加载JSON文件...")
    swagger_data = load_json_file(json_file)
    
    if not swagger_data:
        print("无法加载JSON数据，程序退出")
        return None
    
    print("正在提取API路径信息...")
    api_paths = extract_api_paths(swagger_data, client)
    
    if not api_paths:
        print("未找到API路径信息")
        return None
    
    print(f"- 共提取了 {len(api_paths)} 个API端点")
    for api in api_paths:
        print(f"{api['method']} {api['path']} ---> {api['tag']}")
    return api_paths
    
if __name__ == "__main__":
    organize_json()
