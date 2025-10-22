from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped,mapped_column
from studentbackend.model import Base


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


