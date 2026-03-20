import sqlite3
from pathlib import Path

# 数据库路径（保持不变）
DB_PATH = Path(__file__).parent.parent.parent / "data" / "knowledge_base" / "knowledge.db"
DB_PATH.parent.mkdir(exist_ok=True)

class KnowledgeDB:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
            cls._instance.conn.row_factory = sqlite3.Row
            cls._instance.create_table()
        return cls._instance

    def create_table(self):
        """创建知识表"""
        self.conn.execute('''CREATE TABLE IF NOT EXISTS knowledge 
            (id INTEGER PRIMARY KEY AUTOINCREMENT, 
             name TEXT NOT NULL UNIQUE, 
             definition TEXT, 
             key_formulas TEXT, 
             main_tag TEXT, 
             sub_tags TEXT)''')
        self.conn.commit()

    def search(self, key):
        """原生模糊搜索（保留原有功能）"""
        key = key.strip().lower()
        rows = self.conn.execute('''SELECT * FROM knowledge 
            WHERE name LIKE ? OR definition LIKE ?''', 
            (f"%{key}%", f"%{key}%"))
        return [dict(r) for r in rows]

    # ===================== 新增：工具调用核心函数 =====================
    def get_all_knowledge_names(self):
        """【动态知识清单】获取所有知识点名称，实时同步库更新"""
        cursor = self.conn.execute("SELECT name FROM knowledge")
        return [row["name"] for row in cursor.fetchall()]

    def get_knowledge_by_name(self, name):
        """【工具调用】根据知识点名称，精准查询本地知识详情"""
        if not name:
            return None
        row = self.conn.execute("SELECT * FROM knowledge WHERE name = ?", (name,)).fetchone()
        return dict(row) if row else None

    def count(self):
        """获取知识点数量"""
        result = self.conn.execute("SELECT COUNT(*) FROM knowledge").fetchone()
        return result[0] if result else 0

    def insert(self, name, definition="", main_tag="数学建模", key_formulas="", sub_tags=""):
        """插入或更新知识点"""
        try:
            self.conn.execute('''INSERT OR REPLACE INTO knowledge 
                (name, definition, key_formulas, main_tag, sub_tags) VALUES (?, ?, ?, ?, ?)''', 
                (name, definition, key_formulas, main_tag, sub_tags))
            self.conn.commit()
            return True, f"✅ {name} 导入成功"
        except Exception as e:
            print(f"ERROR: 插入知识点失败: {e}")
            return False, f"❌ 导入失败: {str(e)}"

# 全局知识库实例
knowledge_db = KnowledgeDB()
