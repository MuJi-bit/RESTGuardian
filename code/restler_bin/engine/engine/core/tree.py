import hashlib
import math
import random

from utils.readJson import organize_json

# ===== 全局超参数 =====
BEAM_CAP = 5                # 添加操作时的最大采样候选数 (Beam Search 的宽度)
FRONTIER_CAP = 30           # 前沿队列的最大容量，控制每一代保留的优质树结构数量
MAX_ENDPOINT_REPEAT = 3     # 同一端点在一条序列中允许重复出现的最大次数

# ===== 运行时依赖上下文 =====
runtime_request_dependencies = {}     # 存储每个请求的消耗 (consumes) 和产出 (produces)
runtime_preprocessing_producers = set() # 存储预处理阶段就已经就绪的产出变量

tree = None                 # 当前全局树的实例
templateAPI = []            # API 模板池，作为多臂老虎机 (MAB) 的"臂"供变异时抽取
tested_tree_hashes = set()  # 记录已经测试过的树结构哈希，避免重复测试
api_paths = None
previous_preList = None
last_root_request_key = None


class APINode:
    """表示树结构中的单个 API 节点"""
    def __init__(self, category, type, path, method, mutation=0.9, score=10):
        self.category = category  # 接口分类/标签 (如 'users', 'posts')
        self.type = type          # CRUD 类型 (如 'C', 'R', 'U', 'D')
        self.path = path          # 接口路径
        self.method = method      # HTTP 方法 (GET, POST 等)
        self.mutation = max(0.0, min(1.0, mutation)) # 变异概率/权重
        self.score = score        # MAB 算法评分，分数越高越容易被选中
        self.children = []        # 子节点列表
        self.value = f"{method} {path}" # 节点的唯一字符串标识

    def add_child(self, child_node):
        # 限制最多两个子节点时，将新节点插入到索引 1 的位置；否则追加到末尾
        if len(self.children) >= 2:
            self.children.insert(1, child_node)
        else:
            self.children.append(child_node)

    def add_children(self, *child_nodes):
        self.children.extend(child_nodes)

    def __str__(self):
        return f"APINode({self.value}, Score: {self.score})"


class MultiTree:
    """管理 API 序列的多叉树数据结构"""
    def __init__(self, root_category=None, root_type=None, root_path=None, root_method=None):
        self.root = APINode(root_category, root_type, root_path, root_method)

    def set_root(self, root_node: APINode):
        del self.root
        self.root = root_node

    def preorder_traversal(self, node=None, result=None):
        """前序遍历：将树展平为列表，模拟序列的执行顺序"""
        if result is None:
            result = []

        if node is None:
            node = self.root

        if node is None:
            return result

        result.append(node.value)
        for child in node.children:
            self.preorder_traversal(child, result)

        return result

    def get_all_nodes(self, node=None, nodes_list=None):
        """获取树中所有节点的引用列表"""
        if nodes_list is None:
            nodes_list = []

        if node is None:
            node = self.root

        if node is None:
            return nodes_list

        nodes_list.append(node)
        for child in node.children:
            self.get_all_nodes(child, nodes_list)

        return nodes_list

    def find_node(self, value, node=None):
        if node is None:
            node = self.root

        if node is None:
            return None

        if node.value == value:
            return node

        for child in node.children:
            found = self.find_node(value, child)
            if found:
                return found

        return None

    def copy_subtree(self, node: APINode) -> APINode:
        """深度拷贝以当前节点为根的子树"""
        if node is None:
            return None

        new_node = APINode(
            category=node.category,
            type=node.type,
            path=node.path,
            method=node.method,
            mutation=node.mutation,
            score=node.score,
        )

        for child in node.children:
            new_child = self.copy_subtree(child)
            if new_child:
                new_node.add_child(new_child)

        return new_node

    def display_tree(self, node=None, level=0, prefix="Root: "):
        """在控制台打印树状拓扑结构"""
        if node is None:
            node = self.root

        if node is None:
            print("Empty tree")
            return

        print(" " * (level * 4) + prefix + str(node.value))
        for i, child in enumerate(node.children):
            self.display_tree(child, level + 1, f"C{i + 1}--- ")


def _normalize_method(method):
    return (method or "").upper()


def _normalize_path(path):
    if not path:
        return ""

    normalized = path.strip()
    if not normalized.startswith("/"):
        normalized = "/" + normalized.lstrip("/")

    # 处理特定的 api 前缀规范
    if normalized.startswith("/v4/"):
        normalized = normalized[3:]
    elif normalized == "/v4":
        normalized = "/"

    return normalized


def _get_request_key(method, path):
    return _normalize_method(method), _normalize_path(path)


