from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import chat, conversations, documents
app = FastAPI(title="Chatbot RAG API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(conversations.router)      # tambahkan baris ini
app.include_router(documents.router)      # tambahkan baris ini
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}