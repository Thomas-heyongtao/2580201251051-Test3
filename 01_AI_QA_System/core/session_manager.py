"""
会话管理器
管理用户提问记录、会话状态
"""

from typing import List, Dict, Optional
import time
from datetime import datetime


class SessionManager:
    """
    会话管理器
    
    功能：
    - 记录用户提问历史
    - 统计会话信息
    - 支持导出历史记录
    """
    
    def __init__(self, max_history: int = 100):
        """
        初始化会话管理器
        
        参数:
            max_history: 最大历史记录数
        """
        self.max_history = max_history
        self.history: List[Dict] = []
        self.session_start = datetime.now()
        self.total_queries = 0
        self.matched_queries = 0
    
    def add_query(self, question: str, matched: bool, matched_question: Optional[str] = None):
        """
        添加提问记录
        
        参数:
            question: 用户问题
            matched: 是否匹配成功
            matched_question: 匹配到的知识库问题
        """
        record = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'question': question,
            'matched': matched,
            'matched_question': matched_question
        }
        
        self.history.append(record)
        self.total_queries += 1
        if matched:
            self.matched_queries += 1
        
        # 限制历史记录数量
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
    
    def get_history(self) -> List[Dict]:
        """
        获取完整历史记录
        
        返回:
            List[Dict]: 历史记录列表
        """
        return self.history.copy()
    
    def get_statistics(self) -> Dict:
        """
        获取会话统计信息
        
        返回:
            Dict: 统计信息
        """
        total = self.total_queries
        matched = self.matched_queries
        unmatched = total - matched
        
        return {
            'session_start': self.session_start.strftime('%Y-%m-%d %H:%M:%S'),
            'total_queries': total,
            'matched_queries': matched,
            'unmatched_queries': unmatched,
            'match_rate': matched / total if total > 0 else 0,
            'history_count': len(self.history)
        }
    
    def export_history(self) -> str:
        """
        导出历史记录为文本格式
        
        返回:
            str: 格式化的历史记录
        """
        if not self.history:
            return "暂无提问记录"
        
        lines = []
        lines.append("=" * 60)
        lines.append("                    提问历史记录")
        lines.append("=" * 60)
        lines.append(f"会话开始: {self.session_start.strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"总提问数: {self.total_queries}")
        lines.append(f"匹配数: {self.matched_queries}")
        lines.append("=" * 60)
        lines.append("")
        
        for i, record in enumerate(self.history, 1):
            status = "✅" if record['matched'] else "❌"
            lines.append(f"[{i}] {record['timestamp']}")
            lines.append(f"    提问: {record['question']}")
            lines.append(f"    状态: {status} {'匹配: ' + record['matched_question'] if record['matched'] else '未匹配'}")
            lines.append("")
        
        lines.append("=" * 60)
        
        return "\n".join(lines)
    
    def clear_history(self) -> None:
        """清空历史记录"""
        self.history = []
        self.total_queries = 0
        self.matched_queries = 0
        self.session_start = datetime.now()


# 使用示例
if __name__ == "__main__":
    session = SessionManager()
    
    session.add_query("什么是人工智能", True, "什么是人工智能")
    session.add_query("今天天气", False)
    session.add_query("Python在AI中的作用", True, "Python在人工智能中的作用")
    
    print(session.export_history())
    print("\n统计:", session.get_statistics())
