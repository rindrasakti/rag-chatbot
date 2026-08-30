import json

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import Conversation, Message
from app.schemas import ChatRequest, ChatResponse, Source
from app.services import llm, rag

router = APIRouter(prefix="/api", tags=["chat"])

@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(get_db)) -> ChatResponse:
    # 1) ambil atau buat percakapan
    percakapan = db.get(Conversation, req.conversation_id) if req.conversation_id else None
    if percakapan is None:
        percakapan = Conversation(title=req.message[:80])
        db.add(percakapan)
        db.flush()

    # 2) riwayat singkat sebagai konteks percakapan
    riwayat = [{"role": m.role, "content": m.content} for m in percakapan.messages]

    # 3) jalankan RAG dengan riwayat
    try:
        answer, hits = rag.jawab(req.message, riwayat=riwayat)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Gagal memproses: {exc}")

    # 4) simpan pertanyaan dan jawaban
    db.add(Message(conversation_id=percakapan.id, role="user", content=req.message))
    db.add(Message(conversation_id=percakapan.id, role="assistant",
                   content=answer, sources=hits))
    db.commit()

    return ChatResponse(
        answer=answer,
        sources=[Source(**h) for h in hits],
        conversation_id=percakapan.id
    )


@router.post("/chat/stream")
def chat_stream(req: ChatRequest, db: Session = Depends(get_db)) -> StreamingResponse:
    # 1) ambil atau buat percakapan
    percakapan = db.get(Conversation, req.conversation_id) if req.conversation_id else None
    if percakapan is None:
        percakapan = Conversation(title=req.message[:80])
        db.add(percakapan)
        db.commit()

    riwayat = [{"role": m.role, "content": m.content} for m in percakapan.messages]
    conv_id = percakapan.id

    def event_generator():
        yield f"data: {json.dumps({'type': 'conversation_id', 'conversation_id': conv_id})}\n\n"

        hits = rag.retrieve(req.message)

        # kirim daftar sumber lebih dulu agar UI bisa langsung menampilkannya
        sumber = [
            {"source": h["source"], "chunk_index": h["chunk_index"], "score": h["score"]}
            for h in hits
        ]
        yield f"data: {json.dumps({'type': 'sources', 'sources': sumber})}\n\n"

        teks_full = ""
        try:
            for potongan in llm.chat_stream(rag.bangun_messages(req.message, hits, riwayat)):
                teks_full += potongan
                yield f"data: {json.dumps({'type': 'delta', 'text': potongan})}\n\n"

            db.add(Message(conversation_id=conv_id, role="user", content=req.message))
            db.add(Message(conversation_id=conv_id, role="assistant", content=teks_full, sources=hits))
            db.commit()
        except Exception as exc:
            yield f"data: {json.dumps({'type': 'error', 'message': str(exc)})}\n\n"

        yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
