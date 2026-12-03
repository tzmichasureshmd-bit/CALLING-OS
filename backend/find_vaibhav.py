import os, sys
sys.stdout.reconfigure(encoding='utf-8')
from dotenv import load_dotenv
load_dotenv()

import logging
logging.disable(logging.CRITICAL)

from app.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    # Find tzmicha org
    orgs = conn.execute(text(
        "SELECT id, name, code FROM organizations WHERE name ILIKE '%tzmicha%' OR code ILIKE '%TZM%'"
    )).fetchall()
    print("=== TZMICHA ORGS ===")
    for o in orgs:
        print(f"  id={o[0]}  name={o[1]}  code={o[2]}")

    # Find vaibhav employee
    rows = conn.execute(text(
        "SELECT e.id, e.name, e.email, e.organization_id, u.id, u.email, u.role "
        "FROM employees e LEFT JOIN users u ON u.id = e.user_id "
        "WHERE e.name ILIKE '%vaibhav%'"
    )).fetchall()
    print(f"\n=== VAIBHAV EMPLOYEES ({len(rows)}) ===")
    for r in rows:
        print(f"  emp_id={r[0]}  name={r[1]}  emp_email={r[2]}  org={r[3]}")
        print(f"    user_id={r[4]}  user_email={r[5]}  role={r[6]}")

    # Also search users table directly
    users = conn.execute(text(
        "SELECT id, email, role, organization_id FROM users WHERE email ILIKE '%vaibhav%'"
    )).fetchall()
    print(f"\n=== VAIBHAV USERS ({len(users)}) ===")
    for u in users:
        print(f"  id={u[0]}  email={u[1]}  role={u[2]}  org={u[3]}")
