"""Student Attendance Management System using SQLite."""

import sqlite3
from datetime import date, datetime

DB_NAME = "attendance.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def setup_database():
    with connect_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                usn TEXT PRIMARY KEY,
                name TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usn TEXT NOT NULL,
                attendance_date TEXT NOT NULL,
                status TEXT NOT NULL CHECK(status IN ('Present', 'Absent')),
                UNIQUE(usn, attendance_date),
                FOREIGN KEY(usn) REFERENCES students(usn)
            )
        """)


def add_student():
    usn = input("Enter Student USN: ").strip().upper()
    name = input("Enter Student Full Name: ").strip()
    if not usn or not name:
        print("Error: USN and name cannot be empty.")
        return
    try:
        with connect_db() as db:
            db.execute("INSERT INTO students (usn, name) VALUES (?, ?)", (usn, name))
        print("Student registered successfully!")
    except sqlite3.IntegrityError:
        print("Error: Student with this USN already exists.")


def get_date():
    value = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not value:
        return date.today().isoformat()
    try:
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return None


def mark_attendance():
    usn = input("Enter Student USN: ").strip().upper()
    with connect_db() as db:
        student = db.execute("SELECT name FROM students WHERE usn = ?", (usn,)).fetchone()
    if not student:
        print("Error: Student does not exist.")
        return

    attendance_date = get_date()
    if attendance_date is None:
        return

    print("1. Present")
    print("2. Absent")
    choice = input("Enter attendance choice: ").strip()
    status = {"1": "Present", "2": "Absent"}.get(choice)
    if not status:
        print("Invalid attendance choice. Please enter 1 or 2.")
        return

    try:
        with connect_db() as db:
            db.execute(
                "INSERT INTO attendance (usn, attendance_date, status) VALUES (?, ?, ?)",
                (usn, attendance_date, status),
            )
        print(f"Attendance marked as {status} for {attendance_date}.")
    except sqlite3.IntegrityError:
        print("Error: Attendance has already been recorded for this student on this date.")


def display_student_details():
    with connect_db() as db:
        rows = db.execute("SELECT usn, name FROM students ORDER BY usn").fetchall()
    if not rows:
        print("No students registered.")
        return
    print("\n========== STUDENT DETAILS ==========")
    print(f"{'USN':<15}{'Student Name':<25}")
    print("-" * 40)
    for usn, name in rows:
        print(f"{usn:<15}{name:<25}")


def attendance_rows():
    with connect_db() as db:
        return db.execute("""
            SELECT s.usn, s.name,
                   COUNT(a.id),
                   SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END),
                   SUM(CASE WHEN a.status = 'Absent' THEN 1 ELSE 0 END)
            FROM students s LEFT JOIN attendance a ON s.usn = a.usn
            GROUP BY s.usn, s.name ORDER BY s.usn
        """).fetchall()


def display_attendance_records():
    rows = attendance_rows()
    if not rows:
        print("No students registered.")
        return
    print("\n================ ATTENDANCE RECORDS ================")
    print(f"{'USN':<12}{'Name':<20}{'Total':<10}{'Present':<10}{'Absent':<10}")
    print("-" * 62)
    for usn, name, total, present, absent in rows:
        print(f"{usn:<12}{name:<20}{total:<10}{present or 0:<10}{absent or 0:<10}")


def calculate_attendance_percentage():
    rows = attendance_rows()
    if not rows:
        print("No students registered.")
        return
    print("\n========== ATTENDANCE PERCENTAGE ==========")
    print(f"{'USN':<12}{'Name':<20}{'Percentage':<15}")
    print("-" * 47)
    for usn, name, total, present, _ in rows:
        percentage = ((present or 0) / total * 100) if total else 0.0
        print(f"{usn:<12}{name:<20}{percentage:>8.2f}%")


def display_students_below_75():
    rows = attendance_rows()
    if not rows:
        print("No students registered.")
        return
    print("\n========== STUDENTS BELOW 75% ATTENDANCE ==========")
    found = False
    for usn, name, total, present, _ in rows:
        percentage = ((present or 0) / total * 100) if total else 0.0
        if percentage < 75:
            print(f"{usn:<12}{name:<20}{percentage:>8.2f}%")
            found = True
    if not found:
        print("No students have attendance below 75%.")


def display_daily_attendance():
    attendance_date = get_date()
    if attendance_date is None:
        return
    with connect_db() as db:
        rows = db.execute("""
            SELECT s.usn, s.name, a.status
            FROM students s LEFT JOIN attendance a
              ON s.usn = a.usn AND a.attendance_date = ?
            ORDER BY s.usn
        """, (attendance_date,)).fetchall()
    if not rows:
        print("No students registered.")
        return
    print(f"\n========== ATTENDANCE FOR {attendance_date} ==========")
    for usn, name, status in rows:
        print(f"{usn:<15}{name:<25}{status or 'Not Marked'}")


def display_menu():
    print("\n========================================")
    print(" STUDENT ATTENDANCE MANAGEMENT SYSTEM")
    print("========================================")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. Display Student Details")
    print("4. Display Attendance Records")
    print("5. Calculate Attendance Percentage")
    print("6. Display Students Below 75% Attendance")
    print("7. View Daily Attendance")
    print("8. Exit")
    print("========================================")


def main():
    setup_database()
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            display_student_details()
        elif choice == "4":
            display_attendance_records()
        elif choice == "5":
            calculate_attendance_percentage()
        elif choice == "6":
            display_students_below_75()
        elif choice == "7":
            display_daily_attendance()
        elif choice == "8":
            print("Thank you for using the Attendance Management System!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
