
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from config import SECRET_KEY
from models import init_db, get_user, record_clock_in, record_clock_out, recent_attendance, attendance_by_date, all_attendance_for_month, create_leave, all_leave_requests
from payroll import payroll_preview
from auth import login_user, logout_user, current_user, login_required

app = Flask(__name__)
app.secret_key = SECRET_KEY
init_db()

@app.context_processor
def inject_user():
    return {"current_user": current_user()}

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        user = get_user(username)
        if user and user["password"] == password:
            login_user(user)
            flash("Logged in", "success")
            return redirect(url_for("index" if user["role"] == "employee" else "admin"))
        flash("Invalid credentials", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    logout_user()
    flash("Logged out", "success")
    return redirect(url_for("login"))

@app.route("/")
@login_required(role="employee")
def index():
    return render_template("index.html")

@app.route("/employee/attendance", methods=["GET"])
@login_required(role="employee")
def employee_attendance():
    user = current_user()
    logs = recent_attendance(user["username"])
    return render_template("attendance.html", logs=logs)

@app.post("/employee/clock-in")
@login_required(role="employee")
def clock_in():
    user = current_user()
    ok, msg = record_clock_in(user["username"])
    flash(msg, "success" if ok else "error")
    return redirect(url_for("employee_attendance"))

@app.post("/employee/clock-out")
@login_required(role="employee")
def clock_out():
    user = current_user()
    ok, msg = record_clock_out(user["username"])
    flash(msg, "success" if ok else "error")
    return redirect(url_for("employee_attendance"))

@app.post("/employee/leave/request")
@login_required(role="employee")
def leave_request():
    d = request.form.get("date")
    type_ = request.form.get("type")
    create_leave(current_user()["username"], d, type_)
    flash("Leave request submitted (auto-approved)", "success")
    return redirect(url_for("employee_attendance"))

@app.get("/api/payroll/preview")
@login_required(role="admin")
def payroll_preview_api():
    month = request.args.get("month")
    rows = all_attendance_for_month(month) if month else []
    return jsonify({"ok": True, "month": month, "results": payroll_preview(rows)})

@app.route("/admin")
@login_required(role="admin")
def admin():
    return render_template("admin.html")

@app.get("/admin/today")
@login_required(role="admin")
def admin_today():
    from datetime import date
    rows = attendance_by_date(date.today().strftime("%Y-%m-%d"))
    return jsonify({"ok": True, "rows": rows})

@app.get("/admin/leaves")
@login_required(role="admin")
def admin_leaves():
    return jsonify({"ok": True, "rows": all_leave_requests()})

if __name__ == "__main__":
    app.run(debug=True)
