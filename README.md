# Student Platform 🎓

A CLI-based student administration platform built with Python. IntelliJay was built primarily to demonstrate Object-Oriented Programming with class inheritance across multiple files — showing how real backend systems are structured and organised.


## What It Does

- **Account Creation** — Students register with a username, password, and optional email. Input validation enforces strict requirements on both fields.
- **Login System** — Secure login with username or email. Includes a password reset flow using a randomly generated verification code.
- **Student Profile** — Each student has a profile storing their full name, date of birth, class level, rank, parent contact, and phone number.
- **Profile Editing** — Students can update their profile details. Fields left blank during editing retain their existing values.
- **Dashboard** — Displays the student's class, rank, and live session date on login.
- **Date & Time Tracking** — Tracks and displays the current date and session time using a dedicated Tracker module.
- **Error Logging** — Uses Python's `logging` module to log runtime errors to a `.log` file for debugging.


## Tech Stack

- Python 3
- JSON file persistence
- OOP with multi-level class inheritance
- `logging` module for error tracking
- `datetime` module for session tracking
- `random` module for password reset code generation
- `match/case` statements (Python 3.10+)


## Project Structure

```
IntelliJay/
├── Studentacc.py       # Account creation, login, password reset logic
├── Studentmain.py      # Dashboard, profile view and edit logic
├── tracker.py          # Date and time tracking module
├── auth_data.json      # Stores user credentials (auto-created)
├── profile_data.json   # Stores student profile details (auto-created)
└── log_data.log        # Runtime error log (auto-created)
```


## OOP Architecture

This project was built to showcase clean OOP design with inheritance:

```
Acc                  ← Base class (file handling, input validation)
 └── Det_sec         ← Student detail collection
      └── Main_signup ← JSON credential storage
           └── Profile ← Profile data storage

Home                 ← Entry point / main menu
 └── Profile         ← Profile viewer and editor (Studentmain.py)
      └── dashboard  ← Dashboard (inherits profile read logic)
```

Each class has a focused responsibility. Logic is split across three files to keep the codebase modular and clean.


## How To Run

```bash
python3 Studentacc.py
```

1. Select **1** to create a new student account
2. Select **2** to log in
3. Once logged in:
   - **1** → Dashboard (class, rank, session date)
   - **2** → Student profile (view and edit)
   - **4** → Log out
   - **5** → Exit


## What I Learned

- Designing multi-level class inheritance across multiple files
- JSON persistence for user authentication and profile data
- Input validation using list comprehensions and `all()`
- Python's `logging` module for error tracking to a log file
- `filter()` and `lambda` for searching JSON data
- `match/case` for clean menu navigation
- Password reset flow using randomly generated codes
- Modular project structure with cross-file imports


## Author

Miracle DC 🗿  
Self-taught Python developer — Lagos, Nigeria  
Building from the terminal up 😎
