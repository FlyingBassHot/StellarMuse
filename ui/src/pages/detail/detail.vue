<template>
  <view class="detail-page" v-if="item">
    <!-- 正文 -->
    <view class="dt-card">
      <view class="dt-header">
        <view
          class="dt-tag"
          :style="{ backgroundColor: item.emotion_color || '#888' }"
        >
          {{ item.emotion_type || '未分类' }}
        </view>
        <text class="dt-time">{{ formatTime(item.create_time) }}</text>
      </view>
      <view class="dt-content">{{ item.content }}</view>
      <view class="dt-footer">
        <view class="dt-like" @tap="onLike">
          <text class="dt-like-icon">{{ liked ? '❤️' : '🤍' }}</text>
          <text class="dt-like-count">{{ item.like_count || 0 }}</text>
        </view>
      </view>
    </view>

    <!-- AI 分析 -->
    <view class="dt-section">
      <text class="dt-section-title">🤖 AI 情绪分析</text>
      <ai-analysis
        :emotion_type="item.emotion_type"
        :emotion_color="item.emotion_color"
        :ai_summary="item.ai_summary"
      />
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import type { EmotionItem } from '@/api/emotion'
import { getEmotionDetail, likeEmotion } from '@/api/emotion'
import AiAnalysis from '@/components/ai-analysis/ai-analysis.vue'

const item = ref<EmotionItem | null>(null)
const liked = ref(false)

onLoad(async (options: any) => {
  const id = Number(options?.id)
  if (!id) {
    uni.showToast({ title: '参数错误', icon: 'none' })
    uni.navigateBack()
    return
  }
  try {
    item.value = await getEmotionDetail(id)
  } catch (_) {
    uni.navigateBack()
  }
})

function formatTime(time: string): string {
  if (!time) return ''
  const d = new Date(time)
  const now = new Date()
  const diff = now.getTime() - d.getTime()
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return Math.floor(diff / 60000) + '分钟前'
  if (diff < 86400000) return Math.floor(diff / 3600000) + '小时前'
  return (d.getMonth() + 1) + '-' + d.getDate() + ' ' + d.getHours().toString().padStart(2, '0') + ':' + d.getMinutes().toString().padStart(2, '0')
}

async function onLike() {
  if (!item.value) return
  try {
    const res = await likeEmotion(item.value.id)
    liked.value = res.liked
    item.value.like_count = res.like_count
  } catch (_) { /* request 已 toast */ }
}
</script>

<style scoped>
.detail-page {
  min-height: 100vh;
  background: #f5f5f5;
  padding: 24rpx;
}
.dt-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
}
.dt-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16rpx;
}
.dt-tag {
  padding: 4rpx 20rpx;
  border-radius: 20rpx;
  color: #fff;
  font-size: 22rpx;
}
.dt-time {
  font-size: 22rpx;
  color: #999;
}
.dt-content {
  font-size: 32rpx;
  line-height: 1.8;
  color: #333;
  min-height: 120rpx;
}
.dt-footer {
  display: flex;
  justify-content: flex-end;
  margin-top: 24rpx;
  padding-top: 20rpx;
  border-top: 1rpx solid #f0f0f0;
}
.dt-like {
  display: flex;
  align-items: center;
  gap: 8rpx;
}
.dt-like-icon {
  font-size: 36rpx;
}
.dt-like-count {
  font-size: 28rpx;
  color: #999;
}
.dt-section {
  margin-top: 24rpx;
}
.dt-section-title {
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
}
</style>
