import asyncio
import random

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from config import TOKEN
from keyboards import main_menu, game_keyboard, play_again_keyboard
from database import create_table, add_user, update_stats, get_stats
from game_logic import get_bot_choice, determine_winner, choices


bot = Bot(token=TOKEN)
dp = Dispatcher()


# ------------------ START ------------------

@dp.message(Command("start"))
async def start(message: Message):
    add_user(
        message.from_user.id,
        message.from_user.username or "NoName"
    )

    await message.answer(
        "🎮 КАМЕНЬ • НОЖНИЦЫ • БУМАГА\n\n"
        "Выбери действие 👇",
        reply_markup=main_menu
    )


# ------------------ CALLBACK ------------------

@dp.callback_query()
async def callback_handler(callback: CallbackQuery):
    data = callback.data

    # 🏠 ИГРОВОЕ МЕНЮ
    if data == "menu_play":
        await callback.message.answer(
            "⚔ Выбери свой ход:",
            reply_markup=game_keyboard
        )

    # 📊 СТАТИСТИКА
    elif data == "menu_stats":
        stats = get_stats(callback.from_user.id)

        if not stats:
            await callback.message.answer("📊 Статистика пустая")
            await callback.answer()
            return

        w, l, d = stats
        total = w + l + d
        winrate = round((w / total) * 100, 1) if total else 0

        await callback.message.answer(
            f"📊 ТВОЯ СТАТИСТИКА\n\n"
            f"🏆 Победы: {w}\n"
            f"💀 Поражения: {l}\n"
            f"🤝 Ничьи: {d}\n"
            f"🎮 Всего игр: {total}\n"
            f"📈 WinRate: {winrate}%"
        )

    # ❓ ПОМОЩЬ
    elif data == "menu_help":
        await callback.message.answer(
            "❓ КАК ИГРАТЬ:\n\n"
            "1. Нажми 🎮 Играть\n"
            "2. Выбери ход\n"
            "3. Побеждай 😎"
        )

    # 🔙 В МЕНЮ
    elif data == "back_menu":
        await callback.message.answer(
            "🏠 Главное меню:",
            reply_markup=main_menu
        )

    # 🎮 ИГРОВЫЕ ХОДЫ
    elif data in ["rock", "scissors", "paper"]:
        user_choice = data
        bot_choice = get_bot_choice()

        result = determine_winner(user_choice, bot_choice)

        # обновляем статистику
        update_stats(callback.from_user.id, result)

        translate = {
            "rock": "🪨 Камень",
            "scissors": "✂️ Ножницы",
            "paper": "📄 Бумага"
        }

        result_text = {
            "win": "🏆 Победа!",
            "lose": "💀 Поражение!",
            "draw": "🤝 Ничья!"
        }

        await callback.message.answer(
            f"🎯 Ты: {translate[user_choice]}\n"
            f"🤖 Бот: {translate[bot_choice]}\n\n"
            f"{result_text[result]}",
            reply_markup=play_again_keyboard
        )

    # 🔁 СЫГРАТЬ СНОВА
    elif data == "play_again":
        await callback.message.answer(
            "⚔ Выбери ход:",
            reply_markup=game_keyboard
        )

    await callback.answer()


# ------------------ RUN ------------------

async def main():
    create_table()
    print("🤖 Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())