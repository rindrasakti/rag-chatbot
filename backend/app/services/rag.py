from app.config import settings
from app.services import embedding, llm, vectorstore
 
RAG_SYSTEM_PROMPT = """Anda adalah asisten internal perusahaan.
 
ATURAN MENJAWAB:
1. Jawab HANYA berdasarkan KONTEKS yang diberikan di bawah.
2. Bila konteks tidak memuat jawabannya, katakan dengan jujur:
   "Maaf, informasi tersebut tidak saya temukan pada dokumen yang tersedia."
   Jangan mengarang dan jangan memakai pengetahuan umum Anda.
3. Sebutkan nomor sumber yang Anda pakai dalam format [1], [2].
4. Jawab dalam Bahasa Indonesia yang ringkas dan jelas.
"""
 
 
def bangun_konteks(hits: list[dict]) -> str:
    return "\n\n".join(
        f"[{i}] (sumber: {hit['source']})\n{hit['text']}"
        for i, hit in enumerate(hits, start=1)
    )
 
 
def retrieve(pertanyaan: str) -> list[dict]:
    vector = embedding.embed_query(pertanyaan)
    return vectorstore.search(
        vector=vector,
        limit=settings.top_k,
        score_threshold=settings.score_threshold,
    )
 
 
def bangun_messages(pertanyaan: str, hits: list[dict],
                    riwayat: list[dict] | None = None) -> list[dict]:
    konteks = bangun_konteks(hits) if hits else "(tidak ada dokumen relevan)"
 
    messages = [{"role": "system", "content": RAG_SYSTEM_PROMPT}]
    if riwayat:
        messages.extend(riwayat[-6:])       # 3 giliran terakhir
    messages.append({
        "role": "user",
        "content": f"KONTEKS:\n{konteks}\n\nPERTANYAAN: {pertanyaan}",
    })
    return messages
 
 
def jawab(pertanyaan: str, riwayat: list[dict] | None = None) -> tuple[str, list[dict]]:
    hits = retrieve(pertanyaan)
    return llm.chat(bangun_messages(pertanyaan, hits, riwayat)), hits
