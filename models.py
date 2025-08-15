
import sqlite3, os
from datetime import datetime, date
from config import DATABASE_PATH, STANDARD_HOURS

def db_connect():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin','employee'))
        )''')
        cur.execute('''CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            date TEXT NOT NULL,
            clock_in TEXT,
            clock_out TEXT
        )''')
        cur.execute('''CREATE TABLE IF NOT EXISTS leave_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            date TEXT NOT NULL,
            type TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'approved'
        )''')
        # seed users if empty
        cur.execute("SELECT COUNT(*) FROM users")
        if cur.fetchone()[0] == 0:
            cur.execute("INSERT INTO users (username,password,role) VALUES (?,?,?)", ("admin","admin123","admin"))
            cur.execute("INSERT INTO users (username,password,role) VALUES (?,?,?)", ("emp","emp123","employee"))
        conn.commit()

def get_user(username):
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=?", (username,))
        row = cur.fetchone()
        return dict(row) if row else None

def record_clock_in(employee_id, d=None, t=None):
    d = d or date.today().strftime("%Y-%m-%d")
    t = t or datetime.now().strftime("%H:%M")
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, clock_in FROM attendance WHERE employee_id=? AND date=?", (employee_id, d))
        row = cur.fetchone()
        if row and row["clock_in"]:
            return False, "Already clocked in"
        if row:
            cur.execute("UPDATE attendance SET clock_in=? WHERE id=?", (t, row["id"]))
        else:
            cur.execute("INSERT INTO attendance (employee_id, date, clock_in) VALUES (?,?,?)", (employee_id, d, t))
        conn.commit()
    return True, "Clock-in recorded"

def record_clock_out(employee_id, d=None, t=None):
    d = d or date.today().strftime("%Y-%m-%d")
    t = t or datetime.now().strftime("%H:%M")
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, clock_out FROM attendance WHERE employee_id=? AND date=?", (employee_id, d))
        row = cur.fetchone()
        if not row:
            return False, "No clock-in for today"
        if row["clock_out"]:
            return False, "Already clocked out"
        cur.execute("UPDATE attendance SET clock_out=? WHERE id=?", (t, row["id"]))
        conn.commit()
    return True, "Clock-out recorded"

def recent_attendance(employee_id, limit=30):
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM attendance WHERE employee_id=? ORDER BY date DESC LIMIT ?", (employee_id, limit))
        return [dict(r) for r in cur.fetchall()]

def attendance_by_date(d):
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM attendance WHERE date=? ORDER BY employee_id", (d,))
        return [dict(r) for r in cur.fetchall()]

def all_attendance_for_month(month):
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM attendance WHERE date LIKE ? || '%'", (month,))
        return [dict(r) for r in cur.fetchall()]

def create_leave(employee_id, d, type_):
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO leave_requests (employee_id, date, type, status) VALUES (?,?,?,?)",
                    (employee_id, d, type_, "approved"))
        conn.commit()

def all_leave_requests():
    with db_connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM leave_requests ORDER BY date DESC")
        return [dict(r) for r in cur.fetchall()]
