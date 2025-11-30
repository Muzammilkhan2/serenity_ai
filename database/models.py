import bcrypt
from database.db import get_db

def register_user(email, password):
    conn = get_db()
    hash_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    try:
        conn.execute("INSERT INTO users (email, password) VALUES (?,?)",
                     (email, hash_pw))
        conn.commit()
        return True
    except:
        return False

def authenticate(email, password):
    conn = get_db()
    cur = conn.execute("SELECT id, password FROM users WHERE email=?", (email,))
    row = cur.fetchone()
    if not row:
        return None
    user_id, stored = row
    if bcrypt.checkpw(password.encode(), stored):
        return user_id
    return None

def log_entry(user_id, msg, sentiment, emotion, score):
    conn = get_db()
    conn.execute(
        "INSERT INTO logs (user_id, message, sentiment, emotion, score) VALUES (?,?,?,?,?)",
        (user_id, msg, sentiment, emotion, score))
    conn.commit()

def get_logs(user_id):
    conn = get_db()
    cur = conn.execute("SELECT message, sentiment, emotion, score, timestamp FROM logs WHERE user_id=?", (user_id,))
    return cur.fetchall()
