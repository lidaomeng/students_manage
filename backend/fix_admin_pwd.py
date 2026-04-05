from passlib.context import CryptContext
from app.database import engine
import sqlalchemy as sa

new_hash = CryptContext(schemes=["bcrypt"]).hash("123456")
print("新哈希:", new_hash)

with engine.connect() as conn:
    conn.execute(
        sa.text("UPDATE students_manage.users SET password_hash=:h WHERE username='admin'"),
        {"h": new_hash},
    )
    conn.commit()
    print("admin 密码已更新为 123456")
