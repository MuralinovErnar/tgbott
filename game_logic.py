import random


# 🎮 отображение ходов
choices = {
    "rock": "🪨 Камень",
    "scissors": "✂️ Ножницы",
    "paper": "📄 Бумага"
}


# ------------------ BOT CHOICE ------------------

def get_bot_choice():
    return random.choice(list(choices.keys()))


# ------------------ PvE (игрок vs бот) ------------------

def determine_winner(user_choice, bot_choice):
    if user_choice == bot_choice:
        return "draw"

    win_map = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if win_map[user_choice] == bot_choice:
        return "win"

    return "lose"


# ------------------ PvP (игрок vs игрок) ------------------

def determine_pvp_winner(p1_choice, p2_choice):
    if p1_choice == p2_choice:
        return "draw"

    win_map = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if win_map[p1_choice] == p2_choice:
        return "p1"

    return "p2"


# ------------------ UI TEXT ------------------

def translate(choice):
    return choices.get(choice, "❓")