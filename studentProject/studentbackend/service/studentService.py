# 实现登录的方法
from dns.e164 import query
from fastapi.encoders import jsonable_encoder
from sqlalchemy import select, asc

from studentbackend.common.Enum import Role
from studentbackend.common.auth import auth_handler
from studentbackend.common.utils import set_attrs
from studentbackend.exception.customException import UserNotFoundException, PasswordNotMatchException, \
    UserExistException
from studentbackend.model import Session, student
from studentbackend.model.account import AccountLogin, AccountLoginResponse, AccountRegister
from studentbackend.model.student import Student, StudentSearch, StudentCreate, StudentUpdate


class  StudentService:
    @staticmethod
    def login(account: AccountLogin, db_session: Session) -> AccountLoginResponse:
        query = select(Student).where(Student.username == account.username)
        exist_student: Student = db_session.execute(query).scalars().first()
        if not exist_student:
            raise UserNotFoundException("用户不存在")
        if not auth_handler.verify_password(account.password, exist_student.password):
            raise PasswordNotMatchException("身份验证未通过")
        token = auth_handler.encode_token(exist_student.id)
        account_login_response = AccountLoginResponse(
            id=exist_student.id,
            username=exist_student.username,
            name=exist_student.name,
            role=exist_student.role,
            token=token,
            avatar=exist_student.avatar,
            gender=exist_student.gender,
            phone=exist_student.phone,
            birthday=exist_student.birthday
        )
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

    # 模糊查询的实现
    @staticmethod
    def select_page(student_search:StudentSearch,db_session:Session):
        query=select(Student).order_by(asc(Student.id))
        # 如果存在的话做模糊匹配
        if student_search.username:
            query=query.where(Student.username.like(f"%{student_search.username}%"))
        if student_search.name:
            query=query.where(Student.name.like(f"%{student_search.name}%"))

        result=db_session.execute(query).scalars().all()
        return result

    # 新增功能的实现
    @staticmethod
    async def add_student(student:StudentCreate,db_session:Session):
        query = select(Student).where(Student.username== student.username)
        exist_student = db_session.execute(query).scalars().all()
        if exist_student:
            raise UserExistException("账号已存在")
        # 账号不存在的情况
        student.password=auth_handler.get_password_hash(student.password)
        # 把StudentCreate字段作为字典传给Student
        student=Student(**student.dict())
        if student.name is None:
            student.name=student.username
        student.role=Role.STUDENT.name
        db_session.add(student)
        db_session.commit()
        return student

    # 实现编辑功能
    @staticmethod
    def update_by_id(student: StudentUpdate, db_session: Session):
        exist_student: Student = check_student_exist(student.id, db_session)
        # 因为数据库中用户的密码无法反解码回原来的密码，所以编辑时需要将密码进行修改一下
        student.password= auth_handler.get_password_hash(student.password)
        # 只更新非None的字段,exclude_none=True防止None覆盖数据库中的其他值
        update_data = jsonable_encoder(student, exclude_none=True)
        set_attrs(exist_student, update_data)
        db_session.commit()
        return exist_student

    # 实现删除功能
    @staticmethod
    def delete_by_id(id: int, db_session: Session):
        exist_student: Student = check_student_exist(id, db_session)
        db_session.delete(exist_student)
        db_session.commit()
        return exist_student

# 封装查询数据库是否存在要添加课程信息的函数
def check_student_exist(student_id: int, db_session: Session):
    query = select(Student).where(Student.id == student_id)
    exist_student: Student = db_session.execute(query).scalar()
    if not exist_student:
        raise UserNotFoundException("账号不存在")
    return exist_student

