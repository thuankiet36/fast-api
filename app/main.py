from fastapi import FastAPI
from app.api.user import router as user_router
from app.api.chat import router as chat_router

app = FastAPI(
    title="FastAPI Demo",
    version="1.0.0"
)

@app.get("/")
def health_check():
    return {"status": "OK"}

app.include_router(user_router, prefix="/users", tags=["Users"])
app.include_router(chat_router, prefix="/ai", tags=["RAG"])