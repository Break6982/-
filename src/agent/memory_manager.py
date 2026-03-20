import json
from pathlib import Path
from typing import List, Dict
from datetime import datetime
from src.utils.config import settings

class MemoryManager:
    def __init__(self, memory_dir: Path):
        self.memory_dir = memory_dir
        self.memory_dir.mkdir(parents=True, exist_ok=True)
        self.short_term_memory: List[Dict] = []
        self.max_short_term = 50  # 最多保留50轮对话
    
    def add_message(self, session_id: str, role: str, content: str):
        """添加单条对话消息"""
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        }
        self.short_term_memory.append(message)
        # 短期记忆截断
        if len(self.short_term_memory) > self.max_short_term:
            self.short_term_memory = self.short_term_memory[-self.max_short_term:]
        # 持久化到本地
        self._save_session(session_id)
    
    def get_history(self, session_id: str) -> List[Dict]:
        """获取当前会话历史"""
        if not self.short_term_memory:
            self._load_session(session_id)
        return self.short_term_memory
    
    def clear_history(self, session_id: str):
        """清空当前会话历史"""
        self.short_term_memory = []
        session_file = self.memory_dir / f"{session_id}.json"
        if session_file.exists():
            session_file.unlink()
    
    def _save_session(self, session_id: str):
        """保存会话到本地JSON"""
        session_file = self.memory_dir / f"{session_id}.json"
        with open(session_file, "w", encoding="utf-8") as f:
            json.dump(self.short_term_memory, f, ensure_ascii=False, indent=2)
    
    def _load_session(self, session_id: str):
        """从本地加载会话"""
        session_file = self.memory_dir / f"{session_id}.json"
        if session_file.exists():
            with open(session_file, "r", encoding="utf-8") as f:
                self.short_term_memory = json.load(f)

# 全局记忆管理实例
memory_manager = MemoryManager(settings.MEMORY_DIR)
