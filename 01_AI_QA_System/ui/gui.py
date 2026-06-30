"""
Tkinter GUI 用户界面
提供图形化交互界面
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import sys
import os

# 添加父目录到路径
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from core.qa_engine import QAEngine
from core.session_manager import SessionManager
from data.knowledge_base import KNOWLEDGE_BASE, KB_SIZE
from config import EXIT_COMMANDS, SYSTEM_NAME, SYSTEM_VERSION


class GUI:
    """
    问答系统 GUI 界面
    
    功能：
    - 图形化交互界面
    - 显示问答历史
    - 实时匹配反馈
    - 会话统计
    - 导出历史记录
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title(f"{SYSTEM_NAME} v{SYSTEM_VERSION}")
        self.root.geometry("800x650")
        self.root.minsize(700, 500)
        self.root.resizable(True, True)
        
        # 设置图标（如果有）
        try:
            self.root.iconbitmap(default='')
        except:
            pass
        
        # 初始化引擎和会话
        self.engine = QAEngine(KNOWLEDGE_BASE)
        self.session = SessionManager()
        
        # 设置UI
        self._setup_ui()
        
        # 显示欢迎信息
        self._add_message("system", f"🤖 欢迎使用 {SYSTEM_NAME}！")
        self._add_message("system", f"📚 知识库包含 {KB_SIZE} 个问题")
        self._add_message("system", "💡 输入您的问题开始对话，输入 '退出' 结束")
        self._add_message("system", "-" * 50)
    
    def _setup_ui(self):
        """设置用户界面"""
        # 主框架
        main_frame = tk.Frame(self.root, padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # ========== 顶部：标题和状态 ==========
        header_frame = tk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(header_frame, text=SYSTEM_NAME, 
                font=("Arial", 16, "bold")).pack(side=tk.LEFT)
        
        tk.Label(header_frame, text=f"v{SYSTEM_VERSION}", 
                font=("Arial", 10), fg="#888").pack(side=tk.LEFT, padx=10)
        
        # 状态标签
        self.status_label = tk.Label(header_frame, text="就绪", 
                                     font=("Arial", 9), fg="#4CAF50")
        self.status_label.pack(side=tk.RIGHT)
        
        # ========== 中间：消息显示区域 ==========
        msg_frame = tk.LabelFrame(main_frame, text="对话记录", padx=10, pady=5)
        msg_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.message_area = scrolledtext.ScrolledText(
            msg_frame, 
            height=15,
            font=("微软雅黑", 10),
            wrap=tk.WORD,
            state='disabled',
            bg="#f8f9fa",
            relief=tk.FLAT
        )
        self.message_area.pack(fill=tk.BOTH, expand=True)
        
        # 配置消息区域颜色标签
        self.message_area.tag_config("user", foreground="#2196F3", font=("微软雅黑", 10, "bold"))
        self.message_area.tag_config("assistant", foreground="#4CAF50", font=("微软雅黑", 10))
        self.message_area.tag_config("system", foreground="#888", font=("微软雅黑", 9, "italic"))
        self.message_area.tag_config("error", foreground="#f44336", font=("微软雅黑", 10))
        self.message_area.tag_config("highlight", foreground="#FF5722", font=("微软雅黑", 10))
        
        # ========== 底部：输入区域 ==========
        input_frame = tk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(0, 5))
        
        # 输入框
        self.input_entry = tk.Entry(
            input_frame,
            font=("微软雅黑", 11),
            relief=tk.SOLID,
            bd=1
        )
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.input_entry.bind('<Return>', lambda e: self._send_question())
        self.input_entry.focus()
        
        # 发送按钮
        self.send_btn = tk.Button(
            input_frame,
            text="发送",
            command=self._send_question,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.send_btn.pack(side=tk.RIGHT)
        
        # 按钮悬停效果
        self.send_btn.bind('<Enter>', lambda e: self.send_btn.config(bg="#45a049"))
        self.send_btn.bind('<Leave>', lambda e: self.send_btn.config(bg="#4CAF50"))
        
        # ========== 底部：操作按钮 ==========
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(5, 0))
        
        # 统计按钮
        tk.Button(
            btn_frame,
            text="📊 会话统计",
            command=self._show_statistics,
            bg="#2196F3",
            fg="white",
            font=("Arial", 9),
            relief=tk.FLAT,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        # 导出历史按钮
        tk.Button(
            btn_frame,
            text="📋 导出历史",
            command=self._export_history,
            bg="#FF9800",
            fg="white",
            font=("Arial", 9),
            relief=tk.FLAT,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        # 清空对话按钮
        tk.Button(
            btn_frame,
            text="🗑️ 清空对话",
            command=self._clear_chat,
            bg="#9E9E9E",
            fg="white",
            font=("Arial", 9),
            relief=tk.FLAT,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        # 退出按钮
        tk.Button(
            btn_frame,
            text="🚪 退出",
            command=self._exit_app,
            bg="#f44336",
            fg="white",
            font=("Arial", 9),
            relief=tk.FLAT,
            cursor="hand2"
        ).pack(side=tk.RIGHT)
        
        # 知识库规模提示
        tk.Label(
            btn_frame,
            text=f"知识库: {KB_SIZE} 个问题",
            font=("Arial", 8),
            fg="#aaa"
        ).pack(side=tk.RIGHT, padx=(0, 15))
    
    def _send_question(self):
        """发送用户问题"""
        question = self.input_entry.get().strip()
        
        if not question:
            return
        
        # 清空输入框
        self.input_entry.delete(0, tk.END)
        
        # 检查是否退出
        if question.lower() in [cmd.lower() for cmd in EXIT_COMMANDS]:
            self._exit_app()
            return
        
        # 显示用户问题
        self._add_message("user", f"🧑 {question}")
        
        # 更新状态
        self.status_label.config(text="处理中...", fg="#FF9800")
        self.send_btn.config(state=tk.DISABLED)
        self.root.update()
        
        # 处理问题
        matched_question, answer, score = self.engine.match(question)
        
        if matched_question and answer:
            # 匹配成功
            self.session.add_query(question, True, matched_question)
            self._add_message("assistant", f"🤖 {answer}")
            self._add_message("system", f"  匹配: 「{matched_question}」 (匹配度: {score})")
            self.status_label.config(text="匹配成功 ✅", fg="#4CAF50")
        else:
            # 匹配失败
            self.session.add_query(question, False)
            self._add_message("error", "❌ 抱歉，未找到相关答案，请尝试其他问题")
            self._add_message("system", "  💡 提示: 尝试使用更简洁的关键词")
            self.status_label.config(text="未匹配 ❌", fg="#f44336")
        
        # 恢复输入
        self.send_btn.config(state=tk.NORMAL)
        self.input_entry.focus()
        
        # 自动滚动到底部
        self.message_area.see(tk.END)
    
    def _add_message(self, msg_type: str, text: str):
        """
        添加消息到对话区域
        
        参数:
            msg_type: 消息类型 (user, assistant, system, error)
            text: 消息内容
        """
        self.message_area.config(state='normal')
        
        # 根据类型添加不同样式
        tag = msg_type
        self.message_area.insert(tk.END, text + "\n", tag)
        
        self.message_area.config(state='disabled')
        self.message_area.see(tk.END)
    
    def _show_statistics(self):
        """显示会话统计"""
        stats = self.session.get_statistics()
        
        if stats['total_queries'] == 0:
            messagebox.showinfo("会话统计", "暂无提问记录")
            return
        
        info = f"""
📊 会话统计
{'='*40}
会话开始: {stats['session_start']}
总提问数: {stats['total_queries']}
匹配数: {stats['matched_queries']}
未匹配数: {stats['unmatched_queries']}
匹配率: {stats['match_rate']:.1%}
历史记录: {stats['history_count']} 条
{'='*40}
        """
        
        messagebox.showinfo("会话统计", info)
    
    def _export_history(self):
        """导出历史记录"""
        history = self.session.export_history()
        
        if "暂无提问记录" in history:
            messagebox.showinfo("导出历史", "暂无提问记录")
            return
        
        # 显示在消息区域
        self._add_message("system", "-" * 50)
        self._add_message("system", "📋 历史记录:")
        for line in history.split('\n'):
            if line.strip():
                self._add_message("system", f"  {line}")
        self._add_message("system", "-" * 50)
        
        # 同时保存到文件
        try:
            import time
            filename = f"history_{time.strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(history)
            self._add_message("system", f"  💾 历史已保存到: {filename}")
        except Exception as e:
            self._add_message("error", f"  ❌ 保存失败: {str(e)}")
    
    def _clear_chat(self):
        """清空对话区域"""
        if messagebox.askyesno("清空对话", "确定要清空所有对话记录吗？"):
            self.message_area.config(state='normal')
            self.message_area.delete(1.0, tk.END)
            self.message_area.config(state='disabled')
            
            # 重新显示欢迎信息
            self._add_message("system", f"🤖 欢迎使用 {SYSTEM_NAME}！")
            self._add_message("system", f"📚 知识库包含 {KB_SIZE} 个问题")
            self._add_message("system", "💡 输入您的问题开始对话")
            self._add_message("system", "-" * 50)
            
            self.status_label.config(text="已清空", fg="#888")
    
    def _exit_app(self):
        """退出应用程序"""
        stats = self.session.get_statistics()
        if stats['total_queries'] > 0:
            msg = f"确定要退出吗？\n\n会话统计:\n总提问: {stats['total_queries']}\n匹配率: {stats['match_rate']:.1%}"
            if not messagebox.askyesno("退出确认", msg):
                return
        
        self.root.quit()
        self.root.destroy()


def main():
    """GUI 入口"""
    root = tk.Tk()
    app = GUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
