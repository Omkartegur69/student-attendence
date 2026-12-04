# Student Attendance Management System

A beginner-friendly, menu-driven Student Attendance Management System written in Python.

## Features

- Register students using unique USNs.
- Prevent duplicate student registration.
- Mark each student's attendance as Present or Absent.
- Display registered student details.
- Display total, present, and absent attendance sessions.
- Calculate attendance percentages (added on the `attendance-report` feature branch).
- Identify students below 75% attendance (added on the `low-attendance-report` feature branch).

## Requirements

- Python 3.8 or later
- No external Python packages required

## Run the application

Open a terminal in the project folder and run:

```bash
python attendance.py
```

On Windows, you can also use:

```bash
py attendance.py
```

## Project structure

```text
student-attendence/
├── attendance.py
└── README.md
```

## Attendance calculation

Attendance percentage is calculated as `(Present Sessions / Total Attendance Sessions) * 100`.
A student with no recorded sessions is displayed as 0.00%.

## Note

The current beginner implementation stores records in memory. Student and attendance data are reset when the application exits.
