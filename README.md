# FastAPI

## py install
uv init 
uv sync

source .venv/bin/activate

uv add "fastapi[standard]"
uv add openai
uv add httpx
uv add pydantic-settings

uv add --dev pytest

uv add qdrant-client

uv add --dev httpx-sse


### remove
uv remove pydantic-settings


## ollama
ollama run qwen2.5:7b
BASE_URL = os.getenv("LLM_BASE_URL", "http://127.0.0.1:11434/v1")

## start
uvicorn src.app:app --reload
uv run uvicorn src.app:app --reload

> tests
uv run pytest tests/test_settings.py -v
curl http://localhost:8000/docs


## docker
docker build -t fastapi-app:0.0.4 .
docker run --rm --env-file=.env -p 8000:8000 fastapi-app:0.0.4

docker compose up
docker compose up --build
docker compose up -d --force-recreate api

docker compose down
docker compose down --volumes

> example
docker run --env-file=.env -p 8000:8000 my-service


## Docker Compose: поднимаем полный стек сервиса

### Задание 5 из 6
curl http://localhost:8000/rag/query

> Создайте коллекцию
curl -X PUT http://localhost:6333/collections/example_collection \
  -H "Content-Type: application/json" \
  -d '{
    "vectors": {
      "size": 4,
      "distance": "Cosine"
    }
  }'

docker compose down --volumes


## Асинхронная обработка и streaming ответов

### Задание 3 из 6

curl -N http://localhost:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Ответь одним коротким абзацем: зачем нужен streaming?"
      }
    ],
    "temperature": 0.2
  }'