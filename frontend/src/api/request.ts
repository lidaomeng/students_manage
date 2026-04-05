import axios, { type AxiosError } from 'axios'
import { ElMessage } from 'element-plus'
import router from '@/router'

const request = axios.create({
  baseURL: '/api/v1',
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' }
})

// 请求拦截：自动附加 JWT
request.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 响应拦截：统一错误提示
request.interceptors.response.use(
  (response) => response,
  (error: AxiosError<{ detail: unknown }>) => {
    const status = error.response?.status
    const detail = error.response?.data?.detail

    let message = '请求失败，请稍后重试'
    if (typeof detail === 'string') {
      message = detail
    } else if (Array.isArray(detail) && detail.length > 0) {
      // Pydantic 422 错误列表
      message = (detail as { msg: string }[]).map((d) => d.msg).join('；')
    } else if (status === 401) {
      message = '登录已过期，请重新登录'
      localStorage.removeItem('access_token')
      localStorage.removeItem('user_info')
      router.push('/login')
    } else if (status === 403) {
      message = '没有权限执行此操作'
    } else if (status === 404) {
      message = '请求的资源不存在'
    } else if (status === 500) {
      message = '服务器内部错误'
    }

    if (status !== 401) {
      ElMessage.error(message)
    }
    return Promise.reject(error)
  }
)

export default request
