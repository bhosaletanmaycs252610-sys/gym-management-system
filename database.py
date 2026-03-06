import sqlite3

conn = sqlite3.connect("gym.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS members (
    name TEXT,
    age INTEGER,
    mobile TEXT,
    plan TEXT,
    bmi REAL
)
""")

cur.execute("INSERT OR IGNORE INTO users VALUES (?,?)", ("Tanmay", "9999"))
cur.execute("INSERT OR IGNORE INTO users VALUES (?,?)", ("user1", "1111"))

conn.commit()
