from openai import OpenAI
from app.config import settings
# 9Router kompatibel OpenAI, jadi SDK resmi OpenAI dipakai apa adanya —
# cukup ganti base_url. Ganti provider nanti tidak mengubah kode ini.
client = OpenAI(
    base_url=settings.router_base_url,
    api_key=settings.router_api_key or "dummy",
    timeout=60.0,
)
SYSTEM_PROMPT = (
    "Anda adalah asisten internal yang menjawab dalam Bahasa Indonesia "
    "secara ringkas, sopan, dan faktual."
)
def chat(messages: list[dict], temperature: float = 0.2) -> str:
    """Mengirim percakapan ke LLM dan mengembalikan teks jawaban."""
    response = client.chat.completions.create(
        model=settings.router_model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content or ""

from collections.abc import Iterator
 
 
def chat_stream(messages: list[dict], temperature: float = 0.2) -> Iterator[str]:
    """Menghasilkan potongan teks jawaban satu per satu."""
    stream = client.chat.completions.create(
        model=settings.router_model,
        messages=messages,
        temperature=temperature,
        stream=True,
    )
    for chunk in stream:
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta
