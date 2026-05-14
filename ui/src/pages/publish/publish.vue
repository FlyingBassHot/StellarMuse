<template>
  <view class="pub-page">
    <!-- 输入区域 -->
    <view class="pub-card">
      <textarea
        class="pub-input"
        v-model="content"
        placeholder="此刻你的心情如何？写下你的感受..."
        placeholder-style="color:#bbb"
        :maxlength="500"
        :auto-height="true"
      />
      <text class="pub-count">{{ content.length }}/500</text>
    </view>

    <!-- 标签选择 -->
    <view class="pub-section">
      <emotion-tag v-model="tag" label="选择心情标签（可选）" />
    </view>

    <!-- 发布按钮 -->
    <button class="pub-btn" :loading="loading" :disabled="!content.trim()" @tap="onPublish">
      发布情绪
    </button>

    <!-- AI 分析结果 -->
    <view class="pub-result" v-if="result">
      <text class="pub-result-title">🤖 AI 分析结果</text>
      <ai-analysis
        :emotion_type="result.emotion_type"
        :emotion_color="result.emotion_color"
        :ai_summary="result.ai_summary"
      />
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { EmotionItem } from '@/api/emotion'
import { createEmotion } from '@/api/emotion'
import EmotionTag from '@/components/emotion-tag/emotion-tag.vue'
import AiAnalysis from '@/components/ai-analysis/ai-analysis.vue'

const content = ref('')
const tag = ref('')
const loading = ref(false)
const result = ref<EmotionItem | null>(null)

async function onPublish() {
  if (!content.value.trim()) return
  loading.value = true
  result.value = null
  try {
    const res = await createEmotion(content.value.trim(), tag.value || undefined)
    result.value = res
    uni.showToast({ title: '发布成功', icon: 'success' })
    content.value = ''
    tag.value = ''
  } catch (e: any) {
    uni.showToast({ title: e.message || '发布失败', icon: 'none' })
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.pub-page {
  min-height: 100vh;
  background: #f5f5f5;
  padding: 24rpx;
}
.pub-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
}
.pub-input {
  width: 100%;
  min-height: 240rpx;
  font-size: 30rpx;
  line-height: 1.6;
}
.pub-count {
  display: block;
  text-align: right;
  font-size: 22rpx;
  color: #bbb;
  margin-top: 8rpx;
}
.pub-section {
  margin: 24rpx 0;
}
.pub-btn {
  width: 100%;
  height: 96rpx;
  line-height: 96rpx;
  background: #5B8FF9;
  color: #fff;
  font-size: 32rpx;
  font-weight: 600;
  border-radius: 48rpx;
  border: none;
  margin-top: 40rpx;
}
.pub-btn[disabled] {
  background: #ccc;
}
.pub-btn::after {
  border: none;
}
.pub-result {
  margin-top: 40rpx;
}
.pub-result-title {
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
}
</style>
