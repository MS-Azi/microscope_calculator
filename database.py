import sqlite3
import os
from contextlib import closing

DATABASE = 'microscope_calc.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    schema = '''
    CREATE TABLE IF NOT EXISTS calculations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        magnification REAL NOT NULL,
        image_size REAL NOT NULL,
        unit TEXT NOT NULL DEFAULT 'mm',
        actual_size REAL NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    '''
    with closing(get_db()) as db:
        db.cursor().executescript(schema)
        db.commit()

def save_calculation(username: str, magnification: float, image_size: float, unit: str, actual_size: float):
    with closing(get_db()) as db:
        db.execute(
            'INSERT INTO calculations (username, magnification, image_size, unit, actual_size) VALUES (?, ?, ?, ?, ?)',
            (username, magnification, image_size, unit, actual_size)
        )
        db.commit()

def get_all_calculations():
    with closing(get_db()) as db:
        cur = db.execute('SELECT * FROM calculations ORDER BY created_at DESC')
        return cur.fetchall()
