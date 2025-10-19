from sqlalchemy import desc, select

from ..model import Session
from ..model.course import Course, CourseSearch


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