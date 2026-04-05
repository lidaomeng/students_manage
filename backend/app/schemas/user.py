from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, field_validator
import re


# ── 注册 ──────────────────────────────────────────────────────────────────────

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    confirm_password: str

    @field_validator("username")
    @classmethod
    def username_valid(cls, v: str) -> str:
        if not re.match(r"^[a-zA-Z0-9_]{4,20}$", v):
            raise ValueError("用户名须为 4-20 位字母、数字或下划线")
        return v

    @field_validator("password")
    @classmethod
    def password_valid(cls, v: str) -> str:
        if len(v) < 8 or len(v) > 30:
            raise ValueError("密码长度须在 8-30 位之间")
        if not re.search(r"[a-zA-Z]", v) or not re.search(r"\d", v):
            raise ValueError("密码须同时包含字母和数字")
        return v

    @field_validator("confirm_password")
    @classmethod
    def passwords_match(cls, v: str, info) -> str:
        if "password" in info.data and v != info.data["password"]:
            raise ValueError("两次输入的密码不一致")
        return v


# ── 登录 ──────────────────────────────────────────────────────────────────────

class UserLogin(BaseModel):
    username: str   # 支持用户名或邮箱
    password: str


# ── 响应 ──────────────────────────────────────────────────────────────────────

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut
