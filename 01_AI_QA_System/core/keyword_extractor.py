"""
关键词提取器
从文本中提取核心关键词，用于匹配逻辑
"""

import re
from typing import Set, List


class KeywordExtractor:
    """
    关键词提取器
    
    功能：
    - 从文本中提取关键词（去停用词）
    - 将关键词存储为集合（去重）
    - 支持中文和英文关键词提取
    """
    
    # 停用词（常见无意义词汇）
    STOP_WORDS = {
        '的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这',
        'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
        'of', 'to', 'in', 'for', 'on', 'with', 'at', 'by', 'from', 'as', 'into',
        'through', 'during', 'between', 'among', 'about', 'against', 'without',
        'what', 'which', 'who', 'whom', 'whose', 'where', 'when', 'why', 'how'
    }
    
    # 中文停用词（扩展）
    CHINESE_STOP_WORDS = {
        '什么', '怎么', '如何', '为什么', '哪个', '哪些', '何时', '何地',
        '请问', '帮忙', '告诉', '知道', '了解', '解释', '说明', '介绍',
        '能够', '是否', '可以', '需要', '想要', '应该', '可能'
    }
    
    def __init__(self, custom_stop_words: Set[str] = None):
        """
        初始化关键词提取器
        
        参数:
            custom_stop_words: 自定义停用词集合
        """
        self.stop_words = self.STOP_WORDS.copy()
        self.stop_words.update(self.CHINESE_STOP_WORDS)
        
        if custom_stop_words:
            self.stop_words.update(custom_stop_words)
    
    def extract(self, text: str) -> Set[str]:
        """
        提取文本中的关键词
        
        参数:
            text: 输入文本
        
        返回:
            Set[str]: 关键词集合（去重）
        """
        if not text or not text.strip():
            return set()
        
        # 清理文本：去除标点符号，转小写
        cleaned = self._clean_text(text)
        
        # 分词（支持中英文混合）
        words = self._tokenize(cleaned)
        
        # 过滤停用词，保留有效关键词
        keywords = set()
        for word in words:
            word = word.strip().lower()
            if word and len(word) > 0 and word not in self.stop_words:
                keywords.add(word)
        
        return keywords
    
    def _clean_text(self, text: str) -> str:
        """
        清理文本：去除标点符号
        """
        # 保留中文字符、英文字母、数字
        # 移除标点符号
        text = re.sub(r'[，。！？、；：（）\'\",.!?;:()]', ' ', text)
        return text
    
    def _tokenize(self, text: str) -> List[str]:
        """
        分词（简单实现）
        按空格分割，同时保留中文字符
        """
        # 按空格分割
        parts = text.split()
        
        # 进一步处理中文：将连续的中文字符分开
        tokens = []
        for part in parts:
            # 如果包含中文，按字符拆分
            if re.search(r'[\u4e00-\u9fff]', part):
                # 将中文字符逐个拆分
                current_token = ''
                for char in part:
                    if '\u4e00' <= char <= '\u9fff':
                        if current_token:
                            tokens.append(current_token)
                            current_token = ''
                        tokens.append(char)
                    else:
                        current_token += char
                if current_token:
                    tokens.append(current_token)
            else:
                tokens.append(part)
        
        return tokens
    
    def extract_keywords_from_kb(self, questions: List[str]) -> dict:
        """
        从知识库问题列表中提取关键词
        
        参数:
            questions: 问题列表
        
        返回:
            dict: {问题原文: 关键词集合}
        """
        result = {}
        for question in questions:
            result[question] = self.extract(question)
        return result
    
    def similarity_score(self, keywords1: Set[str], keywords2: Set[str]) -> int:
        """
        计算两个关键词集合的相似度（交集大小）
        
        参数:
            keywords1: 关键词集合1
            keywords2: 关键词集合2
        
        返回:
            int: 交集大小
        """
        return len(keywords1.intersection(keywords2))


# 使用示例
if __name__ == "__main__":
    extractor = KeywordExtractor()
    
    # 测试关键词提取
    test_text = "什么是人工智能和机器学习？"
    keywords = extractor.extract(test_text)
    print(f"原文: {test_text}")
    print(f"关键词: {keywords}")
