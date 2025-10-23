from dataclasses import field
from typing import Optional

from pydantic import BaseModel, Field
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped,mapped_column
from studentbackend.model import Base

# 数据库模型
class Student(Base):
    # 映射数据库中的表的信息
    __tablename__ = 'student'
    id:Mapped[int]=mapped_column(Integer,primary_key=True,nullable=False)
    username:Mapped[str]=mapped_column(String(255),nullable=False)
    password:Mapped[str]=mapped_column(String(255),nullable=False)
    name:Mapped[str]=mapped_column(String(255),nullable=False)
    phone:Mapped[str]=mapped_column(String(255),nullable=False)
    gender:Mapped[str]=mapped_column(String(255),nullable=False)
    birthday:Mapped[str]=mapped_column(String(255),nullable=False)
    avatar:Mapped[str]=mapped_column(String(255),nullable=False)
    role:Mapped[str]=mapped_column(String(255),nullable=False)

# API数据模型
class StudentBase(BaseModel):
    username:str
    # 设置密码的最小长度,让密码必须是有值的
    # ...表示必填项，不能为空，等价为Field(reuired=True)
    password:str=Field(...,min_length=1)
    # name和role都使用可选项，可以是字符串或None
    name:Optional[str]=None
    role:Optional[str]=None

class StudentSearch(BaseModel):
    # 进行数据校验
    username:str | None
    name:str | None

class StudentCreate(StudentBase):
    phone:Optional[str]=None
    gender:Optional[str]=None
    # Field(None)表示可选字段，默认值为None
    # Field("default=")可选字段，有自定义默认值    简写形式直接写自定义的值就行，不用写default就可以
    # Field(...)必选字段，无默认值
    birthday:Optional[str]=Field(None)
    avatar:Optional[str]=Field(None)

class StudentUpdate(StudentBase):
    id:int
    phone:Optional[str]=None
    gender:Optional[str]=None
    birthday:Optional[str]=Field(None)
    avatar:Optional[str]=Field(None)

