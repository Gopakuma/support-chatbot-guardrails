from fastapi import FastAPI
from backend.config import API_KEY
from backend.routes import chat

app = FastAPI(title="Support Chatbot")
app.include_router(chat.router)


@app.get("/health")
def health():
    return {"status": "ok", "gemini_key_loaded": bool(API_KEY)}