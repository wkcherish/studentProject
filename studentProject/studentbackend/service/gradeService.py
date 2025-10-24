from fastapi.encoders import jsonable_encoder
from sqlalchemy import select, and_

from studentbackend.common.utils import set_attrs
from studentbackend.exception.customException import GradeExistException
from studentbackend.model import Session
from studentbackend.model.grade import GradeCreate, Grade


class GradeService:
    @staticmethod
    def add_grade(grade:GradeCreate, db_session:Session):
        query=select(Grade).where(
            and_(Grade.studentId== grade.studentId,
                 Grade.courseId==grade.courseId)
        )
        # 如果存在就说明在成绩表中有内容，就说明已经打过分了，就不需要再打分了
        exist_grade:Grade=db_session.execute(query).scalar()
        if exist_grade:
            raise GradeExistException('课程已打分')
        new_grade=Grade()
        set_attrs(new_grade,jsonable_encoder(grade))
        db_session.add(new_grade)
        db_session.commit()
        return new_grade