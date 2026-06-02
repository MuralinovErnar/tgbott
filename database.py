import sqlite3


# ------------------ CONNECT ------------------

def connect_db():
    return sqlite3.connect("database.db")


# ------------------ INIT DB ------------------

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    # 👤 игроки
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            wins INTEGER DEFAULT 0,
            losses INTEGER DEFAULT 0,
            draws INTEGER DEFAULT 0
        )
    """)

    # ⚔ PvP матчи (для будущих турниров тоже)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player1 INTEGER,
            player2 INTEGER,
            winner INTEGER,
            p1_move TEXT,
            p2_move TEXT
        )
    """)

    conn.commit()
    conn.close()


# ------------------ USERS ------------------

def add_user(user_id, username):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO users (user_id, username)
        VALUES (?, ?)
    """, (user_id, username))

    conn.commit()
    conn.close()


def update_stats(user_id, result):
    conn = connect_db()
    cursor = conn.cursor()

    if result == "win":
        cursor.execute("""
            UPDATE users
            SET wins = wins + 1
            WHERE user_id = ?
        """, (user_id,))

    elif result == "loss":
        cursor.execute("""
            UPDATE users
            SET losses = losses + 1
            WHERE user_id = ?
        """, (user_id,))

    elif result == "draw":
        cursor.execute("""
            UPDATE users
            SET draws = draws + 1
            WHERE user_id = ?
        """, (user_id,))

    conn.commit()
    conn.close()


def get_stats(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT wins, losses, draws
        FROM users
        WHERE user_id = ?
    """, (user_id,))

    data = cursor.fetchone()
    conn.close()

    return data


# ------------------ MATCHES (PvP / future tournaments) ------------------

def save_match(p1, p2, winner, p1_move, p2_move):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO matches (player1, player2, winner, p1_move, p2_move)
        VALUES (?, ?, ?, ?, ?)
    """, (p1, p2, winner, p1_move, p2_move))

    conn.commit()
    conn.close()


def get_matches(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT player1, player2, winner, p1_move, p2_move
        FROM matches
        WHERE player1 = ? OR player2 = ?
    """, (user_id, user_id))

    data = cursor.fetchall()
    conn.close()

    return data


# ------------------ PvP QUEUE (в памяти) ------------------

pvp_queue = []


def add_to_queue(user_id):
    if user_id not in pvp_queue:
        pvp_queue.append(user_id)


def get_opponent(user_id):
    for uid in pvp_queue:
        if uid != user_id:
            pvp_queue.remove(uid)
            pvp_queue.remove(user_id)
            return uid
    return None