def initialize_runtime_dependencies(fuzzing_requests):
    """提取 Fuzzer 中解析到的请求依赖 (produces/consumes) 供树变异时校验"""
    global runtime_request_dependencies
    global runtime_preprocessing_producers

    runtime_request_dependencies = {}
    runtime_preprocessing_producers = set()

    if not fuzzing_requests:
        return

    preprocessing_requests = getattr(fuzzing_requests, "preprocessing_requests", [])
    preprocessing_request_ids = {id(req) for req in preprocessing_requests}

    for req in getattr(fuzzing_requests, "all_requests", []):
        request_key = _get_request_key(req.method, req.endpoint_no_dynamic_objects)
        if not request_key[0] or not request_key[1]:
            continue

        dependency_entry = runtime_request_dependencies.setdefault(
            request_key,
            {"consumes": set(), "produces": set()},
        )
        dependency_entry["consumes"].update(req.consumes)
        dependency_entry["produces"].update(req.produces)

        if id(req) in preprocessing_request_ids:
            runtime_preprocessing_producers.update(req.produces)


def _get_request_dependencies(node):
    return runtime_request_dependencies.get(
        _get_request_key(node.method, node.path),
        {"consumes": set(), "produces": set()},
    )


def _get_request_consumes(node):
    return set(_get_request_dependencies(node).get("consumes", set()))


def _get_request_produces(node):
    return set(_get_request_dependencies(node).get("produces", set()))


def _collect_subtree_nodes(node, nodes_list=None):
    if nodes_list is None:
        nodes_list = []

    if node is None:
        return nodes_list

    nodes_list.append(node)
    for child in node.children:
        _collect_subtree_nodes(child, nodes_list)

    return nodes_list


def _collect_nodes_before_target(current_node, target_node, collected_nodes):
    """前序遍历中，收集位于 target_node 之前执行的所有节点"""
    if current_node is None:
        return False

    if current_node is target_node:
        return True

    collected_nodes.append(current_node)
    for child in current_node.children:
        if _collect_nodes_before_target(child, target_node, collected_nodes):
            return True

    return False


def _collect_prefix_for_insertion(current_node, target_parent, insertion_index, collected_nodes):
    """收集插入新节点时，在它之前执行的所有前缀节点，用于依赖检查"""
    if current_node is None:
        return False

    collected_nodes.append(current_node)

    if current_node is target_parent:
        for child in current_node.children[:insertion_index]:
            _collect_subtree_nodes(child, collected_nodes)
        return True

    for child in current_node.children:
        if _collect_prefix_for_insertion(child, target_parent, insertion_index, collected_nodes):
            return True

    return False


def _get_prefix_nodes_for_addition(tree_obj, mutation_node):
    if tree_obj is None or tree_obj.root is None or mutation_node is None:
        return []

    insertion_index = 1 if len(mutation_node.children) >= 2 else len(mutation_node.children)
    prefix_nodes = []
    _collect_prefix_for_insertion(tree_obj.root, mutation_node, insertion_index, prefix_nodes)
    return prefix_nodes


def _get_prefix_nodes_for_replacement(tree_obj, mutation_node):
    if tree_obj is None or tree_obj.root is None or mutation_node is None:
        return []

    prefix_nodes = []
    _collect_nodes_before_target(tree_obj.root, mutation_node, prefix_nodes)
    return prefix_nodes


def _dependencies_satisfied_for_node(node, available_produces):
    """检查单个节点的消耗是否在当前的产出池中被满足"""
    request_consumes = _get_request_consumes(node)
    if not request_consumes:
        return True

    return request_consumes.issubset(available_produces)


def _subtree_dependencies_satisfied(prefix_nodes, subtree_root):
    """校验将 subtree_root 接入到 prefix_nodes 之后，依赖流是否能够正常运转"""
    available_produces = set(runtime_preprocessing_producers)

    for node in prefix_nodes:
        available_produces.update(_get_request_produces(node))

    for node in _collect_subtree_nodes(subtree_root):
        if not _dependencies_satisfied_for_node(node, available_produces):
            return False
        available_produces.update(_get_request_produces(node))

    return True


def count_path_parameters(path):
    """统计路径中大括号参数的数量 (例如 /users/{id} 返回 1)"""
    if not path:
        return 0

    count = 0
    index = 0
    while index < len(path):
        if path[index] == "{":
            count += 1
            while index < len(path) and path[index] != "}":
                index += 1
        index += 1

    return count


def calculate_prefix_match_length(seq1, seq2):
    if seq1 is None or seq2 is None:
        return 0

    min_len = min(len(seq1), len(seq2))
    match_length = 0
    for index in range(min_len):
        if seq1[index] == seq2[index]:
            match_length += 1
        else:
            break

    return match_length


