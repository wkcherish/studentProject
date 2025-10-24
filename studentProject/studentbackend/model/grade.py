from typing import Optional

from pydantic import BaseModel
from sqlalchemy import Integer, String,Double
from sqlalchemy.orm import Mapped, mapped_column

from studentbackend.model import Base

# 映射数据库表
class Grade(Base):
    __tablename__ = 'grade'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    courseId: Mapped[int] = mapped_column("course_id",Integer,  nullable=False)
    studentId: Mapped[int] = mapped_column("student_id",Integer, nullable=False)
    score: Mapped[float] = mapped_column(Double, nullable=False)
    comment: Mapped[str] = mapped_column(String(255), nullable=False)
    feedback: Mapped[str] = mapped_column(String(255), nullable=False)

class GradeBase(BaseModel):
    courseId: int
    studentId: int
    score:Optional[float]=None
    comment: Optional[str]=None
    feedback: Optional[str]=None

class  GradeCreate(GradeBase):
    pass