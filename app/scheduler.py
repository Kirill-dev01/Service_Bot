import os
import logging
from aiogram import Bot
from aiogram.exceptions import TelegramAPIError
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.database.requests import get_daily_active_users_count


async def send_daily_report(bot: Bot, session_pool: async_sessionmaker):
    admin_id = os.getenv("ADMIN_ID")
    if not admin_id:
        logging.error("ADMIN_ID не найден в .env. Отправка отчёта невозможна.")
        return

    async with session_pool() as session:
        user_count = await get_daily_active_users_count(session)

    report_text = f"📊 За прошедшие сутки ботом воспользовались {user_count} пользователей."

    try:
        await bot.send_message(chat_id=admin_id, text=report_text)
        logging.info(f"Ежедневный отчёт успешно отправлен: {report_text}")
    except TelegramAPIError as e:
        logging.error(f"Не удалось отправить ежедневный отчёт: {e}")
