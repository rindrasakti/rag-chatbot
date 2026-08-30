from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    """Seluruh konfigurasi aplikasi dibaca dari file .env."""
    # 9Router
    router_base_url: str = "http://localhost:20128/v1"
    router_api_key: str = ""
    router_model: str = "auto"
    # Cohere
    cohere_api_key: str = ""
    embed_model: str = "embed-multilingual-v3.0"
    embed_dim: int = 1024
    # Qdrant
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "knowledge_base"
    # PostgreSQL
    database_url: str = "postgresql+psycopg://chatbot:chatbot@localhost:5432/chatbot"
    # Perilaku RAG
    top_k: int = 5
    score_threshold: float = 0.25
    cors_origins: str = "http://localhost:3000"
    model_config = SettingsConfigDict(
        env_file=(ROOT_DIR / ".env", ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )
settings = Settings()