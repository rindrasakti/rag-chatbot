def split_text(text: str, chunk_size: int = 800, overlap: int = 100) -> list[str]:
    """Memotong teks menjadi bagian kecil tanpa memotong kata di tengah."""
    if overlap >= chunk_size:
        raise ValueError("overlap harus lebih kecil dari chunk_size")

    text = " ".join(text.split())
    if not text:
     return []

    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        if end < len(text):
            spasi = text.rfind(" ", start, end)
            if spasi > start:
                end = spasi
        potongan = text[start:end].strip()
        if potongan:
            chunks.append(potongan)
        if end >= len(text):
                break
        start = max(end - overlap, start + 1)
    return chunks