# FastAPI

## install
uv init && uv sync

uv add "fastapi[standard]"
uv add openai
uv add dotenv
uv add httpx


## run
uvicorn main:app --reload 
uvicorn chat_server:app

## ollama
ollama run qwen2.5:7b

BASE_URL = os.getenv("LLM_BASE_URL", "http://127.0.0.1:11434/v1")


## curl

curl.exe -X GET http://127.0.0.1:8000/
curl -X GET http://127.0.0.1:8000/users/42

curl.exe -X POST http://127.0.0.1:8000/chat `
  -H "Content-Type: application/json" `
  -d "{\"message\": \"привет\"}"

curl.exe -X POST http://127.0.0.1:8000/chat `
  -H "Content-Type: application/json" `
  -d '{
    "model": " qwen2.5:7b",
    "temperature": 0.7,
    "messages": [
      {"role": "system", "content": "You are useful assistant."},
      {"role": "user", "content": "Hi! Explain FastAPI with simple words."}
    ]
  }' 