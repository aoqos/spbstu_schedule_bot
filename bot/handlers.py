# bot/handlers.py
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from parser.schedule import get_schedule

router = Router()
GROUP_URL = "https://ruz.spbstu.ru/faculty/93/groups/41718"

@router.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "👋 Привет! Я бот расписания СПбПУ.\n"
        "Используй `/schedule` для получения расписания на неделю.\n"
        "Сейчас работаю в тестовом режиме для группы 3231302/50003."
    )

@router.message(Command("schedule"))
async def cmd_schedule(message: Message):
    await message.answer("⏳ Загружаю расписание с сайта ruz.spbstu.ru...")
    schedule_text = get_schedule(GROUP_URL)
    await message.answer(schedule_text)