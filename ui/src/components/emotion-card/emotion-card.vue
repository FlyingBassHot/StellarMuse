<template>
  <view class="ec-card" @tap="goDetail">
    <!-- 头部：情绪标签 + 时间 -->
    <view class="ec-header">
      <view
        class="ec-tag"
        :style="{ backgroundColor: item.emotion_color || '#888888' }"
      >
        {{ item.emotion_type || '未分类' }}
      </view>
      <text class="ec-time">{{ formatTime(item.create_time) }}</text>
    </view>

    <!-- 正文 -->
    <view class="ec-content">{{ item.content }}</view>

    <!-- 底部栏 -->
    <view class="ec-footer">
      <view class="ec-like" @tap.stop="onLike">
        <text class="ec-like-icon">{{ liked ? '❤️' : '🤍' }}</text>
        <text class="ec-like-count">{{ item.like_count || 0 }}</text>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { EmotionItem } from '@/api/emotion'
import { likeEmotion } from '@/api/emotion'

const props = defineProps<{ item: EmotionItem }>()
const emit = defineEmits<{ (e: 'update', item: EmotionItem): void }>()

const liked = ref(false)

function formatTime(time: string): string {
  if (!time) return ''
  const d = new Date(time)
  const now = new Date()
  const diff = now.getTime() - d.getTime()
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return Math.floor(diff / 60000) + '分钟前'
  if (diff < 86400000) return Math.floor(diff / 3600000) + '小时前'
  return (d.getMonth() + 1) + '-' + d.getDate()
}

async function onLike() {
  try {
    const res = await likeEmotion(props.item.id)
    liked.value = res.liked
    emit('update', { ...props.item, like_count: res.like_count })
  } catch (_) { /* request 已 toast */ }
}

function goDetail() {
  uni.navigateTo({ url: '/pages/detail/detail?id=' + props.item.id })
}
</script>

<style scoped>
.ec-card {
  margin: 20rpx;
  padding: 24rpx;
  background: #fff;
  border-radius: 16rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.06);
}
.ec-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16rpx;
}
.ec-tag {
  padding: 4rpx 20rpx;
  border-radius: 20rpx;
  color: #fff;
  font-size: 22rpx;
}
.ec-time {
  font-size: 22rpx;
  color: #999;
}
.ec-content {
  font-size: 28rpx;
  line-height: 1.6;
  color: #333;
  margin-bottom: 16rpx;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.ec-footer {
  display: flex;
  justify-content: flex-end;
}
.ec-like {
  display: flex;
  align-items: center;
  gap: 6rpx;
}
.ec-like-icon {
  font-size: 32rpx;
}
.ec-like-count {
  font-size: 24rpx;
  color: #999;
}
</style>
