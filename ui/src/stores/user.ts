import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { getToken, setToken, removeToken, getUser, setUser, removeUser } from '@/utils/auth'
import { login as loginApi } from '@/api/user'

export const useUserStore = defineStore('user', () => {
  const token = ref(getToken())
  const userInfo = ref(getUser())
  const isLogin = computed(() => !!token.value)

  /** 微信登录 */
  async function login(code: string) {
    const res = await loginApi(code)
    token.value = res.token
    userInfo.value = res.user
    setToken(res.token)
    setUser(res.user)
    return res
  }

  /** 退出登录 */
  function logout() {
    token.value = ''
    userInfo.value = null
    removeToken()
    removeUser()
    uni.reLaunch({ url: '/pages/login/login' })
  }

  return { token, userInfo, isLogin, login, logout }
})
