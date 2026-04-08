# Student Record Management System

A command-line application to manage student records securely,
built with Python and SQLite.

## About the Project

This system allows an admin to store, view, update, and delete
student records through a secure login system. Built as my first
full Python project combining OOP, database management, and
authentication from scratch.

## Features

- Secure login with SHA-256 password hashing
- Role-based access control (admin / student)
- Full CRUD operations on student records
- SQLite database with persistent storage
- Clean modular structure across multiple files

## Tech Stack

- Python 3.12
- SQLite3
- Hashlib (SHA-256 encryption)

## Project Structure

Student_record/
├── database.py → Creates tables and manages DB connection
├── auth.py → Register, login, password hashing
├── admin.py → Add, view, update, delete students
└── main.py → Entry point and menu system

## How to Run

```bash
git clone https://github.com/Muthuvel30/student-record-system.git
cd student-record-system
python main.py
```

## What I Learned

- Building an authentication system from scratch using SHA-256 hashing
- Debugging SQL queries and understanding why small typos
  cause silent failures
- Structuring a project across multiple files with clean imports
- Role-based access control logic

## Author

Muthuvel — Aspiring AI/ML Engineer | London
GitHub: github.com/Muthuvel30
