import { request } from '@/utils/request'

// ===== 类型定义 =====

export interface EmotionItem {
  id: number
  content: string
  tag: string | null
  emotion_type: string
  emotion_color: string
  ai_summary: string
  like_count: number
  create_time: string
}

export interface EmotionListResponse {
  items: EmotionItem[]
  total: number
  page: number
  page_size: number
}

export type EmotionCreateResponse = EmotionItem
export type EmotionDetailResponse = EmotionItem

export interface LikeResponse {
  liked: boolean
  like_count: number
}

export interface EmotionStats {
  total_emotions: number
  emotion_distribution: Record<string, number>
  top_emotion: string
}

export interface MyEmotionsResponse extends EmotionListResponse {
  stats: EmotionStats
}

// ===== API 方法 =====

/** 发布情绪 */
export function createEmotion(content: string, tag?: string) {
  return request<EmotionCreateResponse>({
    url: '/api/emotion/create',
    method: 'POST',
    data: { content, tag },
  })
}

/** 广场列表 */
export function getEmotionList(page: number = 1, pageSize: number = 20) {
  return request<EmotionListResponse>({
    url: '/api/emotion/list',
    method: 'GET',
    data: { page, page_size: pageSize },
  })
}

/** 点赞 / 取消 */
export function likeEmotion(emotionId: number) {
  return request<LikeResponse>({
    url: '/api/emotion/like',
    method: 'POST',
    data: { emotion_id: emotionId },
  })
}

/** 情绪详情 */
export function getEmotionDetail(id: number) {
  return request<EmotionDetailResponse>({
    url: `/api/emotion/detail/${id}`,
    method: 'GET',
  })
}

/** 我的情绪 + 统计 */
export function getMyEmotions(page: number = 1, pageSize: number = 20) {
  return request<MyEmotionsResponse>({
    url: '/api/emotion/my',
    method: 'GET',
    data: { page, page_size: pageSize },
  })
}
