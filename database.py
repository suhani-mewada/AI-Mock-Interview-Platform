import sqlite3

def get_connection():
    return sqlite3.connect("interview.db")

def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL

    )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interviews(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        question TEXT,

        answer TEXT,

        score INTEGER,

        feedback TEXT,

        FOREIGN KEY(user_id) REFERENCES users(id)

    )
    """)

    conn.commit()
    conn.close()

def save_result(user_id, question, answer, score, feedback):

    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO interviews
    (user_id, question, answer, score, feedback)
    VALUES (?, ?, ?, ?, ?)
    """,
    (user_id, question, answer, score, feedback))

    conn.commit()
    conn.close()

def get_all_results():

    conn = sqlite3.connect("interview.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM interviews
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def get_dashboard_stats():

    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM interviews")
    total_questions = cursor.fetchone()[0]

    total_interviews = total_questions // 5

    cursor.execute("SELECT MAX(score) FROM interviews")
    highest = cursor.fetchone()[0]

    if highest is None:
        highest = 0

    cursor.execute("SELECT AVG(score) FROM interviews")
    avg = cursor.fetchone()[0]

    if avg is None:
        avg = 0

    conn.close()

    return {
        "total_questions": total_questions,
        "total_interviews": total_interviews,
        "highest_score": highest,
        "average_score": round(avg,2)
    }

def get_latest_interview():

    conn = sqlite3.connect("interview.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT question, answer, score, feedback
        FROM interviews
        ORDER BY id DESC
        LIMIT 5
    """)

    rows = cursor.fetchall()

    conn.close()

    rows.reverse()

    return rows


def get_user_results(user_id):

    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM interviews
    WHERE user_id=?
    ORDER BY id DESC
    """, (user_id,))

    data = cursor.fetchall()

    conn.close()

    return data