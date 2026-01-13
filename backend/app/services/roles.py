from sqlalchemy import select
from app.db.session import SessionLocal
from app.db.models import User

async def get_role(user_id: int):
    async with SessionLocal() as db:
        result = await db.execute(select(User.role).where(User.id == user_id))
        return result.scalar()

async def set_role(user_id: int, role: str):
    async with SessionLocal() as db:
        user = await db.get(User, user_id)
        user.role = role
        await db.commit()

