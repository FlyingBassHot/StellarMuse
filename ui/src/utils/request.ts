import { getToken } from './auth'

// ===== 后端地址，按环境修改 =====
const BASE_URL = 'http://10.125.9.227:8000'

interface RequestOptions {
  url: string
  method?: 'GET' | 'POST' | 'PUT' | 'DELETE'
  data?: any
  header?: Record<string, string>
}

/**
 * 统一请求封装
 * - 自动携带 JWT token
 * - 401 时跳转登录页
 * - 统一错误提示
 */
export function request<T = any>(options: RequestOptions): Promise<T> {
  const token = getToken()
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
  }
  if (token) {
    headers['Authorization'] = `Bearer ${token}`
  }

  uni.showLoading({ title: '加载中...', mask: true })

  return new Promise((resolve, reject) => {
    uni.request({
      url: BASE_URL + options.url,
      method: options.method || 'GET',
      data: options.data,
      header: { ...headers, ...options.header },
      success: (res) => {
        uni.hideLoading()
        const status = res.statusCode
        if (status === 200) {
          resolve(res.data as T)
        } else if (status === 401) {
          uni.removeStorageSync('stellar_muse_token')
          uni.reLaunch({ url: '/pages/login/login' })
          reject(new Error('登录已过期，请重新登录'))
        } else {
          const msg = (res.data as any)?.detail || '请求失败'
          uni.showToast({ title: msg, icon: 'none' })
          reject(new Error(msg))
        }
      },
      fail: (err) => {
        uni.hideLoading()
        uni.showToast({ title: '网络错误，请检查后端是否启动', icon: 'none' })
        reject(err)
      },
    })
  })
}
