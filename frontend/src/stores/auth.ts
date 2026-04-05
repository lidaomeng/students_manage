import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authApi } from '@/api/auth'
import type { UserInfo, LoginForm, RegisterForm } from '@/types'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string>(localStorage.getItem('access_token') ?? '')
  const userInfo = ref<UserInfo | null>(
    JSON.parse(localStorage.getItem('user_info') ?? 'null')
  )

  const isLoggedIn = computed(() => !!token.value)

  async function login(form: LoginForm) {
    const { data } = await authApi.login(form)
    token.value = data.access_token
    userInfo.value = data.user
    localStorage.setItem('access_token', data.access_token)
    localStorage.setItem('user_info', JSON.stringify(data.user))
  }

  async function register(form: RegisterForm) {
    const { data } = await authApi.register(form)
    token.value = data.access_token
    userInfo.value = data.user
    localStorage.setItem('access_token', data.access_token)
    localStorage.setItem('user_info', JSON.stringify(data.user))
  }

  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('user_info')
  }

  return { token, userInfo, isLoggedIn, login, register, logout }
})
