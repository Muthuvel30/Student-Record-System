
from database import Create_tables
import os
from database import get_connection
from auth import login,hash_password,register_user
from admin import add_student,dele_stude,view_stude,update_student,view_student


def admin_menu():
    while True:
        print("\n ----Admin menu----")
        print("1. Add Student ")
        print("2. View All Student ")
        print("3. update Student")
        print("4. Delete Student")
        print("5. Logout")
        
        choice=input("Enter Choice: ")
        if choice=="1":
            name = input("Name: ")
            age = int(input("Age: "))
            grade = input("Grade: ")
            score = float(input("Score: "))
            subject = input("Subject: ")
            email = input("Email: ")
            add_student( name, age, grade, score, subject, email)
        
        elif choice=="2":
            view_stude()
        
        elif choice=="3":
            std_id=int(input("Enter Std Id to Update: "))
            name = input("Name: ")
            age = int(input("Age: "))
            grade = input("Grade: ")
            score = float(input("Score: "))
            subject = input("Subject: ")
            email = input("Email: ")
            update_student(std_id, name, age, grade, score, subject, email)
            
            
        elif choice=="4":
            std_id=int(input("Enter Std Id to Delete: "))
            dele_stude(std_id)
            
        elif choice=="5":
            print("Logged Out.")
            break
        else:
            print("Invaild Choice. Try Again")
            
def studenr_menu(username):
    while True:
        print("\n----Student Menu----")
        print("1. View My Record")
        print("2. Logout")
        
        choice = input("Enter Choice: ")
        
        if choice == "1":
            view_student(username)
        elif choice == "2":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")
            
            

# register_user("student1", "stu123", role="student")
def main():
    Create_tables()
    print("----Student Record----")
    username=input("Username: ")
    password=input("Password: ")
    role=login(username,password)
    if role== "admin":
        print("Welcome Admin")
        admin_menu()
    elif role== "student":
        print("Welcome Student")
        studenr_menu(username)
    else:
        print("Invaild credantials")

main()