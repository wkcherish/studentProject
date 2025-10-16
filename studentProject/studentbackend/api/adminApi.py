# -*- coding:utf-8 -*-
# Author: Zachary
# -*- coding:utf-8 -*-
# Author: Zachary
from fastapi import Body, Depends
from fastapi.encoders import jsonable_encoder

from ..api import app
from ..common.result import Result, ResultModel
from ..model import Session, get_db_session
from ..model.admin import AdminModel
from ..service.adminService import AdminService


@app.post("/login", response_model=ResultModel)
async def login(admin: AdminModel = Body(...), db_session: Session = Depends(get_db_session)):
    dbadmin = AdminService.login(admin, db_session)
    return Result.success(jsonable_encoder(dbadmin))