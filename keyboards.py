from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


# 🏠 ГЛАВНОЕ МЕНЮ
main_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🎮 Играть с ботом", callback_data="menu_play"),
        ],
        [
            InlineKeyboardButton(text="🆚 PvP (онлайн игроки)", callback_data="menu_pvp"),
        ],
        [
            InlineKeyboardButton(text="📊 Статистика", callback_data="menu_stats"),
        ],
        [
            InlineKeyboardButton(text="🏆 Рейтинг", callback_data="menu_top"),
        ],
        [
            InlineKeyboardButton(text="❓ Помощь", callback_data="menu_help"),
        ]
    ]
)


# 🎮 PvE (бот)
game_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🪨 Камень", callback_data="rock"),
            InlineKeyboardButton(text="✂️ Ножницы", callback_data="scissors"),
        ],
        [
            InlineKeyboardButton(text="📄 Бумага", callback_data="paper"),
        ],
        [
            InlineKeyboardButton(text="🔁 Назад в меню", callback_data="back_menu")
        ]
    ]
)


# 🆚 PvP КЛАВИАТУРА
pvp_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🪨 Камень", callback_data="pvp_rock"),
            InlineKeyboardButton(text="✂️ Ножницы", callback_data="pvp_scissors"),
        ],
        [
            InlineKeyboardButton(text="📄 Бумага", callback_data="pvp_paper"),
        ],
        [
            InlineKeyboardButton(text="🚪 Выйти из PvP", callback_data="back_menu")
        ]
    ]
)


# 🔁 ПОСЛЕ ИГРЫ
play_again_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🔁 Сыграть снова", callback_data="menu_play"),
        ],
        [
            InlineKeyboardButton(text="🆚 PvP режим", callback_data="menu_pvp"),
        ],
        [
            InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_menu"),
        ]
    ]
)


# ⏳ ОЖИДАНИЕ PvP
waiting_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="⏳ Ищем соперника...", callback_data="noop")
        ],
        [
            InlineKeyboardButton(text="❌ Отмена", callback_data="back_menu")
        ]
    ]
)