def _build_endpoint_occurrence_map(nodes_list):
    occurrence_map = {}
    for node in nodes_list:
        request_key = _get_request_key(node.method, node.path)
        occurrence_map[request_key] = occurrence_map.get(request_key, 0) + 1
    return occurrence_map


def _filter_repetitive_candidates(candidate_nodes, tree_obj, parent_node, replaced_node=None):
    """过滤掉会导致序列中某个接口出现次数超过 MAX_ENDPOINT_REPEAT 的候选节点"""
    if not candidate_nodes:
        return []

    current_nodes = tree_obj.get_all_nodes() if tree_obj and tree_obj.root else []
    occurrence_map = _build_endpoint_occurrence_map(current_nodes)

    if replaced_node is not None:
        replaced_key = _get_request_key(replaced_node.method, replaced_node.path)
        if replaced_key in occurrence_map:
            occurrence_map[replaced_key] -= 1
            if occurrence_map[replaced_key] <= 0:
                del occurrence_map[replaced_key]

    parent_key = None
    if parent_node is not None:
        parent_key = _get_request_key(parent_node.method, parent_node.path)

    child_keys = set()
    if replaced_node is not None:
        child_keys = {
            _get_request_key(child.method, child.path)
            for child in replaced_node.children
        }

    filtered_nodes = []
    for candidate in candidate_nodes:
        candidate_key = _get_request_key(candidate.method, candidate.path)

        if parent_key is not None and candidate_key == parent_key:
            continue

        if child_keys and candidate_key in child_keys:
            continue

        if occurrence_map.get(candidate_key, 0) >= MAX_ENDPOINT_REPEAT:
            continue

        filtered_nodes.append(candidate)

    return filtered_nodes


def _build_add_candidate_pool(mutation_node: APINode, tree_obj: MultiTree, template_api: list):
    """为 'Add' 操作构建合法的节点候选池"""
    # 根据类型和类别初筛
    if mutation_node.type == "C" and mutation_node is not tree_obj.root:
        candidate_pool = [node for node in template_api if node.category == mutation_node.category]
    else:
        candidate_pool = [
            node for node in template_api
            if node.category == mutation_node.category or node.type == "C"
        ]

    if not candidate_pool:
        candidate_pool = list(template_api)

    # 启发式规则：新节点的参数数量最多只能比当前节点多 1 个
    current_param_count = count_path_parameters(mutation_node.path)
    valid_pool = [
        node for node in candidate_pool
        if count_path_parameters(node.path) <= current_param_count + 1
    ]

    if not valid_pool:
        valid_pool = [
            node for node in template_api
            if count_path_parameters(node.path) <= current_param_count + 1
        ]
    if not valid_pool:
        return []

    # 依赖检查：必须满足前后文的生产者消费者关系
    prefix_nodes = _get_prefix_nodes_for_addition(tree_obj, mutation_node)
    valid_pool = [
        node for node in valid_pool
        if _subtree_dependencies_satisfied(prefix_nodes, node)
    ]
    if not valid_pool:
        return []

    return _filter_repetitive_candidates(valid_pool, tree_obj, mutation_node)


def _build_replace_candidate_pool(mutation_node: APINode, tree_obj: MultiTree, template_api: list):
    """为 'Replace' 操作构建合法的节点候选池"""
    if mutation_node.type == "C" and mutation_node is not tree_obj.root:
        candidate_pool = [node for node in template_api if node.category == mutation_node.category]
    else:
        candidate_pool = [
            node for node in template_api
            if node.category == mutation_node.category or node.type == "C"
        ]

    if not candidate_pool:
        candidate_pool = list(template_api)

    current_param_count = count_path_parameters(mutation_node.path)
    valid_pool = [
        node for node in candidate_pool
        if count_path_parameters(node.path) <= current_param_count
    ]

    if not valid_pool:
        valid_pool = [
            node for node in template_api
            if count_path_parameters(node.path) <= current_param_count
        ]
    if not valid_pool:
        return []

    prefix_nodes = _get_prefix_nodes_for_replacement(tree_obj, mutation_node)
    valid_pool = [
        node for node in valid_pool
        if _subtree_dependencies_satisfied(prefix_nodes, node)
    ]
    if not valid_pool:
        return []

    if mutation_node is tree_obj.root:
        parent_node = None
    else:
        parent_node = _find_parent(tree_obj, mutation_node)

    current_key = _get_request_key(mutation_node.method, mutation_node.path)
    valid_pool = [
        node for node in valid_pool
        if _get_request_key(node.method, node.path) != current_key
    ]
    if not valid_pool:
        return []

    return _filter_repetitive_candidates(valid_pool, tree_obj, parent_node, mutation_node)


