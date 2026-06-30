"""
问答引擎
实现关键词匹配逻辑，返回最匹配的答案
"""

from typing import Dict, Set, Tuple, Optional, List
from core.keyword_extractor import KeywordExtractor


class QAEngine:
    """
    问答引擎
    
    功能：
    - 加载知识库
    - 提取知识库问题的关键词
    - 匹配用户问题，返回最佳答案
    - 支持多轮问答匹配
    """
    
    def __init__(self, knowledge_base: Dict[str, str]):
        """
        初始化问答引擎
        
        参数:
            knowledge_base: 知识库 {问题: 答案}
        """
        self.knowledge_base = knowledge_base
        self.keyword_extractor = KeywordExtractor()
        
        # 预计算知识库中所有问题的关键词
        self.kb_keywords: Dict[str, Set[str]] = {}
        self._build_keyword_index()
    
    def _build_keyword_index(self):
        """
        构建关键词索引
        将知识库中的每个问题提取关键词并存储
        """
        for question in self.knowledge_base.keys():
            keywords = self.keyword_extractor.extract(question)
            self.kb_keywords[question] = keywords
    
    def match(self, user_question: str) -> Tuple[Optional[str], Optional[str], int]:
        """
        匹配用户问题，返回最匹配的答案
        
        匹配策略：
        1. 提取用户问题的关键词
        2. 与知识库中每个问题的关键词集合求交集
        3. 交集元素最多的问题即为匹配度最高的问题
        4. 如果交集大小为0，返回未匹配
        
        参数:
            user_question: 用户输入的问题
        
        返回:
            Tuple[Optional[str], Optional[str], int]: (匹配的问题, 答案, 匹配得分)
        """
        # 提取用户问题的关键词
        user_keywords = self.keyword_extractor.extract(user_question)
        
        # 如果没有关键词，无法匹配
        if not user_keywords:
            return None, None, 0
        
        # 遍历知识库，计算匹配得分
        best_match = None
        best_score = 0
        best_question = None
        
        for question, kb_keywords in self.kb_keywords.items():
            # 计算交集大小
            intersection = user_keywords.intersection(kb_keywords)
            score = len(intersection)
            
            # 更新最佳匹配
            if score > best_score:
                best_score = score
                best_question = question
                best_match = self.knowledge_base[question]
        
        # 如果最佳匹配得分为0，表示未匹配
        if best_score == 0:
            return None, None, 0
        
        return best_question, best_match, best_score
    
    def get_kb_keywords(self) -> Dict[str, Set[str]]:
        """
        获取知识库关键词索引
        
        返回:
            Dict[str, Set[str]]: {问题: 关键词集合}
        """
        return self.kb_keywords
    
    def get_question_keywords(self, question: str) -> Set[str]:
        """
        获取某个问题的关键词
        
        参数:
            question: 问题
        
        返回:
            Set[str]: 关键词集合
        """
        return self.kb_keywords.get(question, set())
    
    def add_question(self, question: str, answer: str) -> None:
        """
        动态添加新问题到知识库（扩展功能）
        
        参数:
            question: 新问题
            answer: 对应答案
        """
        if question not in self.knowledge_base:
            self.knowledge_base[question] = answer
            self.kb_keywords[question] = self.keyword_extractor.extract(question)


# 使用示例
if __name__ == "__main__":
    from data.knowledge_base import KNOWLEDGE_BASE
    
    engine = QAEngine(KNOWLEDGE_BASE)
    
    # 测试匹配
    test_questions = [
        "人工智能是什么",
        "Python在AI中的作用",
        "深度学习和机器学习有什么区别",
        "什么是神经网络",
        "今天天气怎么样"
    ]
    
    for q in test_questions:
        matched_q, answer, score = engine.match(q)
        print(f"问题: {q}")
        if matched_q:
            print(f"  匹配: {matched_q} (得分: {score})")
            print(f"  答案: {answer[:50]}...")
        else:
            print(f"  未匹配")
        print()
