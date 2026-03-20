from src.knowledge_base.db_manager import knowledge_db
class KnowledgeManager:
    def __init__(self):
        self.db=knowledge_db
    def load_all(self):
        return self.db.get_all()
    def count(self):
        return self.db.count()
knowledge_manager=KnowledgeManager()
