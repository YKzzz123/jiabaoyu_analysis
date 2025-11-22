import networkx as nx
import pandas as pd
from collections import defaultdict


class NetworkBuilder:
    def __init__(self):
        self.interaction_weights = {
            'dialogue': 3,
            'cooccurrence': 2,
            'mention': 1
        }

    def build_network(self, interactions, characters):
        """构建完整的社交网络"""
        G = nx.Graph()

        # 添加节点
        self.add_nodes(G, characters)

        # 添加边
        self.add_edges(G, interactions)

        return G

    def add_nodes(self, G, characters):
        """添加节点"""
        # 主要角色
        for char in characters['main']:
            G.add_node(char, type='main', role=self.get_role(char))

        # 次要角色
        for char in characters['secondary']:
            G.add_node(char, type='secondary', role=self.get_role(char))

    def add_edges(self, G, interactions):
        """添加边"""
        edge_weights = defaultdict(int)

        # 聚合所有互动关系的权重
        for interaction in interactions:
            source = interaction['source']
            target = interaction['target']

            if source != target:  # 避免自环
                key = (min(source, target), max(source, target))
                weight = interaction['weight'] * self.interaction_weights.get(interaction['type'], 1)
                edge_weights[key] += weight

        # 添加边到网络
        for (source, target), weight in edge_weights.items():
            if G.has_node(source) and G.has_node(target):
                if G.has_edge(source, target):
                    G[source][target]['weight'] += weight
                else:
                    G.add_edge(source, target, weight=weight, type='interaction')

    def get_role(self, character):
        """获取角色身份"""
        role_mapping = {
            '宝玉': '公子', '黛玉': '小姐', '宝钗': '小姐',
            '王熙凤': '管家', '贾母': '长辈', '王夫人': '长辈', '贾政': '长辈',
            '袭人': '丫鬟', '晴雯': '丫鬟', '麝月': '丫鬟', '秋纹': '丫鬟',
            '碧痕': '丫鬟', '紫鹃': '丫鬟', '雪雁': '丫鬟', '莺儿': '丫鬟',
            '平儿': '丫鬟', '鸳鸯': '丫鬟', '金钏': '丫鬟', '玉钏': '丫鬟',
            '探春': '小姐', '惜春': '小姐'
        }
        return role_mapping.get(character, 'unknown')

    def build_temporal_networks(self, interactions):
        """构建时间序列网络"""
        temporal_networks = {}

        for chapter in range(10, 21):
            chapter_interactions = [i for i in interactions if i['chapter'] == chapter]
            if chapter_interactions:
                chapter_network = self.build_network(chapter_interactions, {
                    'main': ['宝玉', '黛玉', '宝钗', '王熙凤', '贾母', '王夫人', '贾政'],
                    'secondary': ['袭人', '晴雯', '麝月', '秋纹', '碧痕', '紫鹃', '雪雁']
                })
                temporal_networks[chapter] = chapter_network

        return temporal_networks