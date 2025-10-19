from sqlalchemy import desc, select

from ..model import Session
from ..model.course import Course


class CourseService:

    @staticmethod
    # 实现查询功能
    def select_page(db_session: Session):
        query = select(Course).order_by(desc(Course.id))
        result = db_session.execute(query).scalars().all()
        return result