import datetime
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import Application, UserActivity


async def add_application(session: AsyncSession, user_data: dict, user_id: int, username: str | None):
    new_app = Application(
        user_id=user_id,
        username=username,
        service=user_data['service'],
        name=user_data['name'],
        phone=user_data['phone']
    )
    session.add(new_app)
    await session.commit()


async def add_user_activity(session: AsyncSession, user_id: int):
    session.add(UserActivity(user_id=user_id))
    await session.commit()


async def get_daily_active_users_count(session: AsyncSession) -> int:
    twenty_four_hours_ago = datetime.datetime.now() - datetime.timedelta(hours=24)

    query = (
        select(func.count(func.distinct(UserActivity.user_id)))
        .where(UserActivity.timestamp >= twenty_four_hours_ago)
    )
    result = await session.execute(query)
    return result.scalar_one()
