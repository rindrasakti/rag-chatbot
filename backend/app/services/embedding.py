import cohere
from app.config import settings
co = cohere.ClientV2(api_key=settings.cohere_api_key)
def _embed(texts: list[str], input_type: str) -> list[list[float]]:
    response = co.embed(
    texts=texts,
    model=settings.embed_model,
    input_type=input_type,
    embedding_types=["float"],
    )
    # 'float' adalah kata kunci Python, SDK mengeksposnya sebagai .float_
    return response.embeddings.float_
def embed_documents(texts: list[str]) -> list[list[float]]:
    """Embedding untuk potongan dokumen yang akan DISIMPAN."""
    return _embed(texts, input_type="search_document")
def embed_query(text: str) -> list[float]:
    """Embedding untuk pertanyaan yang akan DICARI."""
    return _embed([text], input_type="search_query")[0]