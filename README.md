# FastAPI

uv init && uv sync

uv add "fastapi[standard]"
uv add openai
uv add dotenv
uv add httpx

## curl

curl -X GET http://127.0.0.1:8000/
curl -X GET http://127.0.0.1:8000/users/42
