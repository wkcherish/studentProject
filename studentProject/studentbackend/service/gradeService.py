from fastapi.encoders import jsonable_encoder
from sqlalchemy import select, and_, asc
from sqlalchemy.orm import query

from studentbackend.common.utils import set_attrs
from studentbackend.exception.customException import GradeExistException, GradeNotExistException
from studentbackend.model import Session
from studentbackend.model.course import Course
from studentbackend.model.grade import GradeCreate, Grade, GradeSearch, GradeUpdate
from studentbackend.model.student import Student


# 实现打分功能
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

    # 实现查询功能
    @staticmethod
    def select_page(grade_search:GradeSearch,db_session:Session):
        query=select(Grade,Student,Course).outerjoin(Grade.student).outerjoin(Grade.course).order_by(asc(Grade.id))
        if grade_search.courseName:
            query=query.where(Course.name.like(f"%{grade_search.courseName}%"))
        if grade_search.studentName:
            query=query.where(Student.name.like(f"%{grade_search.studentName}%"))
        if grade_search.studentId:
            query=query.where(Grade.studentId==grade_search.studentId)
        result=db_session.execute(query).scalars().all()
        return result

    # 实现学生反馈功能
    @staticmethod
    def update_by_id(grade:GradeUpdate,db_session:Session):
        exist_grade:Grade=check_grade_exist(grade.id,db_session)
        set_attrs(exist_grade,jsonable_encoder(grade))
        db_session.commit()
        return exist_grade

    # 实现学生成绩界面的删除功能
    @staticmethod
    def delete_by_id(id:int,db_session:Session):
        exist_grade:Grade=check_grade_exist(id,db_session)
        db_session.delete(exist_grade)
        db_session.commit()
        return exist_grade

# 定义检查当前成绩表是否存在
def check_grade_exist(grade_int:int,db_session:Session):
    query=select(Grade).where(Grade.id==grade_int)
    exist_grade:Grade=db_session.execute(query).scalar()
    if not exist_grade:
        raise GradeNotExistException('成绩记录不存在')
    return exist_grade