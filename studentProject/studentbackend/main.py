# -*- coding:utf-8 -*-
# Author: Zachary

from studentbackend.api import app
import uvicorn
from studentbackend.common.constant import HOST, PORT

if __name__ == '__main__':
    uvicorn.run("main:app", host=HOST, port=int(PORT), reload=True)