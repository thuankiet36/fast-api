from fastapi import APIRouter
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.rag_service import RagService

router = APIRouter()
rag_service = RagService()

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    answer = rag_service.ask(request.question)
    return {"answer": answer}