
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()
DB_PATH = os.getenv("DB_PATH", "dashboard.db")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute('''CREATE TABLE IF NOT EXISTS  websites(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL UNIQUE, status INTEGER NOT NULL)''')
cur.execute('''CREATE TABLE IF NOT EXISTS clients(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL)''')
conn.commit()
conn.close()


def get_websites():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''SELECT * FROM websites''')
    websites = cur.fetchall()
    conn.close()

    # Convert tuples to dictionaries
    website_list = []
    for website in websites:
        website_list.append({
            'id': website[0],
            'name': website[1],
            'status': website[2]
        })
    return website_list


def get_website(search_term):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT * FROM websites WHERE UPPER(name) LIKE ?', (f"%{search_term.upper()}%",))
    websites = cur.fetchall()
    conn.close()

    if websites:
        # Convert list of tuples to list of dicts
        website_list = []
        for website in websites:
            website_list.append({
                'id': website[0],
                'name': website[1],
                'status': website[2]
            })
        return website_list, 200
    else:
        return "No matches found", 404


def get_client(search_term):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT * FROM clients WHERE UPPER(name) LIKE ?', (f"%{search_term.upper()}%",))
    clients = cur.fetchall()
    conn.close()

    if clients:
        # Convert list of tuples to list of dicts
        client_list = []
        for client in clients:
            client_list.append({
                'id': client[0],
                'name': client[1]
            })
        return client_list, 200
    else:
        return "No matches found", 404

def get_clients():
    conn=sqlite3.connect('dashboard.db')
    cur=conn.cursor()
    cur.execute('''SELECT * FROM clients''')
    clients = cur.fetchall()
    conn.close()

    # Convert tuples to dictionaries
    clients_list = []
    for client in clients:
        clients_list.append({
            'id': client[0],
            'name': client[1]
        })
    return clients_list
