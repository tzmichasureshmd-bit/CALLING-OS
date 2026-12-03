import sys; sys.stdout.reconfigure(encoding='utf-8')
import logging; logging.disable(logging.CRITICAL)
from dotenv import load_dotenv; load_dotenv()
from app.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    rows = conn.execute(text("""
        SELECT e.id, e.name, e.email, e.employee_code, e.status, e.joining_date, e.created_at,
               u.id, u.email, u.role, u.google_id, u.last_login_at, u.created_at
        FROM employees e LEFT JOIN users u ON u.id = e.user_id
        WHERE e.name ILIKE '%vaibhav%'
        ORDER BY e.created_at
    """)).fetchall()
    for r in rows:
        print("--- EMPLOYEE ---")
        print(f"  emp_id       : {r[0]}")
        print(f"  name         : {r[1]}")
        print(f"  emp_email    : {r[2]}")
        print(f"  emp_code     : {r[3]}")
        print(f"  status       : {r[4]}")
        print(f"  joining_date : {r[5]}")
        print(f"  emp_created  : {r[6]}")
        print(f"  user_id      : {r[7]}")
        print(f"  user_email   : {r[8]}")
        print(f"  role         : {r[9]}")
        print(f"  google_id    : {r[10]}")
        print(f"  last_login   : {r[11]}")
        print(f"  user_created : {r[12]}")
        print()

    # also check call counts per employee
    print("--- CALL COUNTS ---")
    calls = conn.execute(text("""
        SELECT e.id, e.name, COUNT(c.id) as calls
        FROM employees e LEFT JOIN calls c ON c.employee_id = e.id
        WHERE e.name ILIKE '%vaibhav%'
        GROUP BY e.id, e.name
    """)).fetchall()
    for c in calls:
        print(f"  {c[1]} ({c[0]}): {c[2]} calls")
