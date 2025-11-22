import pandas as pd
import networkx as nx
import os


class GephiExporter:
    def __init__(self):
        pass

    def export_for_gephi(self, G, results, target_character):
        """导出 Gephi 分析所需的数据文件"""
        try:
            # 创建 Gephi 目录
            os.makedirs('results/gephi', exist_ok=True)

            # 导出节点数据
            self.export_nodes(G, results)

            # 导出边数据
            self.export_edges(G)

            # 导出完整的 GEXF 文件（Gephi 原生格式）
            self.export_gexf(G, results, target_character)

            print("✅ Gephi 数据导出完成")
            print("📁 Gephi 文件保存在: results/gephi/")

        except Exception as e:
            print(f"❌ Gephi 数据导出失败: {e}")

    def export_nodes(self, G, results):
        """导出节点数据"""
        nodes_data = []
        centrality_data = results['centrality_metrics']['all_nodes']

        for node in G.nodes():
            node_info = {
                'Id': node,
                'Label': node,
                'Type': G.nodes[node].get('type', 'unknown'),
                'Role': G.nodes[node].get('role', 'unknown'),
                'Degree': G.degree(node),
                'Weighted_Degree': sum([G[node][neighbor].get('weight', 1) for neighbor in G.neighbors(node)]),
            }

            # 添加中心性指标
            for metric_name, metric_dict in centrality_data.items():
                node_info[f'{metric_name}_centrality'] = metric_dict.get(node, 0)

            nodes_data.append(node_info)

        nodes_df = pd.DataFrame(nodes_data)

        # 保存为 CSV
        nodes_df.to_csv('results/gephi/nodes.csv', index=False, encoding='utf-8-sig')

        # 保存为 Excel（可选）
        nodes_df.to_excel('results/gephi/nodes.xlsx', index=False)

        print("✅ 节点数据已导出")

    def export_edges(self, G):
        """导出边数据"""
        edges_data = []

        for u, v, data in G.edges(data=True):
            edge_info = {
                'Source': u,
                'Target': v,
                'Type': 'Undirected',
                'Weight': data.get('weight', 1),
                'Edge_Type': data.get('type', 'interaction')
            }
            edges_data.append(edge_info)

        edges_df = pd.DataFrame(edges_data)

        # 保存为 CSV
        edges_df.to_csv('results/gephi/edges.csv', index=False, encoding='utf-8-sig')

        # 保存为 Excel（可选）
        edges_df.to_excel('results/gephi/edges.xlsx', index=False)

        print("✅ 边数据已导出")

    def export_gexf(self, G, results, target_character):
        """导出 GEXF 文件（Gephi 原生格式）"""
        try:
            # 为节点添加属性
            centrality_data = results['centrality_metrics']['all_nodes']

            for node in G.nodes():
                # 添加节点属性
                G.nodes[node]['label'] = node
                G.nodes[node]['type'] = G.nodes[node].get('type', 'unknown')
                G.nodes[node]['role'] = G.nodes[node].get('role', 'unknown')
                G.nodes[node]['degree'] = G.degree(node)

                # 计算加权度
                weighted_degree = sum([G[node][neighbor].get('weight', 1) for neighbor in G.neighbors(node)])
                G.nodes[node]['weighted_degree'] = weighted_degree

                # 添加中心性指标
                for metric_name, metric_dict in centrality_data.items():
                    G.nodes[node][f'{metric_name}_centrality'] = metric_dict.get(node, 0)

                # 标记目标角色
                G.nodes[node]['is_target'] = 1 if node == target_character else 0

            # 为边添加属性
            for u, v, data in G.edges(data=True):
                data['label'] = f"{u}-{v}"
                data['edge_type'] = data.get('type', 'interaction')

            # 导出 GEXF 文件
            nx.write_gexf(G, 'results/gephi/honglou_network.gexf', encoding='utf-8', prettyprint=True)
            print("✅ GEXF 文件已导出")

        except Exception as e:
            print(f"❌ GEXF 导出失败: {e}")

    def create_gephi_guide(self):
        """创建 Gephi 使用指南"""
        guide_content = """
Gephi 使用指南 - 《红楼梦》社交网络分析

1. 打开 Gephi
   - 下载并安装 Gephi: https://gephi.org/
   - 启动 Gephi

2. 导入数据
   - 方法1: 直接导入 GEXF 文件
     * 文件 → 打开 → 选择 results/gephi/honglou_network.gexf

   - 方法2: 分别导入节点和边
     * 数据资料表 → 导入电子表格
     * 先导入 nodes.csv，设置:
       - 节点 Id 列: Id
       - 节点 Label 列: Label
     * 再导入 edges.csv，设置:
       - 边 Source 列: Source
       - 边 Target 列: Target

3. 网络布局
   - 在"布局"面板中选择布局算法:
     * Force Atlas 2: 显示整体结构
     * Fruchterman Reingold: 强调社区结构
     * Yifan Hu: 快速布局，适合大型网络

4. 节点样式设置
   - 大小: 根据 Degree 或 Weighted_Degree
   - 颜色: 根据 Type (main/secondary) 或 社区
   - 标签: 显示角色名称

5. 边样式设置
   - 粗细: 根据 Weight (互动强度)
   - 颜色: 根据 Edge_Type

6. 统计分析
   - 统计面板 → 运行网络指标计算:
     * 平均度
     * 网络直径
     * 模块化 (社区检测)
     * 图密度

7. 过滤和筛选
   - 使用过滤器面板:
     * 按度中心性筛选重要节点
     * 按权重筛选重要关系
     * 按角色类型筛选

8. 导出可视化结果
   - 文件 → 导出 → SVG/PDF/PNG
   - 调整分辨率后导出高质量图片

推荐的分析步骤:
1. 使用 Force Atlas 2 布局
2. 节点大小按度中心性设置
3. 节点颜色按角色类型设置
4. 边粗细按权重设置
5. 运行模块化算法检测社区
6. 使用度中心性过滤器突出核心角色
"""

        with open('results/gephi/gephi_使用指南.txt', 'w', encoding='utf-8') as f:
            f.write(guide_content)

        print("✅ Gephi 使用指南已生成")