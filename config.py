
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "database", "smart_attendance.db")
SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", "dev-secret-change-me")
STANDARD_HOURS = 8.0
OT_RATE = 100.0
UNDER_RATE = -50.0
