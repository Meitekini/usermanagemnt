import sqlite3

DB_NAME = "users.db"

def init_db():
	conn = sqlite3.connect(DB_NAME)
	cursor = conn.cursor()
	cursor.execute("""
		CREATE TABLE IF NOT EXISTS users (
			username TEXT PRIMARY KEY
			password TEXT NOT NULL
			email TEXT NOT NULL
			role TEXT NOT NULL
			)

		""")
	conn.commit()
	conn.close()

def add_user(username, password, email, role):
	conn sqlite3.connect(DB_NAME)
	cursor = conn.cursor()
	try:
		cursor.execute("INSERT INTO users VALUES (?, ?, ?, ?)",(username, password, email, role))
		conn.commit()
		return True 
	except sqlite3.IntergrityError:
		return False
	finally:
		conn.close()

def get_user(username):
	conn sqlite3.connect(DB_NAME)
	cursor = conn.cursor()
	cursor.execute("SELECT * FROM users WHERE username = ?", (username))
	row = cursor.fetchone()
	conn.close()
	return row 


def update_user(username, email=None, password=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if email:
        cursor.execute("UPDATE users SET email = ? WHERE username = ?", (email, username))
    if password:
        cursor.execute("UPDATE users SET password = ? WHERE username = ?", (password, username))
    conn.commit()
    conn.close()

def delete_user(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()
    conn.close()

def list_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    conn.close()
    return rows
