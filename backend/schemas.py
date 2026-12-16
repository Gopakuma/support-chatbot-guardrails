from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)


class Source(BaseModel):
    title: str
    slug: str
    score: float


class ChatResponse(BaseModel):
    answer: str
    answered: bool
    sources: list[Source]