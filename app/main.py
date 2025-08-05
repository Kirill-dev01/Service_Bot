import asyncio
import logging
import os
from logging.handlers import RotatingFileHandler

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.database.models import Base
from app.handlers import common, services, application
from app.middlewares.db import DbSessionMiddleware
from app.middlewares.activity import ActivityMiddleware
from app.scheduler import send_daily_report


async def main():
    load_dotenv()

    log_format = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    log_level = logging.INFO
    logging.basicConfig(level=log_level, format=log_format)
    error_handler = RotatingFileHandler(
        "bot_errors.log", maxBytes=1024 * 1024, backupCount=1)
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(logging.Formatter(log_format))
    logging.getLogger().addHandler(error_handler)

    db_url = (
        f"postgresql+asyncpg://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@"
        f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('POSTGRES_DB')}"
    )
    engine = create_async_engine(db_url, echo=False)
    session_maker = async_sessionmaker(engine, expire_on_commit=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    bot = Bot(token=os.getenv("BOT_TOKEN"))
    dp = Dispatcher()

    dp.update.middleware(DbSessionMiddleware(session_pool=session_maker))
    dp.update.middleware(ActivityMiddleware())

    dp.include_router(common.router)
    dp.include_router(services.router)
    dp.include_router(application.router)

    scheduler = AsyncIOScheduler(timezone="Europe/Moscow")
    scheduler.add_job(
        send_daily_report,
        trigger='cron',
        hour=9,
        minute=0,
        kwargs={'bot': bot, 'session_pool': session_maker}
    )
    scheduler.start()
    logging.info("Scheduler started.")

    logging.info("Starting bot...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot stopped.")
