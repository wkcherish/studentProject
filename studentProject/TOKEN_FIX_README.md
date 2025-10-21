# Token问题修复说明

## 问题描述
用户登录后可以正常获取token，但点击课程信息时会自动跳转回登录页面，同时token消失。

## 问题原因分析
1. **前端拦截器过于敏感**：当后端返回401错误时，前端立即清除token并跳转登录页
2. **Token验证逻辑不完善**：缺少token有效性的预检查
3. **缺少token自动刷新机制**：token过期后没有自动刷新功能
4. **路由守卫逻辑简单**：只检查token存在性，不检查token有效性

## 修复内容

### 1. 优化请求拦截器 (request.js)
- 添加了token有效性检查函数 `isTokenValid()`
- 添加了token即将过期检查函数 `isTokenExpiringSoon()`
- 添加了token自动刷新功能 `refreshToken()`
- 在发送请求前检查token有效性，无效时提前处理
- 当token即将过期时自动刷新token

### 2. 优化响应拦截器 (request.js)
- 添加延迟清除token机制，给用户时间看到错误信息
- 改善错误处理逻辑，提供更详细的错误信息

### 3. 优化路由守卫 (router/index.js)
- 增加JSON解析错误处理
- 检查用户信息完整性（包括token字段）
- 清理无效的用户数据

### 4. 添加调试信息 (Course.vue)
- 在课程页面添加请求日志，便于问题诊断
- 添加错误处理和用户友好的错误提示

### 5. 后端添加token刷新API (adminApi.py)
- 新增 `/refresh-token` 接口
- 支持token自动刷新功能

## 使用说明

### 前端修复
1. token会在过期前30分钟自动刷新
2. 无效token会被及时清理
3. 用户会收到友好的错误提示
4. 路由守卫会检查token完整性

### 后端新增功能
- POST `/refresh-token` - 刷新当前用户的token

## 测试建议
1. 正常登录后访问课程页面，应该能正常显示数据
2. 等待token即将过期时，应该能看到自动刷新的日志
3. 手动清除localStorage中的token，访问需要认证的页面应该跳转到登录页
4. 修改localStorage中的token为无效值，应该能正常处理并跳转登录页

## 注意事项
- 确保后端服务正常运行在 http://localhost:9090
- 确保前端和后端的token格式一致
- 建议在生产环境中调整token过期时间和刷新策略