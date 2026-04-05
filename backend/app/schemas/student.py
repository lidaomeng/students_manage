from datetime import date, datetime
from typing import Optional, List

from pydantic import BaseModel, field_validator
import re


GENDER_OPTIONS = ("male", "female", "other")
STATUS_OPTIONS = ("active", "graduated", "suspended", "withdrawn")


# ── 创建 / 更新 ───────────────────────────────────────────────────────────────

class StudentCreate(BaseModel):
    student_no: str
    name: str
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    class_name: Optional[str] = None
    major: Optional[str] = None
    grade: Optional[str] = None
    enrollment_date: Optional[date] = None
    status: str = "active"

    @field_validator("student_no")
    @classmethod
    def student_no_valid(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("学号不能为空")
        if len(v) > 30:
            raise ValueError("学号长度不能超过 30 个字符")
        return v

    @field_validator("name")
    @classmethod
    def name_valid(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("姓名不能为空")
        return v

    @field_validator("gender")
    @classmethod
    def gender_valid(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and v not in GENDER_OPTIONS:
            raise ValueError(f"性别须为 {GENDER_OPTIONS} 之一")
        return v

    @field_validator("phone")
    @classmethod
    def phone_valid(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not re.match(r"^\d{11}$", v):
            raise ValueError("手机号须为 11 位数字")
        return v

    @field_validator("status")
    @classmethod
    def status_valid(cls, v: str) -> str:
        if v not in STATUS_OPTIONS:
            raise ValueError(f"状态须为 {STATUS_OPTIONS} 之一")
        return v


class StudentUpdate(BaseModel):
    student_no: Optional[str] = None
    name: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    class_name: Optional[str] = None
    major: Optional[str] = None
    grade: Optional[str] = None
    enrollment_date: Optional[date] = None
    status: Optional[str] = None

    @field_validator("phone")
    @classmethod
    def phone_valid(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not re.match(r"^\d{11}$", v):
            raise ValueError("手机号须为 11 位数字")
        return v

    @field_validator("gender")
    @classmethod
    def gender_valid(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and v not in GENDER_OPTIONS:
            raise ValueError(f"性别须为 {GENDER_OPTIONS} 之一")
        return v

    @field_validator("status")
    @classmethod
    def status_valid(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and v not in STATUS_OPTIONS:
            raise ValueError(f"状态须为 {STATUS_OPTIONS} 之一")
        return v


# ── 响应 ──────────────────────────────────────────────────────────────────────

class StudentOut(BaseModel):
    id: int
    student_no: str
    name: str
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    class_name: Optional[str] = None
    major: Optional[str] = None
    grade: Optional[str] = None
    enrollment_date: Optional[date] = None
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class StudentListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[StudentOut]
