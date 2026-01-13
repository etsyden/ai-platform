from sqlalchemy import select
from app.db.session import get_async_session
from app.db.models import Dialog

async def get_dialog_context(user_id: int, limit: int = 10) -> str:
    async with get_async_session() as session:
        result = await session.execute(
            select(Dialog)
            .where(Dialog.user_id == user_id)
            .order_by(Dialog.id.desc())
            .limit(limit)
        )
        messages = result.scalars().all()

    messages.reverse()

    context = ""
    for msg in messages:
        role = "User" if msg.role == "user" else "Assistant"
        context += f"{role}: {msg.content}\n"

    return context.strip()

async def save_message(user_id: int, role: str, content: str):
    async with get_async_session() as session:
        session.add(Dialog(user_id=user_id, role=role, content=content))
        await session.commit()

