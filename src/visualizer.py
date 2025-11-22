import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
import numpy as np
import seaborn as sns
from matplotlib import cm
import matplotlib.font_manager as fm
import os


class Visualizer:
    def __init__(self):
        # 强制设置中文字体
        self.setup_chinese_font()
        plt.style.use('default')
        self.colors = plt.cm.Set3(np.linspace(0, 1, 12))

    def setup_chinese_font(self):
        """设置中文字体"""
        try:
            # 方法1: 直接设置字体路径
            font_paths = [
                'C:/Windows/Fonts/simhei.ttf',  # 黑体
                'C:/Windows/Fonts/msyh.ttc',  # 微软雅黑
                'C:/Windows/Fonts/simkai.ttf',  # 楷体
                'C:/Windows/Fonts/simsun.ttc',  # 宋体
            ]

            for font_path in font_paths:
                if os.path.exists(font_path):
                    # 添加字体到字体管理器
                    fm.fontManager.addfont(font_path)
                    font_prop = fm.FontProperties(fname=font_path)
                    self.font_name = font_prop.get_name()

                    # 设置全局字体
                    plt.rcParams['font.family'] = self.font_name
                    plt.rcParams['font.sans-serif'] = [self.font_name, 'DejaVu Sans']
                    plt.rcParams['axes.unicode_minus'] = False
                    print(f"✅ 成功设置中文字体: {self.font_name}")
                    return

            # 方法2: 使用字体名称
            chinese_fonts = ['SimHei', 'Microsoft YaHei', 'KaiTi', 'SimSun', 'FangSong']
            available_fonts = [f.name for f in fm.fontManager.ttflist]

            for font in chinese_fonts:
                if font in available_fonts:
                    plt.rcParams['font.family'] = font
                    plt.rcParams['font.sans-serif'] = [font, 'DejaVu Sans']
                    plt.rcParams['axes.unicode_minus'] = False
                    self.font_name = font
                    print(f"✅ 使用中文字体: {font}")
                    return

            # 方法3: 如果以上都失败，使用默认设置
            plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
            plt.rcParams['axes.unicode_minus'] = False
            self.font_name = 'SimHei'
            print("⚠️  使用默认中文字体设置")

        except Exception as e:
            print(f"❌ 字体设置失败: {e}")
            # 最后的备选方案
            plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
            plt.rcParams['axes.unicode_minus'] = False
            self.font_name = 'SimHei'

    def set_chinese_font_for_axes(self, ax):
        """为坐标轴设置中文字体"""
        try:
            # 设置标题字体
            ax.title.set_fontfamily(self.font_name)

            # 设置x轴和y轴标签字体
            ax.xaxis.label.set_fontfamily(self.font_name)
            ax.yaxis.label.set_fontfamily(self.font_name)

            # 设置刻度标签字体
            for label in ax.get_xticklabels():
                label.set_fontfamily(self.font_name)
            for label in ax.get_yticklabels():
                label.set_fontfamily(self.font_name)

        except Exception as e:
            print(f"设置坐标轴字体失败: {e}")

    def create_all_visualizations(self, G, results, target_character):
        """创建所有可视化图表"""
        try:
            self.plot_centrality_analysis(results, target_character)
            self.plot_temporal_trends(results)
            self.plot_network_structure(G, results, target_character)
            self.plot_ego_network(G, target_character)
            self.plot_character_relationships(G, target_character)
            self.save_network_data(G, results)
            print("✅ 所有可视化图表生成完成")
        except Exception as e:
            print(f"❌ 可视化生成错误: {e}")

    def plot_centrality_analysis(self, results, target_character):
        """绘制中心性分析图"""
        centrality = results['centrality_metrics']['target_node']

        if not centrality:
            print("⚠️  中心性数据为空，跳过中心性分析图")
            return

        fig, ax = plt.subplots(figsize=(12, 8))

        try:
            metrics = list(centrality.keys())
            values = list(centrality.values())

            # 翻译指标名称
            metric_names = {
                'degree': '度中心性',
                'betweenness': '介数中心性',
                'closeness': '接近中心性',
                'eigenvector': '特征向量中心性'
            }

            display_metrics = [metric_names.get(metric, metric) for metric in metrics]

            bars = ax.bar(display_metrics, values, color=self.colors[:len(metrics)], alpha=0.8)

            # 添加数值标签
            for bar, value in zip(bars, values):
                ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                        f'{value:.3f}', ha='center', va='bottom', fontsize=10)

            ax.set_title(f'{target_character} - 中心性指标分析', fontsize=14, fontfamily=self.font_name)
            ax.set_ylabel('中心性值', fontfamily=self.font_name)
            ax.set_xlabel('指标类型', fontfamily=self.font_name)

            # 设置x轴刻度标签
            ax.set_xticks(range(len(display_metrics)))
            ax.set_xticklabels(display_metrics, fontfamily=self.font_name, rotation=45)

            ax.grid(True, alpha=0.3)

            # 强制设置坐标轴字体
            self.set_chinese_font_for_axes(ax)

            plt.tight_layout()
            plt.savefig('results/metrics/centrality_analysis.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("✅ 中心性分析图已保存")

        except Exception as e:
            print(f"❌ 中心性分析图生成失败: {e}")
            plt.close()

    def plot_temporal_trends(self, results):
        """绘制时间趋势图"""
        temporal = results['temporal_analysis']

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))

        try:
            # 中心性趋势
            ax1.plot(temporal['chapters'], temporal['degree_trend'],
                     marker='o', linewidth=2, label='度中心性', color='blue')
            ax1.plot(temporal['chapters'], temporal['betweenness_trend'],
                     marker='s', linewidth=2, label='介数中心性', color='red')

            ax1.set_title('贾宝玉网络指标时间趋势 (1-20章)', fontsize=14, fontfamily=self.font_name)
            ax1.set_xlabel('章节', fontfamily=self.font_name)
            ax1.set_ylabel('中心性值', fontfamily=self.font_name)

            # 设置图例字体
            legend1 = ax1.legend(prop={'family': self.font_name})
            ax1.grid(True, alpha=0.3)

            # 互动类型趋势
            ax2.plot(temporal['chapters'], temporal['formal_interactions'],
                     marker='^', linewidth=2, label='正式互动', color='orange')
            ax2.plot(temporal['chapters'], temporal['private_interactions'],
                     marker='d', linewidth=2, label='私人互动', color='green')

            ax2.set_title('互动类型变化趋势', fontsize=14, fontfamily=self.font_name)
            ax2.set_xlabel('章节', fontfamily=self.font_name)
            ax2.set_ylabel('互动次数', fontfamily=self.font_name)

            # 设置图例字体
            legend2 = ax2.legend(prop={'family': self.font_name})
            ax2.grid(True, alpha=0.3)

            # 强制设置坐标轴字体
            self.set_chinese_font_for_axes(ax1)
            self.set_chinese_font_for_axes(ax2)

            plt.tight_layout()
            plt.savefig('results/metrics/temporal_trends.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("✅ 时间趋势图已保存")

        except Exception as e:
            print(f"❌ 时间趋势图生成失败: {e}")
            plt.close()

    def plot_network_structure(self, G, results, target_character):
        """绘制网络结构图"""
        if G.number_of_nodes() == 0:
            print("⚠️  网络为空，跳过网络结构图")
            return

        fig, ax = plt.subplots(figsize=(16, 12))

        try:
            # 使用spring布局
            pos = nx.spring_layout(G, k=2, iterations=50, seed=42)

            # 节点颜色和大小
            node_colors = []
            node_sizes = []

            for node in G.nodes():
                if node == target_character:
                    node_colors.append('red')
                    node_sizes.append(2000)
                elif G.nodes[node].get('type') == 'main':
                    node_colors.append('orange')
                    node_sizes.append(1200)
                else:
                    node_colors.append('lightblue')
                    node_sizes.append(800)

            # 边权重
            edge_weights = [G[u][v].get('weight', 1) for u, v in G.edges()]
            if edge_weights:
                max_weight = max(edge_weights)
                edge_widths = [2 * (w / max_weight) for w in edge_weights]
            else:
                edge_widths = [1] * len(G.edges())

            # 绘制网络
            nx.draw_networkx_nodes(G, pos, node_color=node_colors,
                                   node_size=node_sizes, alpha=0.9, edgecolors='black', ax=ax)

            # 绘制边
            nx.draw_networkx_edges(G, pos, alpha=0.7, edge_color='gray', width=edge_widths, ax=ax)

            # 绘制标签 - 使用字体设置
            labels = {node: node for node in G.nodes()}
            nx.draw_networkx_labels(G, pos, labels, font_size=10, font_family=self.font_name, ax=ax)

            ax.set_title(f"《红楼梦》1-20章社交网络结构\n核心角色: {target_character}", fontsize=16, fontfamily=self.font_name)
            ax.axis('off')

            plt.tight_layout()
            plt.savefig('results/networks/network_structure.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("✅ 网络结构图已保存")

        except Exception as e:
            print(f"❌ 网络结构图生成失败: {e}")
            plt.close()

    def plot_ego_network(self, G, target_character, radius=1):
        """绘制自我中心网络"""
        if target_character not in G:
            print(f"⚠️  {target_character} 不在网络中，跳过自我中心网络图")
            return

        fig, ax = plt.subplots(figsize=(14, 10))

        try:
            ego_net = nx.ego_graph(G, target_character, radius=radius)
            pos = nx.spring_layout(ego_net, seed=42)

            # 节点颜色
            node_colors = ['red' if node == target_character else 'lightblue'
                           for node in ego_net.nodes()]

            # 节点大小
            node_sizes = [2000 if node == target_character else 800
                          for node in ego_net.nodes()]

            nx.draw_networkx_nodes(ego_net, pos, node_color=node_colors,
                                   node_size=node_sizes, alpha=0.7, edgecolors='black', ax=ax)
            nx.draw_networkx_edges(ego_net, pos, alpha=0.5, edge_color='gray', ax=ax)

            # 绘制标签 - 使用字体设置
            nx.draw_networkx_labels(ego_net, pos, font_size=9, font_family=self.font_name, ax=ax)

            ax.set_title(f'{target_character}的自我中心网络 (半径={radius})',
                         fontsize=14, fontfamily=self.font_name)
            ax.axis('off')

            plt.tight_layout()
            plt.savefig('results/networks/ego_network.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("✅ 自我中心网络图已保存")

        except Exception as e:
            print(f"❌ 自我中心网络图生成失败: {e}")
            plt.close()

    def plot_character_relationships(self, G, target_character):
        """绘制角色关系强度图"""
        if target_character not in G:
            return

        fig, ax = plt.subplots(figsize=(12, 8))

        try:
            # 获取与目标角色的所有连接
            relationships = []
            for neighbor in G.neighbors(target_character):
                weight = G[target_character][neighbor].get('weight', 1)
                relationships.append((neighbor, weight))

            # 按权重排序
            relationships.sort(key=lambda x: x[1], reverse=True)

            # 取前15个关系
            top_relationships = relationships[:15]
            characters = [rel[0] for rel in top_relationships]
            weights = [rel[1] for rel in top_relationships]

            # 创建水平条形图
            y_pos = np.arange(len(characters))

            ax.barh(y_pos, weights, color='skyblue', alpha=0.8)
            ax.set_yticks(y_pos)
            ax.set_yticklabels(characters, fontfamily=self.font_name)
            ax.set_xlabel('关系强度', fontfamily=self.font_name)
            ax.set_title(f'{target_character}的主要关系强度', fontfamily=self.font_name, fontsize=14)

            # 添加数值标签
            for i, v in enumerate(weights):
                ax.text(v + 0.1, i, str(v), va='center', fontsize=9)

            # 强制设置坐标轴字体
            self.set_chinese_font_for_axes(ax)

            plt.tight_layout()
            plt.savefig('results/metrics/relationship_strength.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("✅ 角色关系强度图已保存")

        except Exception as e:
            print(f"❌ 角色关系强度图生成失败: {e}")
            plt.close()

    def save_network_data(self, G, results):
        """保存网络数据"""
        try:
            # 保存节点数据
            nodes_data = []
            for node in G.nodes():
                node_data = {
                    'character': node,
                    'type': G.nodes[node].get('type', 'unknown'),
                    'role': G.nodes[node].get('role', 'unknown'),
                    'degree': G.degree(node),
                }

                # 添加中心性指标
                centrality_data = results['centrality_metrics']['all_nodes']
                for metric_name, metric_dict in centrality_data.items():
                    node_data[f'{metric_name}_centrality'] = metric_dict.get(node, 0)

                nodes_data.append(node_data)

            nodes_df = pd.DataFrame(nodes_data)
            nodes_df.to_csv('results/metrics/nodes_metrics.csv', index=False, encoding='utf-8-sig')

            # 保存边数据
            edges_data = []
            for u, v, data in G.edges(data=True):
                edges_data.append({
                    'source': u,
                    'target': v,
                    'weight': data.get('weight', 1),
                    'type': data.get('type', 'interaction')
                })

            edges_df = pd.DataFrame(edges_data)
            edges_df.to_csv('results/metrics/edges_data.csv', index=False, encoding='utf-8-sig')

            # 保存基础指标
            basic_metrics = results['basic_metrics']
            metrics_df = pd.DataFrame([basic_metrics])
            metrics_df.to_csv('results/metrics/basic_metrics.csv', index=False, encoding='utf-8-sig')

            print("✅ 网络数据已保存")

        except Exception as e:
            print(f"❌ 网络数据保存失败: {e}")