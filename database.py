import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'reading_room.db')

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Enable foreign key support in SQLite
cursor.execute('PRAGMA foreign_keys = ON;')

# ──────────────────────────────────────────────
# Table 1: branches (Normalized lookup table)
# Stores branch names separately to avoid redundancy
# Demonstrates: 1NF–3NF Normalization
# ──────────────────────────────────────────────
cursor.execute('''
CREATE TABLE IF NOT EXISTS branches (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT    UNIQUE NOT NULL
)
''')

# ──────────────────────────────────────────────
# Table 2: students (Core entity table)
# Each student is stored ONCE with a unique roll number
# Demonstrates: UNIQUE constraint, NOT NULL, Foreign Key
# ──────────────────────────────────────────────
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_number TEXT    UNIQUE NOT NULL,
    name        TEXT    NOT NULL,
    branch_id   INTEGER NOT NULL,
    year        TEXT    NOT NULL CHECK(year IN ('FE', 'SE', 'TE', 'BE')),
    division    TEXT    NOT NULL CHECK(division IN ('A', 'B', 'C')),
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (branch_id) REFERENCES branches(id)
)
''')

# ──────────────────────────────────────────────
# Table 3: logs (Session / activity table)
# Every check-in creates a new log row
# Demonstrates: Foreign Key, CHECK constraint, Referential Integrity
# ──────────────────────────────────────────────
cursor.execute('''
CREATE TABLE IF NOT EXISTS logs (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id    INTEGER  NOT NULL,
    checkin_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    checkout_time DATETIME,
    status        TEXT     NOT NULL DEFAULT 'Active'
                           CHECK(status IN ('Active', 'CheckedOut')),
    FOREIGN KEY (student_id) REFERENCES students(id)
)
''')

# ──────────────────────────────────────────────
# Pre-populate branches table with college branches
# Uses INSERT OR IGNORE to avoid duplicates on re-runs
# ──────────────────────────────────────────────
default_branches = ['Information Technology', 'CMPN', 'EXTC', 'EXCS']
for branch in default_branches:
    cursor.execute('INSERT OR IGNORE INTO branches (name) VALUES (?)', (branch,))

conn.commit()
conn.close()

print("[OK] Database created successfully with 3 normalized tables!")
print("   -> branches  (lookup table)")
print("   -> students  (entity table with FK to branches)")
print("   -> logs      (session table with FK to students)")