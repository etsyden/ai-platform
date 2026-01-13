from aiogram import Router, types
from app.ai.router import ask_llm

router = Router()

@router.message()
async def handle_message(message: types.Message):
    user_id = message.from_user.id
    text = message.text

    reply = await ask_llm(user_id, text)
    await message.answer(reply)