def select_node_by_mab_score(candidate_nodes: list, temperature: float = 100.0):
    """基于 MAB 评分和 Softmax 策略选择单个节点"""
    if not candidate_nodes:
        return None

    scores = [node.score for node in candidate_nodes]
    if not scores:
        return random.choice(candidate_nodes)

    max_score = max(scores)
    weights = []
    for score in scores:
        try:
            # 引入温度参数控制探索度，减去 max_score 防止指数溢出
            weights.append(math.exp((score - max_score) / temperature))
        except OverflowError:
            weights.append(0.0)

    if sum(weights) <= 0:
        return random.choice(candidate_nodes)

    return random.choices(candidate_nodes, weights=weights, k=1)[0]


def select_multiple_nodes_by_mab_score(candidate_nodes: list, sample_size: int, temperature: float = 100.0):
    """基于 MAB 评分抽取多个不重复节点"""
    if not candidate_nodes or sample_size <= 0:
        return []

    remaining = list(candidate_nodes)
    selected = []
    draws = min(sample_size, len(remaining))
    for _ in range(draws):
        chosen = select_node_by_mab_score(remaining, temperature)
        if chosen is None:
            break
        selected.append(chosen)
        remaining.remove(chosen)

    return selected


def update_mab_scores(tree_obj: MultiTree, template_api: list, is_success: bool, new_node: APINode = None, new_coverage_values: set = None):
    """核心：根据执行结果反馈更新模板池中各节点的 MAB 评分"""
    if not tree_obj or not tree_obj.root:
        return

    if new_coverage_values is None:
        new_coverage_values = set()

    participating_values = {node.value for node in tree_obj.get_all_nodes()}

    for template_node in template_api:
        # 如果该节点没参与本次树的构建，跳过更新（仅确保其不低于 1）
        if template_node.value not in participating_values:
            template_node.score = max(template_node.score, 1)
            continue

        if not is_success:
            template_node.score -= 5         # 执行失败，扣分
        elif new_coverage_values:
            if template_node.value in new_coverage_values:
                template_node.score += 10    # 触发新覆盖且是直接贡献者，重赏
            else:
                template_node.score += 5     # 连带贡献，中赏
        else:
            template_node.score += 1         # 成功但无新覆盖，微调

        template_node.score = max(template_node.score, 1) # 维持底线


def _find_parent(tree_obj: MultiTree, target_node: APINode):
    for node in tree_obj.get_all_nodes():
        if target_node in node.children:
            return node
    return None


def _clone_tree(tree_obj: MultiTree):
    cloned_tree = MultiTree()
    cloned_tree.set_root(tree_obj.copy_subtree(tree_obj.root))
    return cloned_tree


def _tree_hash(tree_obj: MultiTree):
    """计算整棵树的拓扑哈希，用于排重"""
    if not tree_obj or not tree_obj.root:
        return None

    tree_signature = "||".join(node.value for node in tree_obj.get_all_nodes())
    return hashlib.sha256(tree_signature.encode("utf-8")).hexdigest()


def _tree_priority(tree_obj: MultiTree):
    """计算整棵树的总优先级(用于 Frontier 淘汰)"""
    if not tree_obj or not tree_obj.root:
        return 0
    return sum(node.score for node in tree_obj.get_all_nodes())


def _decrease_mutation(node: APINode):
    """节点经历变异后降低其活跃度（防止一直死磕同一个节点）"""
    if node is None:
        return
    node.mutation -= 0.1
    if node.mutation <= 0:
        node.mutation = 0.9


def _get_eligible_mutation_indices(tree_obj: MultiTree, operation: str):
    """收集树中适合当前变异操作的节点索引"""
    all_nodes = tree_obj.get_all_nodes()
    eligible_indices = []

    for index, node in enumerate(all_nodes):
        if operation == "add":
            eligible_indices.append(index)
            continue

        # 保护特定的鉴权节点
        if node.type in ("Login", "Logout"):
            continue

        if operation == "replace":
            eligible_indices.append(index)
        elif operation == "delete":
            # 根节点不允许删除
            if index != 0:
                eligible_indices.append(index)

    return eligible_indices


def _weighted_select_index(tree_obj: MultiTree, eligible_indices):
    """基于 mutation 权重随机选择待变异的节点索引"""
    if not eligible_indices:
        return None

    all_nodes = tree_obj.get_all_nodes()
    weights = [max(all_nodes[index].mutation, 0.01) for index in eligible_indices]
    total_weight = sum(weights)
    if total_weight <= 0:
        return random.choice(eligible_indices)

    rand_val = random.uniform(0, total_weight)
    cumulative = 0
    for index, weight in zip(eligible_indices, weights):
        cumulative += weight
        if rand_val <= cumulative:
            return index

    return eligible_indices[-1]


