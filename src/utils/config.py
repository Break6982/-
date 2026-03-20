import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).parent.parent.parent
env_path = BASE_DIR/".env" if (BASE_DIR/".env").exists() else BASE_DIR/".env.example"
load_dotenv(env_path)

class Settings(BaseSettings):
    BASE_DIR: Path = BASE_DIR
    DATA_DIR: Path = BASE_DIR/"data"
    KNOWLEDGE_BASE_DIR: Path = DATA_DIR/"knowledge_base"
    VECTOR_DB_DIR: Path = DATA_DIR/"vector_db"
    MEMORY_DIR: Path = DATA_DIR/"memory"

    # 豆包API
    VOLCENGINE_API_KEY: str = os.getenv("VOLCENGINE_API_KEY", "")
    VOLCENGINE_BASE_URL: str = os.getenv("VOLCENGINE_BASE_URL", "")
    VOLCENGINE_MODEL: str = os.getenv("VOLCENGINE_MODEL", "")
    VOLCENGINE_MODEL_FAST: str = os.getenv("VOLCENGINE_MODEL_FAST", "doubao-seed-2-0-mini-260215")

    # 本地模型
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3:8b")

    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    SERVER_PORT: int = int(os.getenv("SERVER_PORT", 8501))
    SEARCH_TOP_K: int = 20
    EDIT_DISTANCE_THRESHOLD: int = 3
    USE_VECTOR_SEARCH: bool = os.getenv("USE_VECTOR_SEARCH", "False").lower() == "true"

    def init_dirs(self):
        for d in [self.KNOWLEDGE_BASE_DIR, self.VECTOR_DB_DIR, self.MEMORY_DIR, BASE_DIR/"src/ui/pages"]:
            d.mkdir(parents=True, exist_ok=True)

settings = Settings()
settings.init_dirs()
