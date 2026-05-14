<template>
  <view class="profile-page">
    <!-- 统计卡片 -->
    <view class="pf-stats" v-if="store.myStats">
      <view class="pf-stat-item">
        <text class="pf-stat-num">{{ store.myStats.total_emotions }}</text>
        <text class="pf-stat-label">总发布</text>
      </view>
      <view class="pf-stat-divider"></view>
      <view class="pf-stat-item">
        <text class="pf-stat-num" :style="{ color: topColor }">{{ store.myStats.top_emotion || '—' }}</text>
        <text class="pf-stat-label">高频情绪</text>
      </view>
    </view>

    <!-- 我的情绪列表 -->
    <view class="pf-section-title">我的情绪记录</view>
    <scroll-view
      class="pf-scroll"
      scroll-y
      :refresher-enabled="true"
      :refresher-triggered="refreshing"
      @refresherrefresh="onRefresh"
      @scrolltolower="onLoadMore"
    >
      <emotion-card
        v-for="item in store.myList"
        :key="item.id"
        :item="item"
        @update="onItemUpdate"
      />

      <view class="load-more">
        <text v-if="store.myLoading">加载中...</text>
        <text v-else-if="store.myList.length >= store.myTotal">— 没有更多了 —</text>
      </view>

      <view class="empty" v-if="!store.myLoading && store.myList.length === 0">
        <text class="empty-text">还没有发布过情绪</text>
      </view>
    </scroll-view>

    <!-- 退出登录 -->
    <view class="pf-logout" @tap="userStore.logout">
      <text>退出登录</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import type { EmotionItem } from '@/api/emotion'
import { useUserStore } from '@/stores/user'
import { useEmotionStore } from '@/stores/emotion'
import EmotionCard from '@/components/emotion-card/emotion-card.vue'

const userStore = useUserStore()
const store = useEmotionStore()
const refreshing = ref(false)

// 首屏加载
store.loadMyList(true)

// 高频情绪的颜色（从分布数据中取对应情绪的颜色）
const topColor = computed(() => {
  // 简单返回默认色，后续可从接口补充
  return '#5B8FF9'
})

async function onRefresh() {
  refreshing.value = true
  await store.loadMyList(true)
  refreshing.value = false
}

function onLoadMore() {
  if (store.myList.length < store.myTotal) {
    store.loadMyList(false)
  }
}

function onItemUpdate(item: EmotionItem) {
  store.updateItem(store.myList, item.id, item)
}
</script>

<style scoped>
.profile-page {
  min-height: 100vh;
  background: #f5f5f5;
  padding-bottom: 40rpx;
}
.pf-stats {
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 24rpx;
  padding: 40rpx 0;
  background: #fff;
  border-radius: 16rpx;
}
.pf-stat-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8rpx;
}
.pf-stat-num {
  font-size: 44rpx;
  font-weight: 700;
  color: #333;
}
.pf-stat-label {
  font-size: 24rpx;
  color: #999;
}
.pf-stat-divider {
  width: 2rpx;
  height: 60rpx;
  background: #eee;
}
.pf-section-title {
  padding: 0 24rpx 12rpx;
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
}
.pf-scroll {
  /* height handled by flex in real layout */
}
.load-more {
  padding: 24rpx;
  text-align: center;
  font-size: 24rpx;
  color: #999;
}
.empty {
  padding: 100rpx 0;
  text-align: center;
}
.empty-text {
  font-size: 28rpx;
  color: #999;
}
.pf-logout {
  display: flex;
  justify-content: center;
  padding: 32rpx;
  margin: 40rpx 24rpx 0;
  background: #fff;
  border-radius: 16rpx;
}
.pf-logout text {
  font-size: 28rpx;
  color: #e74c3c;
}
</style>