def select_mutation_index(tree_obj: MultiTree, operation: str):
    eligible_indices = _get_eligible_mutation_indices(tree_obj, operation)
    return _weighted_select_index(tree_obj, eligible_indices)


def _select_add_sample_size(candidate_pool_size):
    if candidate_pool_size <= 0:
        return 0
    if candidate_pool_size < 5:
        return 1
    return min(BEAM_CAP, max(1, math.ceil(candidate_pool_size * 0.2)))


def _apply_add_candidate(base_tree: MultiTree, mutation_index: int, template_node: APINode):
    """将候选节点作为子节点添加到树中"""
    candidate_tree = _clone_tree(base_tree)
    mutation_node = candidate_tree.get_all_nodes()[mutation_index]
    new_node = candidate_tree.copy_subtree(template_node)
    mutation_node.add_child(new_node)
    _decrease_mutation(mutation_node)
    return candidate_tree, new_node


def _apply_replace_candidate(base_tree: MultiTree, mutation_index: int, template_node: APINode):
    """用候选节点替换掉原树中的某个节点"""
    candidate_tree = _clone_tree(base_tree)
    all_nodes = candidate_tree.get_all_nodes()
    mutation_node = all_nodes[mutation_index]
    new_node = candidate_tree.copy_subtree(template_node)

    if mutation_index == 0:
        candidate_tree.set_root(new_node)
    else:
        parent_node = _find_parent(candidate_tree, mutation_node)
        if parent_node is None:
            return None, None
        child_index = parent_node.children.index(mutation_node)
        parent_node.children[child_index] = new_node

    return candidate_tree, new_node


def _apply_delete_candidate(base_tree: MultiTree, mutation_index: int):
    """从树中删除指定分支"""
    candidate_tree = _clone_tree(base_tree)
    all_nodes = candidate_tree.get_all_nodes()
    mutation_node = all_nodes[mutation_index]

    if mutation_index == 0:
        return None, None

    parent_node = _find_parent(candidate_tree, mutation_node)
    if parent_node is None:
        return None, None

    child_index = parent_node.children.index(mutation_node)
    parent_node.children.pop(child_index)
    return candidate_tree, None


def check_sequence_parameters(nodes_list):
    """最终的参数与依赖兜底校验器"""
    if not nodes_list:
        return False

    if count_path_parameters(nodes_list[0].path) > 0:
        return False

    prev_param_count = 0
    available_produces = set(runtime_preprocessing_producers)

    for node in nodes_list:
        current_param_count = count_path_parameters(node.path)
        if current_param_count > prev_param_count + 1:
            return False

        if not _dependencies_satisfied_for_node(node, available_produces):
            return False

        available_produces.update(_get_request_produces(node))
        prev_param_count = current_param_count

    return True


def generate_sequence_from_tree(tree_obj: MultiTree):
    """将树结构展平并格式化为序列字典格式"""
    if tree_obj is None or tree_obj.root is None:
        return None

    current_nodes = tree_obj.get_all_nodes()
    if not check_sequence_parameters(current_nodes):
        return None

    return [
        {
            "method": node.method,
            "path": node.path,
            "tag": node.category,
        }
        for node in current_nodes
    ]


def generate_sequence_according_to_tree():
    global tree
    global previous_preList

    if tree is None or tree.root is None:
        return [], 0

    current_preList = tree.preorder_traversal()
    prefix_match_length = 0
    if previous_preList is not None:
        prefix_match_length = calculate_prefix_match_length(previous_preList, current_preList)

    sequence = generate_sequence_from_tree(tree)
    previous_preList = current_preList
    if sequence is None:
        return [], prefix_match_length

    return [sequence], prefix_match_length


def select_generation_operation(generation_index: int):
    """策略调度：前 5 代主要以增加节点(探索)为主，随后放开混合变异"""
    if generation_index <= 5:
        return "add"
    return random.choice(["add", "replace", "delete"])


def _append_generation_candidate(candidate_entries, generation_seen_hashes, candidate_tree, new_node, operation):
    """打包候选序列，并将其打印到 main.txt 日志中"""
    if candidate_tree is None or candidate_tree.root is None:
        return

    tree_hash = _tree_hash(candidate_tree)
    if tree_hash is None:
        return

    if tree_hash in tested_tree_hashes or tree_hash in generation_seen_hashes:
        return

    generation_seen_hashes.add(tree_hash)
    tested_tree_hashes.add(tree_hash)

    sequence = generate_sequence_from_tree(candidate_tree)
    if sequence is None:
        return

    current_tree_score = _tree_priority(candidate_tree)
    seq_str = " -> ".join([f"{req['method']} {req['path']}" for req in sequence])
    log_msg = f"[Tree Mutation Candidate] Operation: {operation} | Score: {current_tree_score} | Sequence: {seq_str}"
    
    try:
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(log_msg + "\n")
    except Exception:
        pass

    candidate_entries.append(
        {
            "tree": candidate_tree,
            "tree_hash": tree_hash,
            "sequence": sequence,
            "new_node": new_node,
            "operation": operation,
            "tree_size": len(candidate_tree.get_all_nodes()),
            "tree_priority": _tree_priority(candidate_tree),
        }
    )


