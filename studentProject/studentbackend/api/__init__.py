# 进行fastapi的初始化
# -*- coding:utf-8 -*-
# Author: Zachary
from fastapi import FastAPI

app = FastAPI()

from ..api import adminApi, exceptionHandler