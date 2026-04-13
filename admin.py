import sqlite3
from database import get_connection
from auth import register_user

def add_student(name,age,grade,score,subject,email):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(" Insert into students(name,age,grade,score,subject,email) values (?,?,?,?,?,?)",(name,age,grade,score,subject,email))
    conn.commit()
    conn.close()
    print(f'{name} Record Sucessfully Inserted')
    register_user(email,"student123",role="student")
    print(f"Login Created. Username:{email} Password: student123")

def view_stude():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(" Select * from students")
    rows=cursor.fetchall()
    conn.close()
    if rows:
        for row in rows:
            print(row)
    else:
        print("no student found")
def view_student(username):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(" Select * from students Where email=?",(username,))
    rows=cursor.fetchall()
    conn.close()
    if rows:
        for row in rows:
            print(row)
    else:
        print("no student found")
def update_student(id,name,age,grade,score,subject,email):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(" update students set name=?,age=?,grade=?,score=?,subject=?,email=? where id=?",(name,age,grade,score,subject,email,id)
    )
    conn.commit()
    conn.close()
    print(f'{name}`s Record updated sucessfully ')
def dele_stude(id):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(" Delete from Students where id=?",(id,))
    conn.commit()
    conn.close()
    print(f'Student id {id} deleted Sucessfully ')
