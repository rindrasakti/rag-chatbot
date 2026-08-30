from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
 
from app.db import get_db
from app.models import Conversation
 
router = APIRouter(prefix="/api/conversations", tags=["conversations"])
 
 
@router.get("")
def daftar_percakapan(db: Session = Depends(get_db)) -> list[dict]:
    rows = db.scalars(
        select(Conversation).order_by(Conversation.created_at.desc()).limit(50)
    ).all()
    return [{"id": c.id, "title": c.title,
             "created_at": c.created_at.isoformat()} for c in rows]
 
 
@router.get("/{conversation_id}/messages")
def pesan_percakapan(conversation_id: int, db: Session = Depends(get_db)) -> list[dict]:
    percakapan = db.get(Conversation, conversation_id)
    if percakapan is None:
        raise HTTPException(status_code=404, detail="Percakapan tidak ditemukan")
    return [{"role": m.role, "content": m.content, "sources": m.sources}
            for m in percakapan.messages]