def prepare_generation_candidates(frontier, generation_index: int, template_api=None):
    """生成一批候选测试序列的核心主引擎口"""
    if template_api is None:
        template_api = templateAPI

    operation = select_generation_operation(generation_index)
    candidate_entries = []
    generation_seen_hashes = set()

    # 遍历当前前沿队列中的所有优势树，进行变异
    for frontier_tree in frontier:
        if frontier_tree is None or frontier_tree.root is None:
            continue

        mutation_index = select_mutation_index(frontier_tree, operation)
        if mutation_index is None:
            continue

        mutation_node = frontier_tree.get_all_nodes()[mutation_index]

        if operation == "add":
            candidate_pool = _build_add_candidate_pool(mutation_node, frontier_tree, template_api)
            sample_size = _select_add_sample_size(len(candidate_pool))
            selected_templates = select_multiple_nodes_by_mab_score(candidate_pool, sample_size)
            for template_node in selected_templates:
                candidate_tree, new_node = _apply_add_candidate(frontier_tree, mutation_index, template_node)
                _append_generation_candidate(candidate_entries, generation_seen_hashes, candidate_tree, new_node, operation)
        elif operation == "replace":
            candidate_pool = _build_replace_candidate_pool(mutation_node, frontier_tree, template_api)
            selected_template = select_node_by_mab_score(candidate_pool)
            if selected_template is None:
                continue
            candidate_tree, new_node = _apply_replace_candidate(frontier_tree, mutation_index, selected_template)
            _append_generation_candidate(candidate_entries, generation_seen_hashes, candidate_tree, new_node, operation)
        else:
            candidate_tree, new_node = _apply_delete_candidate(frontier_tree, mutation_index)
            _append_generation_candidate(candidate_entries, generation_seen_hashes, candidate_tree, new_node, operation)

    return operation, candidate_entries


def build_next_frontier(successful_candidates):
    """根据本世代序列的执行表现，挑选出下一代的种子树 (Frontier)"""
    deduplicated_candidates = {}
    for candidate in successful_candidates:
        candidate_hash = candidate["tree_hash"]
        candidate_key = (
            candidate.get("new_coverage_count", 0), # 最看重新覆盖率
            candidate.get("tree_size", 0),          # 树形大小
            candidate.get("tree_priority", 0),      # MAB总评分
        )
        existing = deduplicated_candidates.get(candidate_hash)
        if existing is None:
            deduplicated_candidates[candidate_hash] = candidate
            continue

        existing_key = (
            existing.get("new_coverage_count", 0),
            existing.get("tree_size", 0),
            existing.get("tree_priority", 0),
        )
        if candidate_key > existing_key:
            deduplicated_candidates[candidate_hash] = candidate

    # 按照优先级由高到低排序
    ranked_candidates = sorted(
        deduplicated_candidates.values(),
        key=lambda candidate: (
            candidate.get("new_coverage_count", 0),
            candidate.get("tree_size", 0),
            candidate.get("tree_priority", 0),
        ),
        reverse=True,
    )

    selected_candidates = ranked_candidates[:FRONTIER_CAP] # 截断保留最优的 FRONTIER_CAP 个
    next_frontier = [candidate["tree"] for candidate in selected_candidates]
    return next_frontier, selected_candidates


def _filter_no_duplicate_candidates(candidate_nodes, tree_obj):
    if not candidate_nodes or tree_obj is None or tree_obj.root is None:
        return []

    existing_keys = {
        _get_request_key(node.method, node.path)
        for node in tree_obj.get_all_nodes()
    }

    return [
        candidate for candidate in candidate_nodes
        if _get_request_key(candidate.method, candidate.path) not in existing_keys
    ]


PHASE2_NON_DELETE_METHOD_ORDER = ("POST", "GET", "PUT")


def _split_path_segments(path):
    normalized_path = _normalize_path(path)
    if not normalized_path or normalized_path == "/":
        return []
    return [segment for segment in normalized_path.strip("/").split("/") if segment]


def _is_path_prefix(parent_path, child_path):
    parent_segments = _split_path_segments(parent_path)
    child_segments = _split_path_segments(child_path)

    if len(child_segments) <= len(parent_segments):
        return False

    return child_segments[:len(parent_segments)] == parent_segments


