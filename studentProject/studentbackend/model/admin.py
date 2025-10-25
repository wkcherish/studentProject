# -*- coding:utf-8 -*-
# Author: Zachary
import bcrypt
from typing import Optional
from pydantic import BaseModel, Field
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from ..model import Base


class Admin(Base):
    __tablename__ = "admin"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    username: Mapped[str] = mapped_column(String(255), nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(255), nullable=False)
    gender: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    birthday: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    avatar: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    def password_check(self, password):
        return bcrypt.checkpw(password.encode(), self.password.encode())


class AdminModel(BaseModel):
    username: str
    password: str

class AdminLoginResponse(BaseModel):
    id: int
    name: str
    role: int

class AdminUpdate(BaseModel):
    id: int
    username: str
    password: str = Field(..., min_length=1)
    name: str | None = None
    gender: str | None = None
    phone: str | None = None
    birthday: str | None = None
    avatar: str | None = None