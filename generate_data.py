
import sqlite3
import random
import base64
import os
from dotenv import load_dotenv

load_dotenv()
DB_PATH = os.getenv("DB_PATH", "dashboard.db")
CLIENTS_COUNT = int(os.getenv("CLIENTS_COUNT", 950))
WEBSITES_COUNT = int(os.getenv("WEBSITES_COUNT", 950))
CLIENT_NAME_LENGTH = int(os.getenv("CLIENT_NAME_LENGTH", 10))
WEBSITE_NAME_LENGTH = int(os.getenv("WEBSITE_NAME_LENGTH", 10))
WEBSITE_STATUS_MIN = int(os.getenv("WEBSITE_STATUS_MIN", 1))
WEBSITE_STATUS_MAX = int(os.getenv("WEBSITE_STATUS_MAX", 3))

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute('''CREATE TABLE IF NOT EXISTS  websites(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL UNIQUE, status INTEGER NOT NULL)''')
cur.execute('''CREATE TABLE IF NOT EXISTS clients(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL)''')

for i in range(CLIENTS_COUNT):
    name = ''
    for f in range(CLIENT_NAME_LENGTH):
        name = name + chr(random.randint(65, 88))
    print(name)
    cur.execute('''INSERT INTO clients(name) VALUES(?)''', (name,))
    conn.commit()

for i in range(WEBSITES_COUNT):
    name = ''
    for f in range(WEBSITE_NAME_LENGTH):
        name = name + chr(random.randint(65, 88))
    status = random.randint(WEBSITE_STATUS_MIN, WEBSITE_STATUS_MAX)
    print(name, status)
    cur.execute('INSERT INTO websites(name, status) VALUES(?, ?)', (name, status,))
    conn.commit()