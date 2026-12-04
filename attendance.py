# Student Attendance Management System
# Project: StudentAttendance

students = {}


def add_student():
    """Register a new student."""
    usn = input("Enter Student USN: ").strip()
    if not usn:
        print("Error: USN cannot be empty.")
        return
    if usn in students:
        print("Error: Student with this USN already exists.")
        return

    name = input("Enter Student Full Name: ").strip()
    if not name:
        print("Error: Student name cannot be empty.")
        return

    students[usn] = {"name": name, "attendance": []}
    print("Student registered successfully!")


def mark_attendance():
    """Record one attendance session for a student."""
    usn = input("Enter Student USN: ").strip()
    if usn not in students:
        print("Error: Student does not exist.")
        return

    print("1. Present")
    print("2. Absent")
    choice = input("Enter attendance choice: ").strip()

    if choice == "1":
        students[usn]["attendance"].append(True)
        print("Attendance marked as Present.")
    elif choice == "2":
        students[usn]["attendance"].append(False)
        print("Attendance marked as Absent.")
    else:
        print("Invalid attendance choice. Please enter 1 or 2.")


def display_student_details():
    """Display all registered students."""
    if not students:
        print("No students registered.")
        return

    print("\n========== STUDENT DETAILS ==========")
    print(f"{'USN':<15}{'Student Name':<25}")
    print("-" * 40)
    for usn, details in students.items():
        print(f"{usn:<15}{details['name']:<25}")


def display_attendance_records():
    """Display attendance totals for every student."""
    if not students:
        print("No students registered.")
        return

    print("\n================ ATTENDANCE RECORDS ================")
    print(f"{'USN':<12}{'Name':<20}{'Total Sessions':<18}{'Present':<12}{'Absent':<12}")
    print("-" * 74)

    for usn, details in students.items():
        attendance = details["attendance"]
        total_sessions = len(attendance)
        present = attendance.count(True)
        absent = attendance.count(False)
        print(
            f"{usn:<12}{details['name']:<20}"
            f"{total_sessions:<18}{present:<12}{absent:<12}"
        )


def calculate_attendance_percentage():
    """Display each student's attendance percentage."""
    if not students:
        print("No students registered.")
        return

    print()\n    print("========== ATTENDANCE PERCENTAGE ==========")
    print(f"{'USN':<12}{'Name':<20}{'Percentage':<15}")
    print("-" * 47)
    for usn, details in students.items():
        attendance = details["attendance"]
        total = len(attendance)
        present = attendance.count(True)
        percentage = (present / total * 100) if total else 0.0
        print(f"{usn:<12}{details['name']:<20}{percentage:>8.2f}%")


def display_students_below_75():
    """Display students whose attendance is strictly below 75%."""
    if not students:
        print("No students registered.")
        return

    print()
    print("========== STUDENTS BELOW 75% ATTENDANCE ==========")
    print(f"{'USN':<12}{'Name':<20}{'Percentage':<15}")
    print("-" * 47)

    found = False
    for usn, details in students.items():
        attendance = details["attendance"]
        total = len(attendance)
        present = attendance.count(True)
        percentage = (present / total * 100) if total else 0.0
        if percentage < 75:
            print(f"{usn:<12}{details['name']:<20}{percentage:>8.2f}%")
            found = True

    if not found:
        print("No students have attendance below 75%.")


def display_menu():
    """Display the application menu."""
    print("\n========================================")
    print(" STUDENT ATTENDANCE MANAGEMENT SYSTEM")
    print("========================================")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. Display Student Details")
    print("4. Display Attendance Records")
    print("5. Calculate Attendance Percentage")\n    print("6. Display Students Below 75% Attendance")\n    print("7. Exit")
    print("========================================")


def main():
    """Run the menu-driven application."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()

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
            print("Thank you for using the Attendance Management System!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
