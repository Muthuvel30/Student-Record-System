import hashlib
import sqlite3
from database import get_connection
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def user_exits(username):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(''' SELECT Username from Users where Username=?
                   ''',(username,))
    result=cursor.fetchone()
    conn.close()
    return result is not None
def register_user(username,password,role):
    if user_exits(username):
        print(f'Username: {username} is already taken.')
        return False
    conn=get_connection()
    cursor=conn.cursor()
    hashed=hash_password(password)
    cursor.execute('''INSERT INTO Users (username, password, Role) VALUES (?, ?, ?)''',
        (username, hashed, role))
    conn.commit()
    conn.close()
    print(f"User '{username}' registered as {role}.")
    return True
def login(username,password):
    hashed=hash_password(password)
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute('''Select Role From Users where username=? and password=?
                   ''',(username,hashed))
    result=cursor.fetchone()
    conn.close()
    if result:
        return result[0]
    else:
        return None

