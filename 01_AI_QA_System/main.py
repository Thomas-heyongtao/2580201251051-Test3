"""
TEST3 内容 1：小型人工智能基础问答系统
GUI 模式入口
"""

import os
import sys

# 添加当前目录到系统路径
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from ui.gui import main


if __name__ == "__main__":
    main()
