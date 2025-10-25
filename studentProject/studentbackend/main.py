# -*- coding:utf-8 -*-
# Author: Zachary

from studentbackend.api import app
import uvicorn
from studentbackend.common.constant import HOST, PORT
from studentbackend.common.log import Loggers

if __name__ == '__main__':
    Loggers.init_config()
    uvicorn.run("main:app", host=HOST, port=int(PORT), reload=True,log_config=None)