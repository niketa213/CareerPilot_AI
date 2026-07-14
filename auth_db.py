import sqlite3
import hashlib
import re
from config import DB_NAME

def get_conn():
    return sqlite3.connect(DB_NAME)

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def valid_email(email: str) -> bool:
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.fullmatch(pattern, email.strip()) is not None

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS resume_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            file_name TEXT,
            ats_score REAL,
            recommended_role TEXT,
            missing_skills TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def register_user(username, email, password):
    username = username.strip()
    email = email.strip().lower()

    if not username or not email or not password:
        return False, "All fields are required"

    if not valid_email(email):
        return False, "Invalid email format"

    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute("SELECT 1 FROM users WHERE username = ? OR email = ?", (username, email))
        if cur.fetchone():
            return False, "Username or email already exists"

        cur.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hash_password(password))
        )
        conn.commit()
        return True, "Registered successfully"
    except sqlite3.IntegrityError:
        return False, "Username or email already exists"
    except sqlite3.Error as e:
        return False, f"Database error: {e}"
    finally:
        conn.close()

def login_user(username, password):
    username = username.strip()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT username FROM users WHERE username = ? AND password = ?",
        (username, hash_password(password))
    )
    row = cur.fetchone()
    conn.close()
    if row:
        return True, row[0]
    return False, None

def save_resume_history(username, file_name, ats_score, recommended_role, missing_skills):
    conn = get_conn()
    cur = conn.cursor()
    try:
        skills_text = ", ".join(missing_skills) if isinstance(missing_skills, (list, tuple)) else str(missing_skills)
        cur.execute("""
            INSERT INTO resume_history (username, file_name, ats_score, recommended_role, missing_skills)
            VALUES (?, ?, ?, ?, ?)
        """, (username, file_name, ats_score, recommended_role, skills_text))
        conn.commit()
        return True
    except sqlite3.Error:
        return False
    finally:
        conn.close()

def fetch_history(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT file_name, ats_score, recommended_role, missing_skills, created_at
        FROM resume_history
        WHERE username = ?
        ORDER BY id DESC
        LIMIT 10
    """, (username,))
    rows = cur.fetchall()
    conn.close()
    return rows