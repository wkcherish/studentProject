# 用于更新对象属性的方法

def set_attrs(obj,data:dict):
    if data:
        for key,value in data.items():
            setattr(obj,key,value)