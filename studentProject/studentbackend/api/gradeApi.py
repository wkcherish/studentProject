# 创建用于评分的后端API
from fastapi import APIRouter, Depends

from studentbackend.api import app
from studentbackend.common.result import ResultModel,Result
from studentbackend.model import get_db_session, Session
from studentbackend.model.grade import GradeCreate
from studentbackend.service.gradeService import GradeService

grade_router = APIRouter(prefix='/grade')
@grade_router.post('/add',response_model=ResultModel)
async def add(grade:GradeCreate,db_session:Session=Depends(get_db_session)):
    GradeService.add_grade(grade,db_session)
    return Result.success()

app.include_router(grade_router)
