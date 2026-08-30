"""Memuat dokumen dari backend/data/ lalu menyimpannya ke Qdrant."""
from pathlib import Path
from pypdf import PdfReader
from app.services import embedding, vectorstore
from app.services.chunker import split_text
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
BATCH = 64
def baca_dokumen(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
     return "\n".join((h.extract_text() or "") for h in PdfReader(path).pages)
    return path.read_text(encoding="utf-8", errors="ignore")
def main() -> None:
    vectorstore.ensure_collection()
    total = 0
    for path in sorted(DATA_DIR.glob("*")):
        if path.suffix.lower() not in {".pdf", ".md", ".txt"}:
            continue
        chunks = split_text(baca_dokumen(path))
        if not chunks:
            print(f"[lewat] {path.name}: tidak ada teks terbaca")
            continue
        for i in range(0, len(chunks), BATCH):
            batch = chunks[i:i + BATCH]
            vectors = embedding.embed_documents(batch)
            vectorstore.upsert_chunks(batch, vectors, source=path.name)
        total += len(chunks)
        print(f"[ok] {path.name}: {len(chunks)} chunk")
    print(f"Selesai. Total {total} chunk tersimpan.")

if __name__ == "__main__":
    main()