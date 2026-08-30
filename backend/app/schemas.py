from pydantic import BaseModel, Field
class Source(BaseModel):
    text: str
    source: str
    chunk_index: int
    score: float
class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    conversation_id: int | None = None
    temperature: float = Field(default=0.2, ge=0.0, le=1.0)

class ChatResponse(BaseModel):
    answer: str
    sources: list[Source] = []
    conversation_id: int | None = None