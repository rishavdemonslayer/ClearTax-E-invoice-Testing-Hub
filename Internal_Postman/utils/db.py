import sqlite3
import bcrypt
import os

DB_PATH = "api_logs.db"

def init_db():
    """Initializes the SQLite database with Users and Requests tables."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    #User Table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        password_hash TEXT NOT NULL
    )''')
    
    #Request Table (Extended with rich metadata for filtering)
    c.execute('''CREATE TABLE IF NOT EXISTS saved_requests (
        req_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        timestamp TEXT,
        region TEXT,
        flow TEXT,
        action TEXT,
        status_code TEXT,
        curl_command TEXT,
        request_details TEXT,
        response_details TEXT,
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )''')
    
    conn.commit()
    conn.close()

def register_user(email, name, password):
    """Hashes the password and inserts a new user into the DB."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    #Salt and Hash for Pass
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    
    try:
        c.execute('INSERT INTO users (email, name, password_hash) VALUES (?, ?, ?)', 
                  (email, name, hashed.decode('utf-8')))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        #triggers if the email is already registered (UNIQUE constraint)
        return False 
    finally:
        conn.close()

def verify_user(email, password):
    """Fetches the user hash and verifies it against the entered password."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute('SELECT user_id, name, password_hash FROM users WHERE email=?', (email,))
    row = c.fetchone()
    conn.close()
    
    if row:
        user_id, name, stored_hash = row
        # Check
        if bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8')):
            return user_id, name
            
    return None, None
