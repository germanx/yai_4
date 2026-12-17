import os
from typing import Annotated

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from openai import AsyncOpenAI, OpenAIError
from pydantic import BaseModel, Field

app = FastAPI()

# Загружаем переменные окружения из `.env` файла
# для настройки переменных доступа к LLM-провайдеру
load_dotenv()

TOKEN = os.environ["TOKEN"]
BASE_URL = os.environ["BASE_URL"]


class CompleteRequest(BaseModel):
    prompt: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Текстовый запрос пользователя.",
    )
    model: str = "openrouter/free"

class CompleteResponse(BaseModel):
    result: str


def get_openai_client() -> AsyncOpenAI:
    """
    Создает и возвращает асинхронный клиент OpenAI API.

    Используется как dependency в FastAPI для внедрения клиента
    в обработчики запросов.
    """
    return AsyncOpenAI(
        base_url=BASE_URL,
        api_key=TOKEN,
    )


@app.post("/complete", response_model=CompleteResponse)
async def complete(
    request: CompleteRequest,
    client: Annotated[AsyncOpenAI, Depends(get_openai_client)],
) -> CompleteResponse:
    """
    Генерирует текстовый ответ для переданного промпта.

    Args:
        request: Тело запроса с промптом и названием модели.
        client: Асинхронный клиент OpenAI API.

    Returns:
        CompleteResponse: Сгенерированный текст.

    Raises:
        HTTPException:
            - 502, если произошла ошибка при обращении к OpenAI API.
            - 500, если возникла внутренняя ошибка сервера.
    """
    try:
        response = await client.responses.create(
            model=request.model,
            input=request.prompt,
        )

        return CompleteResponse(
            result=response.output_text,
        )

    except OpenAIError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"OpenAI API error: {exc}",
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Internal server error",
        )