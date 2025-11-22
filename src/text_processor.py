# text_processor.py 的增强版本
import jieba
import re
from collections import defaultdict


class TextProcessor:
    def __init__(self):
        self.setup_jieba()
        self.dialogue_verbs = ['道', '说', '问', '回', '答', '笑', '喊', '叫', '骂', '劝', '嘱咐', '吩咐']

    def setup_jieba(self):
        """设置分词词典"""
        characters = ['贾宝玉', '林黛玉', '薛宝钗', '王熙凤', '贾母', '王夫人', '贾政',
                      '袭人', '晴雯', '麝月', '秋纹', '碧痕', '紫鹃', '雪雁',
                      '莺儿', '平儿', '鸳鸯', '金钏', '玉钏', '探春', '惜春', '贾琏',
                      '宝玉', '黛玉', '宝钗', '熙凤']  # 添加简称
        for char in characters:
            jieba.add_word(char)

    def extract_interactions(self, text, chapter, characters):
        """从文本中提取互动关系"""
        interactions = []

        if not text or len(text.strip()) < 100:
            return interactions

        # 清理文本
        text = re.sub(r'\s+', ' ', text)

        print(f"  第{chapter}章文本长度: {len(text)} 字符")

        # 1. 角色共现分析（主要方法）
        cooccurrences = self.analyze_cooccurrence(text, characters)
        print(f"    共现关系: {len(cooccurrences)} 个")

        # 2. 对话关系提取
        dialogues = self.extract_dialogues(text, characters)
        print(f"    对话关系: {len(dialogues)} 个")

        # 3. 简单提及关系
        mentions = self.detect_simple_mentions(text, characters)
        print(f"    提及关系: {len(mentions)} 个")

        # 合并所有互动关系
        all_interactions = cooccurrences + dialogues + mentions

        # 添加章节信息
        for interaction in all_interactions:
            interaction['chapter'] = chapter

        return all_interactions

    def analyze_cooccurrence(self, text, characters, window_size=200):
        """分析角色共现关系"""
        cooccurrences = []
        all_chars = characters['main'] + characters['secondary']

        # 按句子分割
        sentences = re.split(r'[。！？]', text)

        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 5:  # 跳过过短句子
                continue

            chars_in_sentence = []
            for char in all_chars:
                count = sentence.count(char)
                if count > 0:
                    # 记录角色出现
                    chars_in_sentence.extend([char] * min(count, 2))

            # 为句子内的所有角色对添加共现关系
            unique_chars = list(set(chars_in_sentence))
            for i, char1 in enumerate(unique_chars):
                for char2 in unique_chars[i + 1:]:
                    weight = min(chars_in_sentence.count(char1) + chars_in_sentence.count(char2), 3)
                    cooccurrences.append({
                        'type': 'cooccurrence',
                        'source': char1,
                        'target': char2,
                        'weight': weight,
                        'context': 'sentence_cooccurrence'
                    })

        return cooccurrences

    def extract_dialogues(self, text, characters):
        """提取对话关系"""
        dialogues = []
        all_chars = characters['main'] + characters['secondary']

        # 简化的对话提取
        lines = text.split('。')
        for line in lines:
            line = line.strip()
            if any(verb in line for verb in self.dialogue_verbs):
                # 查找说话者
                for char in all_chars:
                    if char in line:
                        # 在对话内容中查找提到的其他角色
                        dialogue_content = line.split('：')[-1] if '：' in line else line
                        for mentioned_char in all_chars:
                            if mentioned_char != char and mentioned_char in dialogue_content:
                                dialogues.append({
                                    'type': 'dialogue',
                                    'source': char,
                                    'target': mentioned_char,
                                    'weight': 2,
                                    'context': 'dialogue'
                                })
                        break

        return dialogues

    def detect_simple_mentions(self, text, characters):
        """检测简单提及关系"""
        mentions = []
        all_chars = characters['main'] + characters['secondary']

        # 统计每个角色的提及次数
        char_mentions = {}
        for char in all_chars:
            count = text.count(char)
            if count > 0:
                char_mentions[char] = count

        # 为提及次数较多的角色创建与宝玉的关系
        if '宝玉' in char_mentions:
            for char, count in char_mentions.items():
                if char != '宝玉' and count > 0:
                    weight = min(count // 3 + 1, 3)
                    mentions.append({
                        'type': 'mention',
                        'source': '宝玉',
                        'target': char,
                        'weight': weight,
                        'context': 'narrative'
                    })

        return mentions