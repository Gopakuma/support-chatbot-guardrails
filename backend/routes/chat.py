from fastapi import APIRouter
from backend.schemas import ChatRequest, ChatResponse
from backend.services.rag import answer_question

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(body: ChatRequest):
    return answer_question(body.question)