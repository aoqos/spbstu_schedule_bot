import asyncio
import logging
import os
from dotenv import load_dotenv

# aiogram 3.x импорты
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command  # 👈 Важно: импортируем фильтр

# 1. Загружаем токен
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("🚨 Токен не найден! Проверь файл .env")

# 2. Логирование
logging.basicConfig(level=logging.INFO)

# 3. Создаём бота и диспетчер
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# 4. Обработчик команды /start (исправленный синтаксис для aiogram 3.x)
@dp.message(Command("start"))  # 👈 Теперь используем Command() как фильтр
async def cmd_start(message: types.Message):
    await message.answer("👋 Привет! Я бот расписания СПбПУ.\n"
                         "Пока умею только здороваться. Скоро научусь парсить сайт!")

# 5. Запуск
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())