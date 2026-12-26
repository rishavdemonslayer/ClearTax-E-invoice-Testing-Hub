import os
import sqlite3
import bcrypt
import streamlit as st

SQLITE_PATH = "api_logs.db"


def _database_url():
    try:
        url = st.secrets.get("DATABASE_URL")
    except Exception:
        url = None
    return url or os.environ.get("DATABASE_URL")


def _use_postgres():
    return bool(_database_url())


def _connect():
    if _use_postgres():
        import psycopg2
        return psycopg2.connect(_database_url(), connect_timeout=15)
    return sqlite3.connect(SQLITE_PATH)


def _sql(query):
    # sqlite uses ? placeholders, postgres uses %s
    return query.replace("?", "%s") if _use_postgres() else query


def init_db():
    """Creates the users table if it does not exist."""
    if _use_postgres():
        users_ddl = '''CREATE TABLE IF NOT EXISTS users (
            user_id SERIAL PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )'''
    else:
        users_ddl = '''CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )'''

    conn = _connect()
    try:
        c = conn.cursor()
        c.execute(users_ddl)
        conn.commit()
    finally:
        conn.close()


def register_user(email, name, password):
    """Hashes the password and inserts a new user into the DB."""
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    email = email.strip().lower()

    conn = _connect()
    try:
        c = conn.cursor()
        c.execute(_sql('INSERT INTO users (email, name, password_hash) VALUES (?, ?, ?)'),
                  (email, name, hashed))
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        # duplicate email (UNIQUE constraint) in either database
        if isinstance(e, sqlite3.IntegrityError) or getattr(e, "pgcode", None) == "23505":
            return False
        raise
    finally:
        conn.close()


def verify_user(email, password):
    """Fetches the user hash and verifies it against the entered password."""
    conn = _connect()
    try:
        c = conn.cursor()
        c.execute(_sql('SELECT user_id, name, password_hash FROM users WHERE lower(email)=?'),
                  (email.strip().lower(),))
        row = c.fetchone()
    finally:
        conn.close()

    if row:
        user_id, name, stored_hash = row
        if bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8')):
            return user_id, name
    return None, None
