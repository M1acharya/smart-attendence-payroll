
from datetime import date
from config import STANDARD_HOURS, OT_RATE, UNDER_RATE

def calc_hours(clock_in, clock_out):
    # expects 'HH:MM' or 'HH:MM:SS'
    if not clock_in or not clock_out:
        return 0.0
    def to_minutes(s):
        parts = s.split(":")
        hh = int(parts[0]); mm = int(parts[1]); ss = int(parts[2]) if len(parts) > 2 else 0
        return hh*60 + mm + ss/60.0
    mins = max(0.0, to_minutes(clock_out) - to_minutes(clock_in))
    return mins / 60.0

def payroll_preview(rows):
    # rows is iterable of dicts with fields: employee_id, date, clock_in, clock_out
    by_emp = {}
    for r in rows:
        emp = r["employee_id"]
        hrs = calc_hours(r.get("clock_in"), r.get("clock_out"))
        if emp not in by_emp:
            by_emp[emp] = {"employee_id": emp, "worked_days": 0, "overtime_hours": 0.0, "undertime_hours": 0.0}
        if hrs > 0:
            by_emp[emp]["worked_days"] += 1
            if hrs > STANDARD_HOURS:
                by_emp[emp]["overtime_hours"] += (hrs - STANDARD_HOURS)
            elif hrs < STANDARD_HOURS:
                by_emp[emp]["undertime_hours"] += (STANDARD_HOURS - hrs)
    # finalize adjustments
    results = []
    for emp, agg in sorted(by_emp.items(), key=lambda kv: kv[0]):
        adj = agg["overtime_hours"] * OT_RATE + agg["undertime_hours"] * UNDER_RATE
        agg["adjustment_total"] = adj
        results.append(agg)
    return results
