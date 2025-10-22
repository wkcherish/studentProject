# 创建枚举类role用于区别是学生还是管理员
from enum import Enum


class Role(str,Enum):
    ADMIN = '管理员'
    STUDENT = '学生'