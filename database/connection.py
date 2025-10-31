import sqlite3
from contextlib import contextmanager
import os

class DatabaseManager:
    def __init__(self, db_path='local.db'):
        self.db_path = db_path
        self.ensure_db_exists()

    def ensure_db_exists(self):
        if not os.path.exists(self.db_path):
            self.init_db()

    def init_db(self):
        with self.get_connection() as conn:
            conn.executescript('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    role TEXT DEFAULT 'user'
                );
                -- Add other tables initialization here
            ''')

    @contextmanager
    def get_connection(self):
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            yield conn
        except sqlite3.Error as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            if conn:
                conn.close()