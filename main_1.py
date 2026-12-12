from fastapi import FastAPI
from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


app = FastAPI()


@app.post("/chat")
async def chat(request: ChatRequest) -> ChatResponse:
    return ChatResponse(response=f"Вы написали: {request.message}")