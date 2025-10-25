# 创建一个工具列
from pathlib import Path


class Profile:
    # 声明一个类属性
    __files_path = None

    @staticmethod
    def get_files_path():
        # 获取项目的路径,下面这个方法是获得当前文件所在的路径，通过parent来获得上一层路径
        project_path = Path(__file__).parent.parent  #获取项目根目录
        file_paths=project_path.joinpath('files')
        # 当前路径不存在
        if not file_paths.exists():
            # parents=True是允许有父级目录
            file_paths.mkdir(parents=True)
        Profile.__files_path = file_paths
        return file_paths


    # 实现自定义日志功能
    @staticmethod
    def get_logfiles_path():
        # 获取项目的路径,下面这个方法是获得当前文件所在的路径，通过parent来获得上一层路径
        project_path = Path(__file__).parent.parent  #获取项目根目录
        file_paths=project_path.joinpath('log_files')
        # 当前路径不存在
        if not file_paths.exists():
            # parents=True是允许有父级目录
            file_paths.mkdir(parents=True)
        Profile.__files_path = file_paths
        return file_paths