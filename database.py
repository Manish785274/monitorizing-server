import sqlite3

DB_NAME = "monitorizing.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Activity logs table (pahilе नै थियो)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            staff_name TEXT,
            message TEXT
        )
    """)

    # Naya: Companies table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            contact_email TEXT,
            status TEXT DEFAULT 'active',
            created_at TEXT
        )
    """)

    # Naya: Support tickets table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            subject TEXT,
            description TEXT,
            status TEXT DEFAULT 'open',
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()

# ---------- Logs functions (pahilе नै थियो) ----------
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

# ---------- Companies functions ----------
def add_company(company_name, contact_email, created_at):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO companies (company_name, contact_email, status, created_at) VALUES (?, ?, 'active', ?)",
        (company_name, contact_email, created_at)
    )
    conn.commit()
    conn.close()

def get_all_companies():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, company_name, contact_email, status, created_at FROM companies ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "company_name": row[1],
            "contact_email": row[2],
            "status": row[3],
            "created_at": row[4]
        })
    return result

def update_company_status(company_id, new_status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE companies SET status = ? WHERE id = ?",
        (new_status, company_id)
    )
    conn.commit()
    conn.close()

# ---------- Tickets functions ----------
def create_ticket(company_name, subject, description, created_at):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tickets (company_name, subject, description, status, created_at) VALUES (?, ?, ?, 'open', ?)",
        (company_name, subject, description, created_at)
    )
    conn.commit()
    conn.close()

def get_all_tickets():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, company_name, subject, description, status, created_at FROM tickets ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "company_name": row[1],
            "subject": row[2],
            "description": row[3],
            "status": row[4],
            "created_at": row[5]
        })
    return result

def update_ticket_status(ticket_id, new_status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tickets SET status = ? WHERE id = ?",
        (new_status, ticket_id)
    )
    conn.commit()
    conn.close()