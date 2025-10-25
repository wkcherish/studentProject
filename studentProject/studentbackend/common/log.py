import logging
import os
import sys
import time
from multiprocessing.util import LOGGER_NAME
from types import FrameType
from typing import cast
from loguru import logger
from studentbackend.common.profile import Profile


# 用于实现log日志类
class Logger:
    def __init__(self):
        # 初始化日志存放的文件夹
        log_file_path=Profile.get_logfiles_path()

        # 指定文件的存放位置和命名
        log_name = f"Fast_{time.strftime('%Y-%m-%d', time.localtime()).replace('-', '_')}.log"
        log_path=os.path.join(log_file_path,"Fast_{time:YYYY-MM-DD}.log")
        self.logger=logger
        # 清空所有的自定义设置
        self.logger.remove()

        # 添加控制台的输出格式
        self.logger.add(sys.stdout,
                        # 绿色的标签
                        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> |"
                        # 进程名
                        "{process.name} | "
                        # 线程名
                        "{thread.name}"
                        # 写上模块名和方法名       
                        "<cyan>{module}</cyan>.<cyan>{function}</cyan> |"
                        # 添加行号
                        ":<cyan>{line}</cyan> | "
                        # 等级
                        "<level>{level}</level>: "
                        # 日志的具体信息
                        "<level>{message}</level>",
                        )

        # 把日志写入文件
        self.logger.add(log_path,
                        # 保存时间
                        format="{time:YYYYY-MM-DD HH:mm:ss} - "
                        # 进程名
                        "{process.name} | "
                        "{thread.name} | "
                        "{module}.{function}:{line} - {level} -{message}",
                        # 编码格式
                        encoding="utf-8",
                        # 保留时长，保留7天
                        retention="7 days",
                        # 回溯
                        backtrace=True,
                        # 对于问题展示写详细信息
                        diagnose=True,
                        # 异步写入开关
                        enqueue=True,
                        # 更新周期，每天零点进行更新
                        rotation="00:00:00",
                        )

    # 初始化logger
    def init_config(self):
        # 去识别要接入的web服务
        LOGGER_NAMES={"uvicorn.asgi","uvicorn.access","uvicorn"}

        logging.getLogger().handlers=[InterceptHandler()]
        for logge_name in LOGGER_NAMES:
            logging_logger=logging.getLogger(logge_name)
            logging_logger.handlers=[InterceptHandler()]

    def get_logger(self):
        return self.logger

class InterceptHandler(logging.Handler):
    # 不需要返回结果
    def emit(self, record: logging.LogRecord) -> None:  # pragma: no cover
        # Get corresponding Loguru level if it exists
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = str(record.levelno)

        # Find caller from where originated the logged message
        frame, depth = logging.currentframe(), 2
        while frame.f_code.co_filename == logging.__file__:  # noqa: WPS609
            frame = cast(FrameType, frame.f_back)
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage(),
        )


Loggers = Logger()
log = Loggers.get_logger()
