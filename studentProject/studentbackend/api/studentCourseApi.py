from typing import Optional

from fastapi import APIRouter, Depends,Query
from sentry_sdk.session import Session

from studentbackend.api import app
from studentbackend.common.auth import auth_handler
from studentbackend.common.pageHelper import PageHelper
from studentbackend.common.result import ResultModel, Result
from studentbackend.model import get_db_session
from studentbackend.model.studentCourse import StudentCourseCreate, StudentCourseSearch
from studentbackend.service.studentCourseService import StudentCourseService

# 创建路由实例，用于将与学生课程（student_course）相关的所有路由（API端点）组织在一起
student_course_router = APIRouter(prefix='/studentCourse')
# 声明这是一个处理HTTP POST 请求的路由
@student_course_router.post('/add',response_model=ResultModel)
async def add(student_course:StudentCourseCreate,db_session:Session=Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    StudentCourseService.add_student_course(student_course,db_session)
    return Result.success()

# 已选课程界面的展示
@student_course_router.get("/selectPage", response_model=ResultModel)
async def select_page(page: int = Query(1, ge=1, alias="pageNum", description="Page number"),
                      size: int = Query(5, gt=0, le=100, alias="pageSize", description="Page size"),
                      name: Optional[str] = Query(None, description="Student name"),
                      number: Optional[str] = Query(None, description="Student number"),
                      studentId: Optional[int] = Query(None, description="Student id"),
                      db_session: Session = Depends(get_db_session),
                      user_id: str = Depends(auth_handler.auth_required)):
    pageInfo = PageHelper.startPage(page, size)
    student_course_search = StudentCourseSearch(name=name, number=number, studentId=studentId)
    student_list = StudentCourseService.select_page(student_course_search, db_session)
    return Result.success(pageInfo.of(student_list))

# 已选课程删除功能的实现
@student_course_router.delete("/delete/{id}", response_model=ResultModel)
async def delete(id: int, db_session: Session = Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    StudentCourseService.delete_by_id(id, db_session)
    return Result.success()

# 将 student_course_router中定义的所有路由（API端点）添加到主应用 app中
app.include_router(student_course_router)