import {ElMessage} from 'element-plus'
import router from '../router'
import axios from "axios";

const request = axios.create({
    baseURL: import.meta.env.VITE_BASE_URL,
    timeout: 30000  // 后台接口超时时间设置
})

// request 拦截器
// 可以自请求发送前对请求做一些处理
request.interceptors.request.use(config => {
    const user = JSON.parse(localStorage.getItem('student-user'))
    config.headers['Content-Type'] = 'application/json;charset=utf-8';
    if (user) {
        config.headers.Authorization = `Bearer ${user.token}`;
    }

    return config
}, error => {
    return Promise.reject(error)
});

// response 拦截器
// 可以在接口响应后统一处理结果
request.interceptors.response.use(
    response => {
        let res = response.data
        // 如果是返回的文件
        if (response.config.responseType === 'blob') {
            return res
        }
        // 兼容服务端返回的字符串数据
        if (typeof res === 'string') {
            res = res ? JSON.parse(res) : res
        }
        // 当权限验证不通过的时候给出提示
        if (res.code === '401') {
            ElMessage.error(res.msg)
            router.push("/login")
        }
        return res
    },
    error => {
        console.log('err' + error)
        // return Promise.reject(error)
        // 错误更细致的进行展示
        if (error.response) {
            const status = error.response.status
            let message = ''

            switch (status) {
                case 400:
                    message = '请求参数错误'
                    break
                case 401:
                    message = '未授权，请重新登录'
                    router.push("/login")
                    break
                case 403:
                    message = '拒绝访问'
                    break
                case 404:
                    message = '请求资源不存在'
                    break
                case 422:
                    // 处理422错误
                    if (error.response.data?.message) {
                        message = error.response.data.message
                    } else {
                        message = '提交的数据不合法，请检查表单'
                    }
                    break
                case 500:
                    message = '服务器内部错误'
                    break
                default:
                    message = `网络错误 (${status})`
            }

            ElMessage.error(message)
            // 标记错误已处理，防止组件中重复显示
            error.handled=true
        } else if (error.request) {
            ElMessage.error('网络连接异常，请检查网络')
            error.handled=true
        } else {
            ElMessage.error('请求发送失败')
            error.handled=true
        }

        return Promise.reject(error)
    }
)


export default request