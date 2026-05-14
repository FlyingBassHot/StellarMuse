import { request } from '@/utils/request'

export interface LoginResponse {
  token: string
  user: {
    id: number
    nickname: string
    avatar: string
  }
}

/** 微信登录：发送 code 换取 JWT */
export function login(code: string): Promise<LoginResponse> {
  return request<LoginResponse>({
    url: '/api/user/login',
    method: 'POST',
    data: { code },
  })
}
