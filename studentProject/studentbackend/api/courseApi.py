from typing import Optional

from fastapi import APIRouter, Query, Depends

from ..api import app
from ..common.pageHelper import PageHelper
from ..common.result import ResultModel, Result
from ..model import Session, get_db_session
from ..model.course import Course, CourseSearch
from ..service.courseService import CourseService

# 课程管理使用course开头
course_router = APIRouter(prefix="/course")

@course_router.get("/selectPage", response_model=ResultModel)
async def select_page(page: int = Query(1, ge=1, alias="pageNum", description="Page number"),
                      size: int = Query(5, gt=0, le=100, alias="pageSize", description="Page size"),
                      name:Optional[str]=Query(None, description="Course name"),
                      number:Optional[str]=Query(None, description="Course number"),
                      teacher:Optional[str]=Query(None, description="Course teacher"),
                      db_session: Session = Depends(get_db_session)):
    pageInfo = PageHelper.startPage(page, size)
    course_search=CourseSearch(name=name,number=number,teacher=teacher)
    course_list = CourseService.select_page(course_search,db_session)
    result = Result.success(pageInfo.of(course_list))
    return result

# 给app进行注册
app.include_router(course_router)