# 学生信息管理系统

一个基于 Vue 3 + FastAPI 的全栈学生信息管理系统，支持管理员和学生两种角色，提供课程管理、选课、成绩管理等功能。

## 项目概述

本项目是一个完整的学生信息管理系统，包含前端和后端两部分：
- **前端**：使用 Vue 3 + Element Plus 构建的现代化单页应用
- **后端**：使用 FastAPI + SQLAlchemy 构建的 RESTful API 服务

## 技术栈

### 前端技术
- **框架**: Vue 3 (Composition API)
- **构建工具**: Vite
- **UI 组件库**: Element Plus
- **路由**: Vue Router
- **HTTP 客户端**: Axios
- **状态管理**: Reactive API

### 后端技术
- **框架**: FastAPI
- **ORM**: SQLAlchemy
- **数据库**: MySQL
- **身份认证**: JWT (JSON Web Token)
- **密码加密**: Bcrypt
- **文件上传**: FastAPI UploadFile

## 项目结构

```
studentProject/
├── studentfontend/          # 前端项目
│   ├── src/
│   │   ├── assets/         # 静态资源
│   │   ├── router/         # 路由配置
│   │   ├── utils/          # 工具函数
│   │   │   └── request.js  # Axios 封装
│   │   ├── views/          # 页面组件
│   │   │   ├── Login.vue   # 登录页面
│   │   │   ├── Register.vue # 注册页面
│   │   │   ├── Manager.vue  # 主布局
│   │   │   └── manager/    # 管理页面
│   │   │       ├── Home.vue        # 首页
│   │   │       ├── Student.vue     # 学生管理
│   │   │       ├── Course.vue      # 课程管理
│   │   │       ├── CourseList.vue  # 学生选课
│   │   │       ├── StudentCourse.vue # 选课记录
│   │   │       ├── Grade.vue       # 成绩管理
│   │   │       └── Person.vue      # 个人资料
│   │   ├── App.vue
│   │   └── main.js
│   └── package.json
│
└── studentbackend/          # 后端项目
    ├── api/                # API 路由
    │   ├── adminApi.py     # 管理员 API
    │   ├── studentApi.py   # 学生 API
    │   ├── courseApi.py    # 课程 API
    │   ├── gradeApi.py     # 成绩 API
    │   ├── fileApi.py      # 文件上传 API
    │   └── studentCourseApi.py # 选课 API
    ├── model/              # 数据模型
    │   ├── admin.py        # 管理员模型
    │   ├── student.py      # 学生模型
    │   ├── course.py       # 课程模型
    │   ├── grade.py        # 成绩模型
    │   └── account.py      # 账户模型
    ├── service/            # 业务逻辑
    │   ├── adminService.py
    │   ├── studentService.py
    │   ├── courseService.py
    │   └── gradeService.py
    ├── common/             # 公共模块
    │   ├── auth.py         # JWT 认证
    │   ├── result.py       # 统一响应格式
    │   ├── constant.py     # 常量配置
    │   └── utils.py        # 工具函数
    ├── exception/          # 异常处理
    └── main.py            # 应用入口

```

## 核心功能实现

### 1. 用户认证系统

#### 1.1 JWT 身份认证
- **实现位置**: `studentbackend/common/auth.py`
- **功能**:
  - 使用 JWT 生成和验证 token
  - 密码使用 bcrypt 加密存储
  - 请求拦截器自动添加 Authorization 头

```python
# 后端 JWT 认证
class AuthHandler:
    def encode_token(self, user_id: int) -> str:
        payload = {
            'exp': datetime.utcnow() + timedelta(days=1),
            'iat': datetime.utcnow(),
            'sub': str(user_id)
        }
        return jwt.encode(payload, SECRET_KEY, algorithm='HS256')
```

```javascript
// 前端请求拦截器
request.interceptors.request.use(config => {
    const user = JSON.parse(localStorage.getItem('student-user'))
    if (user) {
        config.headers.Authorization = `Bearer ${user.token}`;
    }
    return config
})
```

#### 1.2 角色权限控制
- **角色类型**: 管理员(ADMIN)、学生(STUDENT)
- **实现方式**: 
  - 后端通过 JWT token 验证用户身份
  - 前端通过路由守卫控制页面访问权限
  - 界面根据角色动态显示菜单

### 2. 个人资料管理

#### 2.1 头像上传功能
- **实现位置**: `studentfontend/src/views/manager/Person.vue`
- **特点**:
  - 支持两种上传方式：点击加号上传、点击按钮上传
  - 上传前验证：只允许图片格式，大小不超过2MB
  - 上传成功后实时预览
  - 显示文件信息（文件名、大小）

