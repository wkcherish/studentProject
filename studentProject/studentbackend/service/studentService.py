# 实现登录的方法
from fastapi.encoders import jsonable_encoder
from sqlalchemy import select

from studentbackend.common.Enum import Role
from studentbackend.common.auth import auth_handler
from studentbackend.common.utils import set_attrs
from studentbackend.exception.customException import UserNotFoundException, PasswordNotMatchException, \
    UserExistException
from studentbackend.model import Session
from studentbackend.model.account import AccountLogin, AccountLoginResponse, AccountRegister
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

    @staticmethod
    # 往student表中添加数据
    def register(account:AccountRegister, db_session: Session)->Student:
        # 注册前需要查账号存不存在
        query=select(Student).where(Student.username==account.username)
        exist_student:Student=db_session.execute(query).scalars().first()
        if exist_student:
            raise UserExistException('账号已经存在')

        # 新建学生类,然后可以用这个给数据库里面新插入一个学生
        new_student=Student()
        # 要将密码变成密文的形式
        account.password=auth_handler.get_password_hash(account.password)
        # 通过set_attrs将new_student进行更新
        set_attrs(new_student,jsonable_encoder(account))
        if new_student.name is None:
            # 如果学生的姓名为空的话,就默认他为学号或用户名
            new_student.name=account.username

        new_student.role=Role.STUDENT.name

        # 实现向数据库的插入
        db_session.add(new_student)
        db_session.commit()
        return new_student