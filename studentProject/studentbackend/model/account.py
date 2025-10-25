# 用于接收前端传过来的账号和密码
from pydantic import BaseModel

# 需要做校验,所以用到pydantic
class AccountLogin(BaseModel):
    username: str
    password: str
    role:str

# 实现做出响应的类
class AccountLoginResponse(BaseModel):
    id: int
    username: str
    name: str
    role: str
    token: str
    avatar: str | None = None
    gender: str | None = None
    phone: str | None = None
    birthday: str | None = None
    
    class Config:
        from_attributes = True

class AccountRegister(BaseModel):
    username: str
    password: str