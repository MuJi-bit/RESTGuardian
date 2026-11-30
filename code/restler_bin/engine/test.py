import random
import engine.core.tree as tree  # 导入你写好的 tree.py

def run_real_test():
    print("========== 0. 解析 Swagger 文档 (调用 readJson.py) ==========")
    print("⏳ 正在读取 JSON 文件并请求大模型进行语义分类，这可能需要一点时间...\n")
    
    # 1. 直接调用 tree.py 里的 organize_json()
    # 注意：请确保你的 json 文件已经放在了 restler_bin/Compile/preprocessed/ 目录下
    api_paths = tree.organize_json()
    
    if not api_paths:
        print("❌ 解析 Swagger 失败，请检查 readJson.py 中的目录路径和文件是否存在！")
        return
        
    print(f"\n✅ 成功解析并分类了 {len(api_paths)} 个 API 端点。")

    print("\n========== 1. 测试初始化 (Init Tree) ==========")
    # 为了模拟第一阶段 (单独渲染) 的成功结果，我们从解析出的 API 中找 C (Create) 类型的端点
    c_type_paths = [api['path'] for api in api_paths if api['crud_type'] == 'C']
    
    if c_type_paths:
        # 随机挑选一个 C 类端点作为“成功跑通”的种子
        successful_endpoints = [random.choice(c_type_paths)]
    else:
        # 如果 Swagger 里压根没有 C 类型的，随便挑第一个
        successful_endpoints = [api_paths[0]['path']]
        
    print(f"🌱 模拟第一阶段成功的端点 (Seed): {successful_endpoints[0]}")
    
    # 将解析好的数据赋给 tree 的全局变量，避免 _init_APItree_ 内部再次调用大模型浪费 token 和时间
    tree.api_paths = api_paths 
    
    # 初始化树
    my_tree, template_api = tree._init_APItree_(successful_endpoints)
    
    print(f"\n[初始化的 Template API 权重库 (共 {len(template_api)} 个)]:")
    for node in template_api:
        print(f"  - {node.method:<6} {node.path:<40} | 初始Score: {node.score}")

    print("\n========== 2. 模拟 Fuzzing 变异循环 (运行 10 轮) ==========")
    # 模拟 driver.py 中的多次循环
    for i in range(1, 11):
        print(f"\n--- 第 {i} 轮 Fuzzing ---")
        
        # 1. 调整/变异树结构
        my_tree, pre_tree, new_node = tree.adjust_tree()
        print(f"执行了变异操作。当前树高度: {my_tree.get_height()}，总节点数: {len(my_tree.get_all_nodes())}")
        
        # 2. 从树中生成确定的 API 序列，并检查参数限制
        combinations, prefix_match_len = tree.generate_sequence_according_to_tree()
        
        # 3. 模拟请求执行与 MAB 分数结算
        if combinations:
            seq = combinations[0]
            seq_str = " -> ".join([f"[{api['method']}] {api['path']}" for api in seq])
            print(f"✅ 生成合规序列: {seq_str}")
            
            # 模拟执行：假设生成的序列长度 >= 3 我们就假装它在实机上执行成功了，否则认为失败
            is_success_in_real_world = len(seq) >= 3 
            tree.update_mab_scores(my_tree, template_api, is_success=is_success_in_real_world, new_node=new_node)
            if is_success_in_real_world:
                print("   [模拟执行] 响应 200/201 成功！奖励分数 (+100/150)。")
            else:
                # my_tree, template_api = tree._init_APItree_(successful_endpoints, preserve_template=True)
                print("   [模拟执行] 响应 400 失败。扣除分数 (-10)。")
        else:
            print("❌ 序列畸形 (违反参数依赖规则)，被生成器拦截跳过。")
            # 序列不合法，按失败扣分
            tree.update_mab_scores(my_tree, template_api, is_success=False)
            # my_tree, template_api = tree._init_APItree_(successful_endpoints, preserve_template=True)

    print("\n========== 3. 测试多臂老虎机 (MAB) 学习成果 ==========")
    print("经过 10 轮测试后，各个端点的权重变化 (你可以观察哪些端点分数变高了)：")
    # 按分数从高到低排序打印，更直观
    sorted_template = sorted(template_api, key=lambda x: x.score, reverse=True)
    for node in sorted_template:
        print(f"{node.method:<6} {node.path:<40} | 最终Score: {node.score}")

if __name__ == "__main__":
    run_real_test()