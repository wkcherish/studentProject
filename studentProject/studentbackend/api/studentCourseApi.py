from fastapi import APIRouter, Depends
from sentry_sdk.session import Session

from studentbackend.api import app
from studentbackend.common.result import ResultModel, Result
from studentbackend.model import get_db_session
from studentbackend.model.studentCourse import StudentCourseCreate
from studentbackend.service.studentCourseService import StudentCourseService

# 创建路由实例，用于将与学生课程（student_course）相关的所有路由（API端点）组织在一起
student_course_router = APIRouter(prefix='/studentCourse')
# 声明这是一个处理HTTP POST 请求的路由
@student_course_router.post('/add',response_model=ResultModel)
async def add(student_course:StudentCourseCreate,db_session:Session=Depends(get_db_session)):
    StudentCourseService.add_student_course(student_course,db_session)
    return Result.success()



# 将 student_course_router中定义的所有路由（API端点）添加到主应用 app中
app.include_router(student_course_router)