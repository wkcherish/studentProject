from fastapi.encoders import jsonable_encoder
from sqlalchemy import desc, select

from ..common.utils import set_attrs
from ..exception.customException import CourseExistException, CourseNotExistException
from ..model import Session
from ..model.course import Course, CourseSearch, CourseCreate


class CourseService:

    @staticmethod
    # 实现查询功能
    def select_page(course_search:CourseSearch,db_session: Session):
        query = select(Course).order_by(desc(Course.id))
        if course_search.name:
            query = query.where(Course.name.like(f'%{course_search.name}%'))
        if course_search.number:
            query = query.where(Course.number.like(f'%{course_search.number}%'))
        if course_search.teacher:
            query = query.where(Course.teacher.like(f'%{course_search.teacher}%'))
        result = db_session.execute(query).scalars().all()
        return result

    # 实现对新增功能的判断
    @staticmethod
    def add_course(course: CourseCreate, db_session: Session):
        query = select(Course).where(Course.name== course.name)
        exist_course:Course = db_session.execute(query).scalars().all()
        if exist_course:
            raise CourseExistException("课程名已存在")
        # 把CourseCreate字段作为字典传给Course
        course=Course(**course.dict())
        db_session.add(course)
        db_session.commit()
        return course

    # 实现编辑功能
    @staticmethod
    def update_by_id(course:Course,db_session: Session):
        query = select(Course).where(Course.id == course.id)
        # 判断存不存在
        exist_course:Course = db_session.execute(query).scalars()
        if not exist_course:
            raise CourseNotExistException('课程不存在')
        set_attrs(exist_course,jsonable_encoder(course))
        db_session.commit()
        return exist_course