import openai
from app.config import settings

openai.api_key = settings.OPENAI_API_KEY


async def ask_openai(messages: list[dict]) -> str:
    response = await openai.ChatCompletion.acreate(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
    )
    return response.choices[0].message["content"]

