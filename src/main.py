from src.text_processor import TextProcessor
from src.network_builder import NetworkBuilder
from src.analyzer import NetworkAnalyzer
from src.visualizer import Visualizer
from src.gephi_exporter import GephiExporter  # 新增导入
import os

class HongLouDreamAnalysis:
    def __init__(self, data_path="datasets"):
        self.data_path = data_path
        self.processor = TextProcessor()
        self.builder = NetworkBuilder()
        self.analyzer = NetworkAnalyzer()
        self.visualizer = Visualizer()
        self.gephi_exporter = GephiExporter()  # 新增 Gephi 导出器

        # 角色定义
        self.main_character = '宝玉'
        self.characters = {
            'main': ['宝玉', '黛玉', '宝钗', '王熙凤', '贾母', '王夫人', '贾政'],
            'secondary': ['袭人', '晴雯', '麝月', '秋纹', '碧痕', '紫鹃', '雪雁',
                          '莺儿', '平儿', '鸳鸯', '金钏', '玉钏', '探春', '惜春']
        }

        # 创建结果目录
        self.create_results_dirs()

    def create_results_dirs(self):
        """创建结果目录"""
        os.makedirs('results/networks', exist_ok=True)
        os.makedirs('results/metrics', exist_ok=True)
        os.makedirs('results/reports', exist_ok=True)
        os.makedirs('results/gephi', exist_ok=True)  # 新增 Gephi 目录

    def run_analysis(self):
        """运行完整分析流程"""
        print("开始《红楼梦》贾宝玉社交网络分析...")

        # 1. 数据预处理
        print("步骤1: 数据预处理...")
        interactions = self.process_text_data()

        if not interactions:
            print("错误：未找到数据文件或未提取到互动关系")
            return None

        # 2. 构建网络
        print("步骤2: 构建社交网络...")
        G = self.build_network(interactions)

        # 3. 网络分析
        print("步骤3: 网络分析...")
        analysis_results = self.analyze_network(G)

        # 4. 可视化
        print("步骤4: 生成可视化结果...")
        self.create_visualizations(G, analysis_results)

        # 5. Gephi 数据导出
        print("步骤5: 生成 Gephi 分析数据...")
        self.export_gephi_data(G, analysis_results)

        # 6. 回答问题
        print("步骤6: 回答研究问题...")
        self.answer_research_questions(G, analysis_results)

        # 7. 保存详细报告
        self.save_detailed_report(G, analysis_results)

        print("分析完成！结果保存在 results/ 目录")
        return analysis_results

    def export_gephi_data(self, G, analysis_results):
        """导出 Gephi 分析数据"""
        self.gephi_exporter.export_for_gephi(G, analysis_results, self.main_character)
        self.gephi_exporter.create_gephi_guide()

    # ... 其他方法保持不变 ...

    def process_text_data(self):
        """处理文本数据，提取互动关系"""
        interactions = []

        # 获取1-20章的文件
        for chapter in range(1, 21):  # 修改为1-20章
            file_path = f"{self.data_path}/ch{chapter}.txt"
            if os.path.exists(file_path):
                print(f"处理第{chapter}章: {file_path}")
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()

                # 提取本章互动关系
                chapter_interactions = self.processor.extract_interactions(
                    text, chapter, self.characters
                )
                interactions.extend(chapter_interactions)
                print(f"  第{chapter}章提取到 {len(chapter_interactions)} 个互动关系")
            else:
                print(f"警告：未找到文件 {file_path}")

        print(f"总共提取到 {len(interactions)} 个互动关系")
        return interactions

    def build_network(self, interactions):
        """构建社交网络"""
        return self.builder.build_network(interactions, self.characters)

    def analyze_network(self, G):
        """分析网络特征"""
        return self.analyzer.comprehensive_analysis(G, self.main_character)

    def create_visualizations(self, G, results):
        """创建可视化结果"""
        self.visualizer.create_all_visualizations(G, results, self.main_character)

    def answer_research_questions(self, G, results):
        """回答研究问题"""
        print("\n" + "=" * 60)
        print("《红楼梦》贾宝玉社交网络分析 - 研究问题回答")
        print("=" * 60)

        # 问题一：双层结构分析
        self.answer_question1(G, results)

        # 问题二：网络重心转移分析
        self.answer_question2(results)

        # 额外分析：宝玉的核心圈子
        self.analyze_inner_circle(G)

    def answer_question1(self, G, results):
        """回答问题一：双层结构分析"""
        print("\n🔍 问题一：贾宝玉的社交网络是否呈现'内外分明'的双层结构？")
        print("   他在家族正式网络与私人情感网络中的位置是否存在显著矛盾？")

        # 构建正式网络和私人网络
        formal_edges = self.define_formal_network()
        private_edges = self.define_private_network()

        print(f"  正式网络边数: {len(formal_edges)}")
        print(f"  私人网络边数: {len(private_edges)}")

        formal_analysis = self.analyzer.analyze_subnetwork(G, formal_edges, self.main_character)
        private_analysis = self.analyzer.analyze_subnetwork(G, private_edges, self.main_character)

        print(f"  正式网络有效边: {formal_analysis['edge_count']}")
        print(f"  私人网络有效边: {private_analysis['edge_count']}")

        # 计算矛盾指数
        contradiction = self.analyzer.calculate_contradiction_index(formal_analysis, private_analysis)

        print(f"\n📊 网络结构分析结果:")
        print(f"   正式网络密度: {formal_analysis['density']:.3f}")
        print(f"   私人网络密度: {private_analysis['density']:.3f}")
        print(f"   正式网络中心性: {formal_analysis['centrality']:.3f}")
        print(f"   私人网络中心性: {private_analysis['centrality']:.3f}")
        print(f"   结构矛盾指数: {contradiction:.3f}")

        # 结论判断
        if contradiction > 0.3:
            print("\n✅ 结论：贾宝玉的社交网络存在显著的双层结构和位置矛盾")
            print("   - 他在正式家族网络中相对疏离")
            print("   - 在私人情感网络中更为活跃和中心")
            print("   - 这种结构矛盾反映了他的叛逆性格和情感取向")
        elif contradiction > 0.1:
            print("\n⚠️  结论：存在一定程度的双层结构")
        else:
            print("\n❌ 结论：未发现明显的双层结构")

    def answer_question2(self, results):
        """回答问题二：网络重心转移分析"""
        print("\n🔍 问题二：在1-20章中，贾宝玉的社交网络重心是否从家族责任向个人情感转移？")  # 修改章节范围
        print("   这种转移如何通过网络结构变化体现？")

        # 构建时间序列网络
        temporal_analysis = self.analyzer.analyze_temporal_changes_detailed()
        shift_magnitude = self.analyzer.calculate_network_shift(temporal_analysis)

        print(f"\n📈 时间序列分析结果:")
        print(f"   网络重心转移指数: {shift_magnitude:.3f}")

        if shift_magnitude > 0.2:
            print("\n✅ 结论：发现明显的网络重心从正式向私人关系转移")
            print("   - 随着章节推进，宝玉与丫鬟、姐妹的互动增加")
            print("   - 对家族正式活动的参与相对减少")
            print("   - 反映了他个性发展和情感世界的成熟")
        elif shift_magnitude > 0:
            print("\n⚠️  结论：发现轻微的网络重心转移趋势")
        else:
            print("\n❌ 结论：未发现明显的网络重心转移")

    def analyze_inner_circle(self, G):
        """分析宝玉的核心圈子"""
        print("\n👥 贾宝玉核心社交圈分析:")

        if self.main_character not in G:
            return

        # 获取宝玉的直接连接
        neighbors = list(G.neighbors(self.main_character))

        # 按连接强度排序
        edge_weights = []
        for neighbor in neighbors:
            weight = G[self.main_character][neighbor].get('weight', 1)
            edge_weights.append((neighbor, weight))

        edge_weights.sort(key=lambda x: x[1], reverse=True)

        print("   最强连接的前10个角色:")
        for i, (neighbor, weight) in enumerate(edge_weights[:10]):
            role_type = "主要角色" if neighbor in self.characters['main'] else "次要角色"
            print(f"   {i + 1:2d}. {neighbor:<4} (权重: {weight:2d}, {role_type})")

    def define_formal_network(self):
        """定义正式网络边"""
        return [
            ('宝玉', '贾母'), ('宝玉', '贾政'), ('宝玉', '王夫人'),
            ('宝玉', '宝钗'), ('宝玉', '王熙凤'), ('宝玉', '探春'),
            ('宝玉', '惜春'), ('宝玉', '贾琏')
        ]

    def define_private_network(self):
        """定义私人网络边"""
        return [
            ('宝玉', '黛玉'), ('宝玉', '袭人'), ('宝玉', '晴雯'),
            ('宝玉', '麝月'), ('宝玉', '紫鹃'), ('宝玉', '碧痕'),
            ('宝玉', '秋纹'), ('宝玉', '芳官')
        ]

    def save_detailed_report(self, G, results):
        """保存详细分析报告"""
        report_path = "results/reports/analysis_report.txt"

        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("《红楼梦》1-20章贾宝玉社交网络分析报告\n")  # 修改章节范围
            f.write("=" * 50 + "\n\n")

            # 基础网络信息
            f.write("1. 网络基础信息:\n")
            basic_metrics = results['basic_metrics']
            f.write(f"   节点数量: {basic_metrics['number_of_nodes']}\n")
            f.write(f"   边数量: {basic_metrics['number_of_edges']}\n")
            f.write(f"   网络密度: {basic_metrics['density']:.3f}\n")
            f.write(f"   平均度: {basic_metrics['average_degree']:.2f}\n\n")

            # 宝玉的中心性指标
            f.write("2. 贾宝玉中心性分析:\n")
            centrality = results['centrality_metrics']['target_node']
            for metric, value in centrality.items():
                f.write(f"   {metric}: {value:.3f}\n")

            f.write("\n3. 核心社交圈:\n")
            if self.main_character in G:
                neighbors = list(G.neighbors(self.main_character))
                for i, neighbor in enumerate(neighbors[:15]):
                    weight = G[self.main_character][neighbor].get('weight', 1)
                    f.write(f"   {i + 1:2d}. {neighbor} (互动强度: {weight})\n")


if __name__ == "__main__":
    # 运行分析
    analysis = HongLouDreamAnalysis("../datasets")
    results = analysis.run_analysis()

    if results:
        print("\n🎉 分析成功完成！")
        print("📁 结果文件保存在以下位置:")
        print("   - 网络图: results/networks/")
        print("   - 指标数据: results/metrics/")
        print("   - 分析报告: results/reports/analysis_report.txt")
    else:
        print("\n❌ 分析过程中出现错误，请检查数据文件")