# -*- coding:utf-8 -*-
# Author: Zachary
# -*- coding:utf-8 -*-
# Author: Zachary
from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder

from ..api import app
from ..common.Enum import Role
from ..common.auth import auth_handler
from ..common.result import Result, ResultModel
from ..model import Session, get_db_session
from ..model.account import AccountLogin
from ..model.admin import AdminModel, AdminUpdate
from ..service.adminService import AdminService
from ..service.studentService import StudentService

# 创建管理员路由
admin_router = APIRouter(prefix='/admin')

# response_model=ResultModel: 指定响应数据模型（FastAPI 会自动验证和序列化）
# account: AccountLogin: 请求体参数，使用 Pydantic 模型验证
# db_session: Session = Depends(get_db_session): 数据库会话依赖注入
@app.post("/login", response_model=ResultModel)
async def login(account: AccountLogin, db_session: Session = Depends(get_db_session)):
    # 如果当前的角色等于账户的角色进行相应的处理
    if Role.ADMIN.name.__eq__(account.role):
        db_account=AdminService.login(account,db_session)
    elif Role.STUDENT.name.__eq__(account.role):
        db_account=StudentService.login(account,db_session)
    else:
        return Result.error('角色错误')
    # jsonable_encoder(): FastAPI 的序列化工具，将对象转为 JSON 兼容格式
    return Result.success(jsonable_encoder(db_account))

# 实现管理员更新功能
@admin_router.put("/update", response_model=ResultModel)
async def update(admin: AdminUpdate, db_session: Session = Depends(get_db_session), user_id: str = Depends(auth_handler.auth_required)):
    AdminService.update_by_id(admin, db_session)
    return Result.success()

# 注册管理员路由
app.include_router(admin_router)