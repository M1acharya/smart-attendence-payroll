
# Smart Attendance Payroll Adjustment System (Flask, SQLite)

A clean, multi-file Flask project with authentication, attendance tracking, leave requests, and a payroll adjustment preview. Ready for VS Code and GitHub.

## 🔑 Demo Accounts
- Admin: `admin` / `admin123`
- Employee: `emp` / `emp123`

## 🚀 Quick Start
1. Open folder in **VS Code**
2. Create & activate a virtual env
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```
3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Run the server
   ```bash
   python app.py
   ```
5. Open the app
   - Employee: http://127.0.0.1:5000/  (after logging in as `emp`)
   - Admin: http://127.0.0.1:5000/admin (after logging in as `admin`)
   - Login page: http://127.0.0.1:5000/login

## 📂 Structure
```
smart-attendance-payroll/
├─ app.py
├─ auth.py
├─ config.py
├─ models.py
├─ payroll.py
├─ requirements.txt
├─ templates/
│  ├─ base.html
│  ├─ login.html
│  ├─ index.html
│  ├─ attendance.html
│  └─ admin.html
├─ static/
│  ├─ style.css
│  └─ script.js
└─ database/
   └─ smart_attendance.db (auto-created)
```

## 🧩 Notes
- Passwords are **plain** for learning — replace with hashed passwords for production (e.g., `werkzeug.security`).
- To deploy, set `FLASK_SECRET_KEY` in the environment.
- Extend `models.py` with proper employee master & role management as needed.
