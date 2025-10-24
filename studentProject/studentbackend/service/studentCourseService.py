from fastapi.encoders import jsonable_encoder
from sqlalchemy import and_, select

from studentbackend.common.utils import set_attrs
from studentbackend.exception.customException import StudentCourseExistException
from studentbackend.model import Session
from studentbackend.model.studentCourse import StudentCourseCreate, StudentCourse


class StudentCourseService:

    @staticmethod
    def add_student_course(student_course:StudentCourseCreate,db_session:Session):
        query =select(StudentCourse).where(
            # 进行与操作
            and_(StudentCourse.studentId==student_course.studentId,
                 StudentCourse.courseId==student_course.courseId))
        exist_student_course:StudentCourse = db_session.execute(query).scalar()
        if exist_student_course:
            raise StudentCourseExistException('课程已选过')
        new_student_course = StudentCourse()
        set_attrs(new_student_course, jsonable_encoder(student_course))
        db_session.add(new_student_course)
        db_session.commit()
        return new_student_course