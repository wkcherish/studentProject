# 实现登录的方法
from fastapi.encoders import jsonable_encoder
from sqlalchemy import select

from studentbackend.common.auth import auth_handler
from studentbackend.common.utils import set_attrs
from studentbackend.exception.customException import UserNotFoundException, PasswordNotMatchException
from studentbackend.model import Session
from studentbackend.model.account import AccountLogin, AccountLoginResponse
from studentbackend.model.student import Student


class  StudentService:
    @staticmethod
    def login(account: AccountLogin, db_session: Session) -> AccountLoginResponse:
        query = select(Student).where(Student.username == account.username)
        exist_student: Student = db_session.execute(query).scalars().first()
        if not exist_student:
            raise UserNotFoundException("用户不存在")
        if not auth_handler.verify_password(account.password, exist_student.password):
            raise PasswordNotMatchException("身份验证未通过")
        account_login_response = AccountLoginResponse()
        set_attrs(account_login_response, jsonable_encoder(exist_student))
        account_login_response.token = auth_handler.encode_token(exist_student.id)
        return account_login_response
