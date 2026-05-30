# main.py
import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from bot.handlers import router

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("🚨 Токен не найден! Проверь файл .env")

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Подключаем обработчики
dp.include_router(router)

async def main():
    logging.info("🚀 Бот запущен. Жду команды...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())