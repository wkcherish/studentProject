# 创建用于评分的后端API
from typing import Optional

from fastapi import APIRouter, Depends
from fastapi.params import Query

from studentbackend.api import app
from studentbackend.common.auth import auth_handler
from studentbackend.common.pageHelper import PageHelper
from studentbackend.common.result import ResultModel,Result
from studentbackend.model import get_db_session, Session, grade
from studentbackend.model.grade import GradeCreate, GradeSearch, GradeUpdate
from studentbackend.service.gradeService import GradeService

grade_router = APIRouter(prefix='/grade')
@grade_router.post('/add',response_model=ResultModel)
async def add(grade:GradeCreate,db_session:Session=Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    GradeService.add_grade(grade,db_session)
    return Result.success()

# 获取学生成绩信息
@grade_router.get('/selectPage',response_model=ResultModel)
async def select_page(
        page: int = Query(1, ge=1, alias="pageNum", description="Page number"),
        size: int = Query(5, gt=0, le=100, alias="pageSize", description="Page size"),
        studentName:Optional[str]=Query(None, description="Student name"),
        courseName:Optional[str]=Query(None, description="Course name"),
        studentId:Optional[str]=Query(None, description="Student id"),
        db_session: Session = Depends(get_db_session),
        user_id: str = Depends(auth_handler.auth_required)):
    pageInfo=PageHelper.startPage(page,size)
    grade_search:GradeSearch=GradeSearch(studentName=studentName,courseName=courseName,studentId=studentId)
    grade_list=GradeService.select_page(grade_search,db_session)
    return Result.success(pageInfo.of(grade_list))

# 实现学生的反馈功能
@grade_router.put('/update',response_model=ResultModel)
async def update(grade:GradeUpdate,db_session:Session=Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    GradeService.update_by_id(grade,db_session)
    return Result.success()

# 管理员中学生成绩界面中学生成绩删除功能的实现
@grade_router.delete("/delete/{id}",response_model=ResultModel)
async def delete(id:int,db_session:Session=Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    GradeService.delete_by_id(id,db_session)
    return Result.success()

app.include_router(grade_router)
