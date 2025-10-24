from pydantic import BaseModel
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped
from sqlalchemy.testing.schema import mapped_column

from studentbackend.model import Base


# 定义了一个名为 StudentCourse的 SQLAlchemy ORM 模型类，用于映射数据库中的 student_course表
class StudentCourse(Base):
    # 明确指定该模型映射到数据库中的student_course表
    __tablename__ = 'student_course'
    id:Mapped[int] = mapped_column(Integer, primary_key=True,nullable=False)
    name:Mapped[str] = mapped_column(String(255),nullable=False)
    number:Mapped[str] = mapped_column(String(255),nullable=False)
    studentId:Mapped[int] = mapped_column("student_id",Integer,nullable=False)
    courseId:Mapped[int] = mapped_column("course_id",Integer,nullable=False)

# 创建一个基类
class StudentCourseBase(BaseModel):
    name:str
    number:str
    studentId:int
    courseId:int

class StudentCourseCreate(StudentCourseBase):
    pass