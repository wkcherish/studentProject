# 实现密码的生成与检验
from datetime import datetime, timedelta

import jwt
from fastapi import Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from passlib.context import CryptContext

from ..exception.customException import TokenException

class AuthHandler:
    security=HTTPBearer()
    pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")
    secret="SECRET"

    # 获取加密密码
    def get_password_hash(self,password):
        """
        生成加密密码
        :param password:明文密码
        :return: 加密后的密码
        """
        return self.pwd_context.hash(password)

    def verify_password(self,plain_password,hashed_password):
        """
        验证密码
        :param plain_password:明文密码
        :param hashed_password:加密密码
        :return:密码是否匹配
        """
        return self.pwd_context.verify(plain_password,hashed_password)

    # 进行token的验证
    # 生成token
    def encode_token(self,user_id):
        payload={
            'exp':datetime.utcnow()+timedelta(days=1,minutes=0,seconds=0),
            'iat':datetime.utcnow(),
            'sub':str(user_id)
        }
        token = jwt.encode(payload,self.secret,algorithm="HS256")
        print(f"生成token: user_id={user_id}, token={token}")
        return token

    # 验证token
    def decode_token(self,token):
        try:
            payload=jwt.decode(token,self.secret,algorithms=["HS256"])
            return payload['sub']
        except jwt.ExpiredSignatureError:
            print(f"Token过期: {token}")
            raise TokenException("token过期")
        except jwt.InvalidTokenError as e:
            print(f"无效token: {token}, 错误: {str(e)}")
            raise TokenException("无效token")

    def auth_required(self, auth: HTTPAuthorizationCredentials = Security(HTTPBearer())):
        return self.decode_token(auth.credentials)
auth_handler=AuthHandler()