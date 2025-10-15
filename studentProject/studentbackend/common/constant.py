# 用于存放配置常量
from studentbackend.common.config import config

HOST = config.env.get("HOST")
PORT = config.env.get("PORT")