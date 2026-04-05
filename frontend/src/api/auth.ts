import request from './request'
import type { LoginForm, RegisterForm, TokenResponse } from '@/types'

export const authApi = {
  login(data: LoginForm) {
    return request.post<TokenResponse>('/auth/login', data)
  },
  register(data: RegisterForm) {
    return request.post<TokenResponse>('/auth/register', data)
  }
}