def _build_phase2_path_catalog(template_api):
    path_catalog = {}
    for node in template_api:
        method_key = _normalize_method(node.method)
        if method_key not in ("POST", "GET", "PUT", "DELETE"):
            continue

        path_key = _normalize_path(node.path)
        if not path_key:
            continue

        method_map = path_catalog.setdefault(path_key, {})
        if method_key not in method_map:
            method_map[method_key] = node

    return path_catalog


def _select_phase2_root_paths(successful_endpoints_with_method, path_catalog):
    root_paths = []
    seen_paths = set()

    for endpoint_info in successful_endpoints_with_method or []:
        method_key = _normalize_method(endpoint_info.get("method"))
        path_key = _normalize_path(endpoint_info.get("endpoint") or endpoint_info.get("path"))

        if method_key != "POST":
            continue
        if not path_key or path_key not in path_catalog:
            continue
        if count_path_parameters(path_key) > 0:
            continue
        if path_key in seen_paths:
            continue

        seen_paths.add(path_key)
        root_paths.append(path_key)

    return root_paths


def _build_phase2_parent_map(relevant_paths, root_path):
    unique_paths = sorted(
        set(relevant_paths),
        key=lambda current_path: (len(_split_path_segments(current_path)), len(current_path), current_path),
    )

    parent_map = {root_path: None}
    for current_path in unique_paths:
        if current_path == root_path:
            continue

        best_parent = None
        best_depth = -1
        for candidate_parent in unique_paths:
            if candidate_parent == current_path:
                continue
            if not _is_path_prefix(candidate_parent, current_path):
                continue

            candidate_depth = len(_split_path_segments(candidate_parent))
            if candidate_depth > best_depth:
                best_parent = candidate_parent
                best_depth = candidate_depth

        if best_parent is not None:
            parent_map[current_path] = best_parent

    return parent_map


def _build_phase2_children_map(parent_map):
    children_map = {}
    for child_path, parent_path in parent_map.items():
        if parent_path is None:
            continue
        children_map.setdefault(parent_path, []).append(child_path)
    return children_map


def _build_phase2_path_chain(root_path, leaf_path, parent_map):
    current_path = leaf_path
    chain = []
    visited_paths = set()

    while current_path is not None and current_path not in visited_paths:
        visited_paths.add(current_path)
        chain.append(current_path)
        current_path = parent_map.get(current_path)

    chain.reverse()
    if not chain or chain[0] != root_path:
        return []

    return chain


def _can_append_phase2_node(sequence_nodes, candidate_node):
    if candidate_node is None:
        return False

    candidate_key = _get_request_key(candidate_node.method, candidate_node.path)
    existing_keys = {
        _get_request_key(node.method, node.path)
        for node in sequence_nodes
    }
    if candidate_key in existing_keys:
        return False

    return check_sequence_parameters(sequence_nodes + [candidate_node])


def _build_phase2_sequence_from_chain(path_chain, path_catalog):
    sequence_nodes = []

    for path_key in path_chain:
        method_map = path_catalog.get(path_key, {})
        for method_key in PHASE2_NON_DELETE_METHOD_ORDER:
            candidate_node = method_map.get(method_key)
            if _can_append_phase2_node(sequence_nodes, candidate_node):
                sequence_nodes.append(candidate_node)

    for path_key in reversed(path_chain):
        candidate_node = path_catalog.get(path_key, {}).get("DELETE")
        if _can_append_phase2_node(sequence_nodes, candidate_node):
            sequence_nodes.append(candidate_node)

    return sequence_nodes


def prepare_phase2_branch_plans(successful_endpoints_with_method, template_api=None):
    if template_api is None:
        template_api = templateAPI

    if not template_api:
        template_api = _build_template_api()

    path_catalog = _build_phase2_path_catalog(template_api)
    root_paths = _select_phase2_root_paths(successful_endpoints_with_method, path_catalog)

    branch_plans = []
    seen_signatures = set()
    next_plan_id = 0

    for root_path in root_paths:
        relevant_paths = [
            current_path for current_path in path_catalog
            if current_path == root_path or _is_path_prefix(root_path, current_path)
        ]
        if root_path not in relevant_paths:
            relevant_paths.append(root_path)

        parent_map = _build_phase2_parent_map(relevant_paths, root_path)
        children_map = _build_phase2_children_map(parent_map)
        leaf_paths = sorted(
            [
                current_path for current_path in relevant_paths
                if current_path != root_path and not children_map.get(current_path)
            ],
            key=lambda current_path: (len(_split_path_segments(current_path)), current_path),
        )
        if not leaf_paths:
            leaf_paths = [root_path]

        for leaf_path in leaf_paths:
            path_chain = _build_phase2_path_chain(root_path, leaf_path, parent_map)
            if not path_chain:
                continue

            sequence_nodes = _build_phase2_sequence_from_chain(path_chain, path_catalog)
            if len(sequence_nodes) < 2:
                continue

            sequence = [
                {
                    "method": node.method,
                    "path": node.path,
                    "tag": node.category,
                }
                for node in sequence_nodes
            ]
            signature = tuple(
                _get_request_key(request["method"], request["path"])
                for request in sequence
            )
            if signature in seen_signatures:
                continue

            seen_signatures.add(signature)
            branch_plans.append(
                {
                    "plan_id": next_plan_id,
                    "root_path": root_path,
                    "leaf_path": leaf_path,
                    "sequence": sequence,
                }
            )
            next_plan_id += 1

    return branch_plans


