/**
 * 本地存储工具 — token 和用户信息的存取
 */
const TOKEN_KEY = 'stellar_muse_token'
const USER_KEY = 'stellar_muse_user'

export function getToken(): string {
  return uni.getStorageSync(TOKEN_KEY) || ''
}

export function setToken(token: string) {
  uni.setStorageSync(TOKEN_KEY, token)
}

export function removeToken() {
  uni.removeStorageSync(TOKEN_KEY)
}

export function getUser(): any {
  return uni.getStorageSync(USER_KEY) || null
}

export function setUser(user: any) {
  uni.setStorageSync(USER_KEY, user)
}

export function removeUser() {
  uni.removeStorageSync(USER_KEY)
}

export function isLoggedIn(): boolean {
  return !!getToken()
}

export function logout() {
  removeToken()
  removeUser()
}
