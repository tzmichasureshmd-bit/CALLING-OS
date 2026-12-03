import sys; sys.stdout.reconfigure(encoding='utf-8')
import logging; logging.disable(logging.CRITICAL)
from dotenv import load_dotenv; load_dotenv()
from app.database import engine
from sqlalchemy import text

KEEP_EMP   = "tzm_emp_zvfxv75g9dbd40me7gfn"   # Kanduri vaibhava sri  | vaibhavasri@tzmicha.com | 1930 calls
KEEP_USER  = "tzm_usr_fxsfpts3aszbwzje0g74"   # user for above

DEL_EMP    = "tzm_emp_8d8hk25gbxxzm614jppa"   # K Vaibhavasri | k.vaibhavasri@gmail.com | 0 calls
DEL_USER   = "tzm_usr_z7jts7f118h6vvt364hp"   # user for above

with engine.begin() as conn:
    # 1. Restore the real employee — set status active
    conn.execute(text("UPDATE employees SET status = 'active' WHERE id = :id"), {"id": KEEP_EMP})
    print("Restored employee: vaibhavasri@tzmicha.com -> active")

    # 2. Activate the real user account
    conn.execute(text("UPDATE users SET status = 'active' WHERE id = :id"), {"id": KEEP_USER})
    print("Activated user: vaibhavasri@tzmicha.com -> active")

    # 3. Delete the duplicate employee (0 calls, gmail)
    conn.execute(text("DELETE FROM employees WHERE id = :id"), {"id": DEL_EMP})
    print("Deleted duplicate employee: K Vaibhavasri (k.vaibhavasri@gmail.com)")

    # 4. Delete the duplicate user
    conn.execute(text("DELETE FROM users WHERE id = :id"), {"id": DEL_USER})
    print("Deleted duplicate user: k.vaibhavasri@gmail.com")

    # 5. Verify final state
    row = conn.execute(text("""
        SELECT e.name, e.email, e.employee_code, e.status, u.email, u.status, u.role
        FROM employees e JOIN users u ON u.id = e.user_id
        WHERE e.id = :id
    """), {"id": KEEP_EMP}).fetchone()
    print()
    print("=== FINAL STATE ===")
    print(f"  Employee : {row[0]} ({row[1]}) | code={row[2]} | status={row[3]}")
    print(f"  User     : {row[4]} | status={row[5]} | role={row[6]}")
    print()
    print("Done. vaibhavasri@tzmicha.com is now the single active account.")
    print("Password: Vaibhavasri@612")
