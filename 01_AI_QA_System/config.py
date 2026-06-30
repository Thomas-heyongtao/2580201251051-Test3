"""
配置文件
包含系统常量、路径配置等
"""

import os

# 项目根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 数据目录
DATA_DIR = os.path.join(BASE_DIR, 'data')

# 知识库文件路径
KNOWLEDGE_BASE_FILE = os.path.join(DATA_DIR, 'knowledge_base.json')

# 系统名称
SYSTEM_NAME = "人工智能基础问答系统"
SYSTEM_VERSION = "1.0.0"

# 退出命令
EXIT_COMMANDS = ['退出', 'exit', 'quit', 'q']

# 关键词匹配阈值（交集大小至少为1）
MATCH_THRESHOLD = 1

# 最大提问记录数
MAX_HISTORY = 100
