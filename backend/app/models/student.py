from sqlalchemy import Column, Integer, String, Date, DateTime, Enum
from sqlalchemy.sql import func

from app.database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_no = Column(String(30), unique=True, nullable=False, index=True)
    name = Column(String(50), nullable=False, index=True)
    gender = Column(Enum("male", "female", "other"), nullable=True)
    birth_date = Column(Date, nullable=True)
    phone = Column(String(20), nullable=True)
    email = Column(String(100), nullable=True)
    address = Column(String(255), nullable=True)
    class_name = Column(String(50), nullable=True, index=True)
    major = Column(String(100), nullable=True, index=True)
    grade = Column(String(20), nullable=True, index=True)
    enrollment_date = Column(Date, nullable=True)
    status = Column(
        Enum("active", "graduated", "suspended", "withdrawn"),
        nullable=False,
        default="active",
        index=True,
    )
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
