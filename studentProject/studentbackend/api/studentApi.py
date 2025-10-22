from fastapi.params import Depends

from studentbackend.api import app
from studentbackend.common.result import ResultModel, Result
from studentbackend.model import Session, get_db_session
from studentbackend.model.account import AccountRegister
from studentbackend.service.studentService import StudentService


@app.post("/register",response_model=ResultModel)
async def register(account:AccountRegister,db_session:Session=Depends(get_db_session)):
    StudentService.register(account,db_session)
    return Result.success()