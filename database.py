import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Students.db")

def get_connection():
    conn=sqlite3.connect(DB_PATH)
    return conn
def Create_tables():
    conn=get_connection()
    cursor=conn.cursor()
    
    cursor.execute('''         CREATE TABLE IF NOT EXISTS students (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name    TEXT NOT NULL,
            age     INTEGER,
            grade   TEXT,
            score   REAL,
            subject TEXT,
            email   TEXT
        )
                   ''')
    cursor.execute('''        CREATE TABLE IF NOT EXISTS admins (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL) 
                   ''') 
    cursor.execute('''
                   INSERT OR IGNORE INTO admins(username,password)
                   Values(?,?)''',("Admin","admi123"))
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS Users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            Username TEXT NOT NULL,
            password TEXT NOT NULL,
            Role TEXT NOT NULL default 'student')
                   ''')
    conn.commit()
    conn.close()
    print("DB ready")