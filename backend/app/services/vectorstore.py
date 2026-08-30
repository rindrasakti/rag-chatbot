import uuid
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams
from app.config import settings
client = QdrantClient(url=settings.qdrant_url)

def ensure_collection() -> None:
    """Membuat koleksi bila belum ada. Aman dipanggil berkali-kali."""
    if not client.collection_exists(settings.qdrant_collection):
        client.create_collection(
            collection_name=settings.qdrant_collection,
            vectors_config=VectorParams(
            size=settings.embed_dim, # WAJIB sama dengan dimensi model
            distance=Distance.COSINE,
            ),
        )

def upsert_chunks(chunks: list[str], vectors: list[list[float]], source: str) -> int:
    points = [
    PointStruct(
            # id deterministik: script boleh diulang tanpa menggandakan data
            id=str(uuid.uuid5(uuid.NAMESPACE_URL, f"{source}::{i}")),
            vector=vector,
            payload={"text": chunk, "source": source, "chunk_index": i},
        )
        for i, (chunk, vector) in enumerate(zip(chunks, vectors))
    ]
    client.upsert(collection_name=settings.qdrant_collection, points=points, wait=True)
    return len(points)

def search(vector: list[float], limit: int, score_threshold: float) -> list[dict]:
    hits = client.query_points(
        collection_name=settings.qdrant_collection,
        query=vector,
        limit=limit,
        score_threshold=score_threshold,
        with_payload=True,
    ).points
    return [{**hit.payload, "score": hit.score} for hit in hits]