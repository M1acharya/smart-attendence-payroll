
from functools import wraps
from flask import session, redirect, url_for, flash

def login_user(user):
    session["user"] = {"username": user["username"], "role": user["role"]}

def logout_user():
    session.pop("user", None)

def current_user():
    return session.get("user")

def login_required(role=None):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            user = current_user()
            if not user:
                flash("Please log in first", "error")
                return redirect(url_for("login"))
            if role and user.get("role") != role:
                flash("Unauthorized", "error")
                return redirect(url_for("index"))
            return fn(*args, **kwargs)
        return wrapper
    return decorator
