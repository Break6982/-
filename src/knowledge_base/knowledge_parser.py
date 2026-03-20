import sqlite3, json, chromadb
from pathlib import Path
from typing import List, Optional
from datetime import datetime
from .tag_system import KnowledgeItem, MainTag, SubTag, ChildTag
from src.utils.config import settings
from chromadb.utils import embedding_functions

# SQLite结构化存储
class SQLiteStore:
    def __init__(self, path: Path):
        self.db_path = str(path/"knowledge.db")
    def _get_connection(self):
        return sqlite3.connect(self.db_path)
    def get(self, id: str) -> Optional[KnowledgeItem]:
        conn = self._get_connection()
        try:
            # 使用name作为id查询，因为当前数据库使用自增id
            row = conn.execute("SELECT * FROM knowledge WHERE name=?", (id,)).fetchone()
            if not row:
                # 尝试使用id查询
                row = conn.execute("SELECT * FROM knowledge WHERE id=?", (id,)).fetchone()
            if not row: return None
            # 适配当前数据库表结构
            main_tag_str = row[4] if len(row) > 4 else "数学建模"
            # 处理MainTag转换
            if main_tag_str == "CONCEPT":
                main_tag = MainTag.CONCEPT
            elif main_tag_str == "ALGORITHM":
                main_tag = MainTag.ALGORITHM
            else:
                main_tag = MainTag.MODEL
            
            return KnowledgeItem(
                id=str(row[0]),  # 转换为字符串
                name=row[1],
                main_tag=main_tag,
                sub_tags=[],  # 暂时为空，避免SubTag转换错误
                child_tags=[],
                definition=row[2] if len(row) > 2 else "",
                key_formulas=row[3].split("\n") if len(row) > 3 and row[3] else [],
                conditions=[],
                steps=[],
                code_example=None,
                difficulty="INTERMEDIATE",
                created_at=datetime.now()
            )
        finally:
            conn.close()
    def get_all(self) -> List[KnowledgeItem]:
        conn = self._get_connection()
        try:
            rows = conn.execute("SELECT * FROM knowledge").fetchall()
            items = []
            for row in rows:
                main_tag_str = row[4] if len(row) > 4 else "数学建模"
                # 处理MainTag转换
                if main_tag_str == "CONCEPT":
                    main_tag = MainTag.CONCEPT
                elif main_tag_str == "ALGORITHM":
                    main_tag = MainTag.ALGORITHM
                else:
                    main_tag = MainTag.MODEL
                
                items.append(KnowledgeItem(
                    id=str(row[0]),  # 转换为字符串
                    name=row[1],
                    main_tag=main_tag,
                    sub_tags=[],  # 暂时为空，避免SubTag转换错误
                    child_tags=[],
                    definition=row[2] if len(row) > 2 else "",
                    key_formulas=row[3].split("\n") if len(row) > 3 and row[3] else [],
                    conditions=[],
                    steps=[],
                    code_example=None,
                    difficulty="INTERMEDIATE",
                    created_at=datetime.now()
                ))
            return items
        finally:
            conn.close()

# Chroma向量存储
chroma_store = None
if settings.USE_VECTOR_SEARCH:
    try:
        chroma_client = chromadb.PersistentClient(path=str(Path(__file__).parent/"chroma_db"))
        embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="paraphrase-multilingual-MiniLM-L12-v2"
        )
        chroma_store = chroma_client.get_or_create_collection(
            name="math_knowledge",
            embedding_function=embedding_func
        )
    except Exception as e:
        print(f"Chroma初始化失败: {e}")

# 初始化存储（使用与db_manager.py相同的数据库路径）
db_path = Path(__file__).parent.parent.parent / "data" / "knowledge_base"
db_path.mkdir(exist_ok=True)
store = SQLiteStore(db_path)

# 公共接口函数
def get_knowledge(id: str) -> Optional[KnowledgeItem]:
    """根据ID获取知识点"""
    return store.get(id)

def get_all_knowledge() -> List[KnowledgeItem]:
    """获取所有知识点"""
    return store.get_all()

def save_knowledge(item: KnowledgeItem):
    """保存知识点"""
    # 使用db_manager的insert方法保存，确保表结构匹配
    from .db_manager import knowledge_db
    knowledge_db.insert(
        name=item.name,
        definition=item.definition,
        main_tag=item.main_tag.value,
        key_formulas="\n".join(item.key_formulas) if item.key_formulas else "",
        sub_tags=",".join([t.value for t in item.sub_tags]) if item.sub_tags else ""
    )
    # 同时保存到向量数据库
    if chroma_store:
        try:
            chroma_store.upsert(
                documents=[item.definition],
                metadatas=[{
                    "id": item.id,
                    "name": item.name,
                    "main_tag": item.main_tag.value,
                    "difficulty": item.difficulty
                }],
                ids=[item.id]
            )
        except Exception as e:
            print(f"向量存储失败: {e}")

# 初始化数据
def init_default_data():
    """初始化默认数据"""
    from .init_data import default_knowledge
    for item in default_knowledge:
        save_knowledge(item)
    print(f"已初始化 {len(default_knowledge)} 个知识点")
    
    # 初始化搜索引擎索引
    try:
        from .search_engine_optimized import init_search_engine
        init_search_engine()
    except ImportError:
        print("注意：优化搜索引擎未初始化")