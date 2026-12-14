
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "intellihire.db"


def update_candidate(candidate_id, candidate_name, total_skills):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE candidates
        SET candidate_name = ?, total_skills = ?
        WHERE id = ?
        """,
        (candidate_name, total_skills, candidate_id)
    )

    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_name TEXT NOT NULL,
            resume_text TEXT NOT NULL,
            total_skills INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_candidate(candidate_name, resume_text, total_skills):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO candidates
        (candidate_name, resume_text, total_skills)
        VALUES (?, ?, ?)
    """, (candidate_name, resume_text, total_skills))

    connection.commit()
    connection.close()


def get_all_candidates():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, candidate_name, total_skills, created_at
        FROM candidates
        ORDER BY id DESC
    """)

    candidates = cursor.fetchall()

    connection.close()

    return candidates
