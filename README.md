# Student Attendance Management System

A menu-driven Student Attendance Management System built with Python and SQLite.

## Features

- Register students using unique USNs.
- Prevent duplicate student registration.
- Mark students Present or Absent for a selected date.
- Prevent duplicate attendance entries for the same student on the same date.
- Display registered student details.
- View daily attendance, including students whose attendance is not yet marked.
- Display total, present, and absent sessions.
- Calculate attendance percentages.
- Identify students below 75% attendance.
- Store data permanently in a local SQLite database.

## Requirements

- Python 3.8 or later
- No external Python packages required (SQLite is included with Python).

## Run the application

Open a terminal in the project folder and run:

```bash
python attendance.py
```

On Windows, you can also use:

```bash
py attendance.py
```

The application automatically creates an `attendance.db` database file the first time it runs. Student and attendance records remain saved after the program exits.

## Attendance calculation

Attendance percentage = (Present Sessions / Total Recorded Sessions) * 100.

A student with no recorded sessions is displayed as 0.00%.

## Project structure

```text
student-attendence/
├── attendance.py
├── attendance.db   # created automatically when the program runs
└── README.md
```