```vue
<!-- 方式1: 点击加号上传 -->
<el-upload 
  class="avatar-upload" 
  action="http://localhost:9090/files/upload" 
  :headers="uploadHeaders"
  :show-file-list="false"
  :on-success="handleImgUploadSuccess">
  <img v-if="data.form.avatar" :src="data.form.avatar" class="avatar">
  <el-icon v-else class="avatar-upload-icon"><Plus/></el-icon>
</el-upload>

<!-- 方式2: 点击按钮上传，显示文件信息 -->
<el-upload 
  action="http://localhost:9090/files/upload"
  :headers="uploadHeaders"
  :file-list="data.fileList"
  list-type="picture">
  <el-button type="primary" plain>点击上传照片</el-button>
</el-upload>
```

#### 2.2 文件存储
- **实现位置**: `studentbackend/api/fileApi.py`
- **存储方式**:
  - 文件名添加时间戳确保唯一性
  - 返回可访问的 URL 地址
  - 支持图片预览和下载

```python
@file_router.post('/upload')
async def upload(file: UploadFile):
    timestamp = int(datetime.now().timestamp())
    unique_filename = f'{timestamp}_{original_filename}'
    # 保存文件
    with open(file_final_path, 'wb') as buffer_file:
        content = await file.read()
        buffer_file.write(content)
    # 返回访问URL
    url = f"http://{HOST}:{PORT}/files/download?filename={unique_filename}"
    return Result.success({"url": url})
```

#### 2.3 右上角头像跳转
- **功能**: 点击右上角头像可直接跳转到个人资料页面
- **实现**: 
  - 添加点击事件监听
  - 使用 Vue Router 进行页面跳转
  - 头像实时显示用户上传的图片

### 3. 学生信息管理

#### 3.1 CRUD 操作
- **查询**: 支持按学号、姓名模糊查询，分页显示
- **新增**: 管理员可添加学生，自动生成加密密码
- **编辑**: 支持修改学生信息和头像
- **删除**: 带确认提示的删除操作

#### 3.2 头像管理
- **实现位置**: `studentfontend/src/views/manager/Student.vue`
- **功能**:
  - 管理员可在编辑学生信息时上传头像
  - 支持加号上传和按钮上传两种方式
  - 上传后显示文件信息
  - 列表中显示学生头像缩略图

### 4. 课程管理

#### 4.1 课程信息管理
- **功能**: 管理员可以创建、编辑、删除课程
- **字段**: 课程名称、课程描述、学分、教师等

#### 4.2 学生选课
- **实现位置**: `studentfontend/src/views/manager/CourseList.vue`
- **功能**:
  - 学生浏览可选课程列表
  - 一键选课/退课
  - 查看已选课程

#### 4.3 选课记录
- **功能**: 显示学生的选课历史
- **权限**: 管理员和学生都可查看

### 5. 成绩管理

#### 5.1 成绩录入
- **权限**: 仅管理员可操作
- **功能**: 为学生的选课记录录入成绩

#### 5.2 成绩查询
- **学生**: 查看自己的成绩
- **管理员**: 查看和管理所有学生成绩

### 6. 数据库设计

#### 6.1 主要数据表

**admin 表** - 管理员信息
```sql
CREATE TABLE admin (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(255) NOT NULL,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    role VARCHAR(255) NOT NULL,
    gender VARCHAR(255),
    phone VARCHAR(255),
    birthday VARCHAR(255),
    avatar VARCHAR(255)
);
```

**student 表** - 学生信息
```sql
CREATE TABLE student (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(255) NOT NULL,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    phone VARCHAR(255),
    gender VARCHAR(255),
    birthday VARCHAR(255),
    avatar VARCHAR(255),
    role VARCHAR(255) NOT NULL
);
```

**course 表** - 课程信息
```sql
CREATE TABLE course (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    teacher VARCHAR(255)
);
```

**student_course 表** - 选课记录
```sql
CREATE TABLE student_course (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    course_id INT,
    FOREIGN KEY (student_id) REFERENCES student(id),
    FOREIGN KEY (course_id) REFERENCES course(id)
);
```

**grade 表** - 成绩信息
```sql
CREATE TABLE grade (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    course_id INT,
    score DECIMAL(5,2),
    FOREIGN KEY (student_id) REFERENCES student(id),
    FOREIGN KEY (course_id) REFERENCES course(id)
);
```

#### 6.2 数据库迁移
- **工具**: SQLAlchemy ORM
- **迁移脚本**: `studentbackend/migrate_admin_table.py`
- **功能**: 自动为 admin 表添加新字段

```python
# 数据库迁移示例
def migrate():
    with engine.connect() as conn:
        columns_to_add = [
            ("gender", "VARCHAR(255)"),
            ("phone", "VARCHAR(255)"),
            ("birthday", "VARCHAR(255)"),
            ("avatar", "VARCHAR(255)")
        ]
        for column_name, column_type in columns_to_add:
            sql = f"ALTER TABLE admin ADD COLUMN {column_name} {column_type}"
            conn.execute(text(sql))
```

