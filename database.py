import json
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "careercompass.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL DEFAULT '',
            desired_career TEXT NOT NULL,
            education TEXT NOT NULL,
            experience_level TEXT NOT NULL,
            skills_json TEXT NOT NULL DEFAULT '[]',
            interests TEXT NOT NULL DEFAULT '',
            weekly_hours INTEGER NOT NULL DEFAULT 1,
            learning_style TEXT NOT NULL DEFAULT 'Mixed',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")

def save_profile(profile):
    for field in ("desired_career", "education", "experience_level"):
        if not str(profile.get(field, "")).strip():
            raise ValueError(f"{field} is required.")
    hours = int(profile.get("weekly_hours", 1))
    if not 1 <= hours <= 40:
        raise ValueError("weekly_hours must be between 1 and 40.")
    skills = profile.get("skills", [])
    if not isinstance(skills, list):
        raise ValueError("skills must be a list.")
    with get_connection() as conn:
        cur = conn.execute("""
        INSERT INTO profiles (name,desired_career,education,experience_level,
          skills_json,interests,weekly_hours,learning_style)
        VALUES (?,?,?,?,?,?,?,?)""",
        (str(profile.get("name","")).strip(), profile["desired_career"].strip(),
         profile["education"].strip(), profile["experience_level"].strip(),
         json.dumps(skills), str(profile.get("interests","")).strip(), hours,
         str(profile.get("learning_style","Mixed")).strip()))
        return cur.lastrowid

def get_latest_profile():
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM profiles ORDER BY id DESC LIMIT 1").fetchone()
    if row is None:
        return None
    result = dict(row)
    result["skills"] = json.loads(result.pop("skills_json"))
    return result
