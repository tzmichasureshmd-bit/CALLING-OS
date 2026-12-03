import sys
sys.stdout.reconfigure(encoding='utf-8')
import logging
logging.disable(logging.CRITICAL)

from dotenv import load_dotenv
load_dotenv()

from app.database import engine
from app.auth.password import hash_password
from sqlalchemy import text

USER_IDS = [
    "tzm_usr_fxsfpts3aszbwzje0g74",   # vaibhavasri@tzmicha.com
    "tzm_usr_z7jts7f118h6vvt364hp",   # k.vaibhavasri@gmail.com
]
NEW_PASSWORD = "Vaibhavasri@612"

new_hash = hash_password(NEW_PASSWORD)

with engine.begin() as conn:
    for uid in USER_IDS:
        conn.execute(
            text("UPDATE users SET password_hash = :h WHERE id = :id"),
            {"h": new_hash, "id": uid}
        )
        row = conn.execute(text("SELECT email FROM users WHERE id = :id"), {"id": uid}).fetchone()
        print(f"  Password reset -> {row[0]}")

print("\nDone. New password: Vaibhavasri@612")
