# 用于实现文件上传功能
import mimetypes
from datetime import datetime
from fastapi import APIRouter, UploadFile, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import StreamingResponse
from werkzeug.utils import secure_filename

from studentbackend.api import app
from studentbackend.common.auth import auth_handler
from studentbackend.common.constant import HOST, PORT
from studentbackend.common.profile import Profile
from studentbackend.common.result import ResultModel, Result
from studentbackend.exception.customException import FileNotFoundException

# 创建上传文件的路由
file_router = APIRouter(prefix='/files')

# 实现上传upload
@file_router.post('/upload',response_model=ResultModel)
async def upload(file:UploadFile, user_id: str = Depends(auth_handler.auth_required)):
    original_filename = secure_filename(file.filename)
    # 标识当前上传的文件是唯一的，避免上传文件出现重复问题
    timestamp=int(datetime.now().timestamp())
    # 文件名
    unique_filename = f'{timestamp}_{original_filename}'
    # 保存路径
    file_save_path = Profile.get_files_path()

    # 创建保存文件的完整路径
    file_final_path=file_save_path.joinpath(unique_filename)

    # 将文件保存到指定位置
    with open(file_final_path,'wb') as buffer_file:
        # 文件的内容通过read来进行获取
        content = await file.read()
        # 向文件写入内容
        buffer_file.write(content)

    # 构建文件访问的URL地址
    url=f"http://{HOST}:{PORT}/files/download?filename={unique_filename}"
    return Result.success(jsonable_encoder({"url":url}))

# 实现下载download,get的时候可以不需要响应
@file_router.get('/download')
async def download(filename:str):
    file_save_path = Profile.get_files_path()
    file_path=file_save_path.joinpath(filename)

    if not file_path.exists():
        raise FileNotFoundException("文件不存在")
    # 文件存在就触发下载文件
    # return FileResponse(file_path,media_type='image/png',filename=filename)

    mime_type,_= mimetypes.guess_type(file_path)

    # 创建一个StreamingResponse,以便流式传输大文件,同时设置正确的NIME类型
    response= StreamingResponse(
        open(file_path,'rb'),
        media_type=mime_type,
    )
    # 不设置Content-Disposition避免浏览器触发下载
    return response
app.include_router(file_router)