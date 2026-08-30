from fastapi import APIRouter, File, HTTPException, UploadFile
 
from app.services import embedding, vectorstore
from app.services.chunker import split_text
 
router = APIRouter(prefix="/api/documents", tags=["documents"])
 
EKSTENSI_DIIZINKAN = {".txt", ".md"}
UKURAN_MAKS = 10 * 1024 * 1024      # 10 MB
 
 
@router.post("")
async def unggah(file: UploadFile = File(...)) -> dict:
    nama = file.filename or "tanpa-nama"
    if not any(nama.lower().endswith(ext) for ext in EKSTENSI_DIIZINKAN):
        raise HTTPException(status_code=400, detail="Format file tidak didukung")
 
    isi = await file.read()
    if len(isi) > UKURAN_MAKS:
        raise HTTPException(status_code=413, detail="Ukuran file melebihi 10 MB")
 
    chunks = split_text(isi.decode("utf-8", errors="ignore"))
    if not chunks:
        raise HTTPException(status_code=400, detail="Tidak ada teks yang dapat dibaca")
 
    vectorstore.ensure_collection()
    vectors = embedding.embed_documents(chunks)
    jumlah = vectorstore.upsert_chunks(chunks, vectors, source=nama)
 
    return {"filename": nama, "chunks": jumlah}
