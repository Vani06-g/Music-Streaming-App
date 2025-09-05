import sqlite3
import json
print("✅ auth.py loaded")

def create_user_table():
    conn = sqlite3.connect('db/users.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT,
            playlists TEXT
        )
    ''')
    conn.commit()

def add_user(username, password):
    conn = sqlite3.connect('db/users.db')
    conn.execute("INSERT INTO users (username, password, playlists) VALUES (?, ?, ?)", 
                 (username, password, json.dumps([])))
    conn.commit()

def login_user(username, password):
    conn = sqlite3.connect('db/users.db')
    cursor = conn.execute("SELECT * FROM users WHERE username=? AND password=?", 
                          (username, password))
    return cursor.fetchone()