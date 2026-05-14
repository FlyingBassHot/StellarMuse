<template>
  <view class="aa-card" v-if="emotion_type">
    <!-- 情绪类型 + 颜色条 -->
    <view class="aa-header">
      <view class="aa-color-bar" :style="{ backgroundColor: emotion_color || '#888' }"></view>
      <text class="aa-type">{{ emotion_type }}</text>
    </view>
    <!-- AI 总结 -->
    <text class="aa-summary">{{ ai_summary }}</text>
  </view>
</template>

<script setup lang="ts">
defineProps<{
  emotion_type: string
  emotion_color: string
  ai_summary: string
}>()
</script>

<style scoped>
.aa-card {
  margin-top: 24rpx;
  padding: 24rpx;
  background: linear-gradient(135deg, #f5f7fa, #e8ecf1);
  border-radius: 16rpx;
}
.aa-header {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: 16rpx;
}
.aa-color-bar {
  width: 8rpx;
  height: 36rpx;
  border-radius: 4rpx;
}
.aa-type {
  font-size: 30rpx;
  font-weight: 600;
  color: #333;
}
.aa-summary {
  font-size: 26rpx;
  color: #555;
  line-height: 1.6;
}
</style>
