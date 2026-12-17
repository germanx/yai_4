# FastAPI

## install

uv init && uv sync

uv add "fastapi[standard]"
uv add openai
uv add dotenv
uv add httpx


## Powershell
```
.venv\Scripts\Activate.ps1
$env:UV_NATIVE_TLS = "1"
uv sync

## run

uvicorn main:app --reload
uvicorn chat_server:app
```

## ollama

ollama run qwen2.5:7b

BASE_URL = os.getenv("LLM_BASE_URL", "http://127.0.0.1:11434/v1")

## curl

```
curl.exe -X GET http://127.0.0.1:8000/
curl -X GET http://127.0.0.1:8000/users/42

curl.exe -X POST http://127.0.0.1:8000/chat `  -H "Content-Type: application/json"`
-d "{\"message\": \"привет\"}"
```

## Docker

docker build -f Dockerfile -t simple-app:1.0.0 .

docker image ls
docker image ls --format "table {{.Repository}}:{{.Tag}}\t{{.Size}}"

### app
docker build -t fastapi-app:0.0.1 .
docker run -p 8000:8000 --env-file=.env fastapi-app:0.0.1 

docker build -t fastapi-app:0.0.2 .
docker run -p 8000:8000 --env-file=.env fastapi-app:0.0.2

docker image ls fastapi-app --format "table {{.Repository}}:{{.Tag}}\t{{.Size}}"