import sqlite3

DB_NAME = "monitorizing.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            staff_name TEXT,
            message TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_log(time, staff_name, message):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO logs (time, staff_name, message) VALUES (?, ?, ?)",
        (time, staff_name, message)
    )
    conn.commit()
    conn.close()

def get_all_logs():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT time, staff_name, message FROM logs ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({"time": row[0], "staff_name": row[1], "message": row[2]})
    return result