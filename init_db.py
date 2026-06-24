import sqlite3

conn = sqlite3.connect('alarm.db')
cur = conn.cursor()

# USERS TABLE
cur.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
''')

# GROUPS TABLE
cur.execute('''
CREATE TABLE IF NOT EXISTS groups_table (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    group_name TEXT
)
''')

# ALARMS TABLE
cur.execute('''
CREATE TABLE IF NOT EXISTS alarms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    group_id INTEGER,
    alarm_time TEXT,
    message TEXT
)
''')

# ATTENDANCE TABLE
cur.execute('''
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    group_id INTEGER,
    member_name TEXT,
    status TEXT,
    date TEXT
)
''')

conn.commit()
conn.close()

print("Database created successfully!")
