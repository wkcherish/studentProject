from fastapi.encoders import jsonable_encoder
from sqlalchemy import select

from ..common.auth import auth_handler
from ..common.utils import set_attrs
from ..exception.customException import UserNotFoundException, PasswordNotMatchException
from ..model import Session
from ..model.account import AccountLogin, AccountLoginResponse
from ..model.admin import Admin, AdminModel, AdminUpdate


class AdminService:
    @staticmethod
    def login(account: AccountLogin, db_session: Session) -> AccountLoginResponse:
        query = select(Admin).where(Admin.username == account.username)
        exist_admin: Admin = db_session.execute(query).scalars().first()
        if not exist_admin:
            raise UserNotFoundException("用户不存在")
        if not auth_handler.verify_password(account.password, exist_admin.password):
            raise PasswordNotMatchException("身份验证未通过")
        token = auth_handler.encode_token(exist_admin.id)
        account_login_response = AccountLoginResponse(
            id=exist_admin.id,
            username=exist_admin.username,
            name=exist_admin.name,
            role=exist_admin.role,
            token=token,
            avatar=exist_admin.avatar,
            gender=exist_admin.gender,
            phone=exist_admin.phone,
            birthday=exist_admin.birthday
        )
        return account_login_response

    @staticmethod
    def update_by_id(admin: AdminUpdate, db_session: Session):
        exist_admin: Admin = check_admin_exist(admin.id, db_session)
        # 将密码进行加密
        admin.password = auth_handler.get_password_hash(admin.password)
        # 只更新非None的字段
        update_data = jsonable_encoder(admin, exclude_none=True)
        set_attrs(exist_admin, update_data)
        db_session.commit()
        return exist_admin


def check_admin_exist(admin_id: int, db_session: Session):
    query = select(Admin).where(Admin.id == admin_id)
    exist_admin: Admin = db_session.execute(query).scalar()
    if not exist_admin:
        raise UserNotFoundException("管理员不存在")
    return exist_admin