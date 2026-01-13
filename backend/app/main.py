from fastapi import FastAPI
from app.bot.main import start_bot
from app.db import init_db
import asyncio

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    await init_db()
    asyncio.create_task(start_bot())

@app.get("/")
async def root():
    return {"status": "ok"}

