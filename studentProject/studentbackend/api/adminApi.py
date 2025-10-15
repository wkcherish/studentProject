# -*- coding:utf-8 -*-
# Author: Zachary
from studentbackend.api import app
from studentbackend.common.result import Result

@app.get("/")
async def hello():
    return Result.success("hello Fastapi")