## 项目实现过程

### 第一阶段：项目初始化

1. **前端项目搭建**
   - 使用 Vite 创建 Vue 3 项目
   - 安装 Element Plus UI 组件库
   - 配置 Vue Router 路由
   - 封装 Axios 请求工具

2. **后端项目搭建**
   - 创建 FastAPI 应用
   - 配置 SQLAlchemy ORM
   - 设计数据库表结构
   - 实现 JWT 认证机制

### 第二阶段：基础功能开发

1. **用户认证模块**
   - 实现登录/注册功能
   - JWT token 生成和验证
   - 密码加密存储
   - 前端路由守卫

2. **主界面布局**
   - 顶部导航栏（显示用户信息）
   - 左侧菜单栏（根据角色显示）
   - 内容区域（路由视图）

3. **学生管理模块**
   - 学生列表展示（分页）
   - 学生信息 CRUD
   - 模糊查询功能

### 第三阶段：核心功能实现

1. **课程管理模块**
   - 课程信息管理
   - 学生选课功能
   - 选课记录查询

2. **成绩管理模块**
   - 成绩录入
   - 成绩查询
   - 成绩统计

### 第四阶段：个人资料功能

1. **头像上传功能**
   - 实现文件上传 API
   - 前端上传组件开发
   - 支持两种上传方式
   - 文件验证和预览

2. **个人资料管理**
   - 统一的个人资料界面（管理员和学生共用）
   - 信息修改功能
   - 密码修改
   - 头像更新后实时刷新

3. **用户体验优化**
   - 右上角头像点击跳转
   - 上传后显示文件信息
   - 表单验证
   - 错误提示

### 第五阶段：数据库优化

1. **表结构调整**
   - 为 admin 表添加个人信息字段
   - 创建数据库迁移脚本
   - 更新 ORM 模型

2. **数据完整性**
   - 添加外键约束
   - 设置字段可选性
   - 数据验证

### 第六阶段：测试与优化

1. **功能测试**
   - 用户认证流程测试
   - CRUD 操作测试
   - 文件上传测试
   - 权限控制测试

2. **性能优化**
   - 图片大小限制
   - 分页查询优化
   - 请求拦截器优化

3. **用户体验优化**
   - 加载提示
   - 错误处理
   - 界面美化

## 关键技术点

### 1. 前后端分离架构
- 前端使用 Vue 3 构建 SPA
- 后端提供 RESTful API
- 通过 JWT 进行身份认证
- CORS 跨域配置

### 2. 响应式数据管理
```javascript
// 使用 Vue 3 Composition API
const data = reactive({
  form: {},
  tableData: [],
  fileList: []
})
```

### 3. 统一响应格式
```python
# 后端统一响应
class Result:
    @staticmethod
    def success(data=None):
        return {"code": "200", "msg": "操作成功", "data": data}
    
    @staticmethod
    def error(msg):
        return {"code": "500", "msg": msg}
```

### 4. 文件上传处理
- 前端使用 Element Plus Upload 组件
- 后端使用 FastAPI UploadFile
- 文件名唯一性处理
- 文件类型和大小验证

### 5. 数据库操作
```python
# 使用 SQLAlchemy ORM
query = select(Student).where(Student.username == username)
student = db_session.execute(query).scalars().first()
```

## 安装与运行

### 前端

```bash
cd studentfontend
npm install
npm run dev
```

访问: http://localhost:5173

### 后端

```bash
cd studentbackend
pip install -r requirements.txt
python main.py
```

API 地址: http://localhost:9090

### 数据库迁移

```bash
cd studentbackend
python migrate_admin_table.py
```

## 默认账号

### 管理员
- 账号: admin
- 密码: admin

### 学生
- 账号: 202513
- 密码: 123456

## 项目特色

1. **现代化技术栈**: 使用最新的 Vue 3 和 FastAPI 框架
2. **完整的权限控制**: 基于角色的访问控制
3. **优雅的 UI 设计**: 使用 Element Plus 组件库
4. **灵活的文件上传**: 支持多种上传方式
5. **安全的身份认证**: JWT + Bcrypt 加密
6. **清晰的代码结构**: 前后端分离，模块化设计

## 未来优化方向

1. 添加数据导出功能（Excel）
2. 实现消息通知系统
3. 添加数据统计图表
4. 支持批量操作
5. 移动端适配
6. 添加单元测试
7. 性能监控和日志系统

## 开发者

本项目用于学习和演示目的，展示了一个完整的全栈 Web 应用的开发流程。

## 许可证

MIT License
