import httpx
from app.config import settings

PERPLEXITY_API_KEY = settings.PERPLEXITY_API_KEY


async def ask_perplexity(messages: list[dict]) -> str:
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://api.perplexity.ai/chat/completions",
            headers={
                "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "sonar-pro",
                "messages": messages,
            },
            timeout=60,
        )
    return response.json()["choices"][0]["message"]["content"]