def _build_template_api():
    """解析外部 JSON，构建 MAB 变异算法的基础武器库(模板池)"""
    global api_paths

    if api_paths is None:
        api_paths = organize_json()

    tag_counts = {}
    for api in api_paths:
        category = api.get("tag", "default").split(".")[0]
        tag_counts[category] = tag_counts.get(category, 0) + 1

    base_score = 2
    built_template_api = []
    for api in api_paths:
        tag = api.get("tag", "default")
        method = api.get("method", "get")
        path = api.get("path", "")
        crud_type = api.get("crud_type", "")
        initial_score = max(tag_counts.get(tag.split(".")[0], 1) * base_score, 100)
        built_template_api.append(
            APINode(
                category=tag.split(".")[0],
                type=crud_type,
                path=path,
                method=method,
                mutation=0.9,
                score=initial_score,
            )
        )

    return built_template_api


def _select_root_node(successful_endpoints):
    """从成功探活的接口池中选择初始构建的树根结点"""
    global api_paths
    global templateAPI
    global last_root_request_key

    if api_paths is None:
        api_paths = organize_json()

    successful_api_paths = []
    for endpoint in successful_endpoints:
        for api_path in api_paths:
            possible_endpoints = [api_path["path"], "/v4" + api_path["path"]]
            if endpoint in possible_endpoints:
                successful_api_paths.append(api_path["path"])

    c_type_candidates = [
        api for api in templateAPI
        if api.type == "C" and api.path in successful_api_paths
    ]
    fallback_candidates = [
        api for api in templateAPI
        if api.path in successful_api_paths
    ]
    all_c_candidates = [api for api in templateAPI if api.type == "C"]

    # 优先级下降：成功探测且是 Create -> 成功探测的任意接口 -> 所有的 Create -> 所有模板
    root_candidates = c_type_candidates or fallback_candidates or all_c_candidates or list(templateAPI)
    if not root_candidates:
        return None

    # 避免一直选到死板的同一个根结点
    if last_root_request_key is not None and len(root_candidates) > 1:
        filtered_candidates = [
            api for api in root_candidates
            if _get_request_key(api.method, api.path) != last_root_request_key
        ]
        if filtered_candidates:
            root_candidates = filtered_candidates

    selected_root = select_node_by_mab_score(root_candidates)
    if selected_root is None:
        selected_root = random.choice(root_candidates)

    last_root_request_key = _get_request_key(selected_root.method, selected_root.path)
    return selected_root


def _init_APItree_(successful_endpoints: list, preserve_template: bool = False):
    """初始化 API 树生成引擎的主入口"""
    global tree
    global templateAPI
    global tested_tree_hashes

    if not preserve_template or not templateAPI:
        templateAPI = _build_template_api()
        if not preserve_template:
            tested_tree_hashes = set()

    selected_root = _select_root_node(successful_endpoints)
    if selected_root is None:
        tree = MultiTree()
        return tree, templateAPI

    tree = MultiTree()
    tree.set_root(tree.copy_subtree(selected_root))

    root_hash = _tree_hash(tree)
    if root_hash is not None:
        tested_tree_hashes.add(root_hash)

    return tree, templateAPI


def adjust_tree():
    global tree
    global templateAPI

    if tree is None or tree.root is None:
        return tree, None, None

    _, candidates = prepare_generation_candidates([tree], 1, templateAPI)
    if not candidates:
        return tree, None, None

    selected_candidate = candidates[0]
    previous_tree = _clone_tree(tree)
    tree = selected_candidate["tree"]
    return tree, previous_tree, selected_candidate.get("new_node")


def add_tree_to_template(tree_to_add: MultiTree):
    """将表现优异的树结构合并打包到模板池供后续抽签"""
    global templateAPI

    if tree_to_add and tree_to_add.root:
        copied_root = tree_to_add.copy_subtree(tree_to_add.root)
        if copied_root:
            templateAPI.append(copied_root)
            return True

    return False