from typing import Optional

from fastapi import APIRouter
from fastapi.params import Depends, Query

from studentbackend.api import app
from studentbackend.common.auth import auth_handler
from studentbackend.common.log import log
from studentbackend.common.pageHelper import PageHelper
from studentbackend.common.result import ResultModel, Result
from studentbackend.model import Session, get_db_session
from studentbackend.model.account import AccountRegister
from studentbackend.model.student import StudentSearch, StudentCreate, StudentUpdate
from studentbackend.service.studentService import StudentService

# 在根路径下进行学生注册
@app.post("/register",response_model=ResultModel)
async def register(account:AccountRegister,db_session:Session=Depends(get_db_session)):
    StudentService.register(account,db_session)
    return Result.success()

# 现在需要新的路由，进行学生的管理
student_router=APIRouter(prefix="/student")

# 学生信息的增删查改
@student_router.get("/selectPage", response_model=ResultModel)
async def select_page(page: int = Query(1, ge=1, alias="pageNum", description="Page number"),
                      size: int = Query(5, gt=0, le=100, alias="pageSize", description="Page size"),
                      username:Optional[str]=Query(None, description="Student username"),
                      name:Optional[str]=Query(None, description="Student name"),
                      db_session: Session = Depends(get_db_session),
                      user_id: str = Depends(auth_handler.auth_required)):
    pageInfo = PageHelper.startPage(page, size)
    student_search=StudentSearch(username=username,name=name)
    student_list = StudentService.select_page(student_search,db_session)
    result = Result.success(pageInfo.of(student_list))
    log.info("调用了-查看学生信息的api")
    return result

# 新增功能api的实现
@student_router.post("/add", response_model=ResultModel)
async def add(student:StudentCreate, db_session: Session = Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    await StudentService.add_student(student, db_session)
    log.success(f"添加了-学生信息:{student.name}")
    return Result.success()

# 实现编辑功能
@student_router.put("/update", response_model=ResultModel)
async def update(student:StudentUpdate,db_session: Session = Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    StudentService.update_by_id(student,db_session)
    return Result.success()

# 实现删除功能
@student_router.delete("/delete/{id}", response_model=ResultModel)
async def delete(id: int, db_session: Session = Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    StudentService.delete_by_id(id, db_session)
    return Result.success()

# 对app进行注册
app.include_router(student_router)