<template>
  <view class="square-page">
    <!-- 下拉刷新 -->
    <scroll-view
      class="scroll-box"
      scroll-y
      :refresher-enabled="true"
      :refresher-triggered="refreshing"
      @refresherrefresh="onRefresh"
      @scrolltolower="onLoadMore"
    >
      <!-- 情绪列表 -->
      <emotion-card
        v-for="item in store.squareList"
        :key="item.id"
        :item="item"
        @update="onItemUpdate"
      />

      <!-- 加载状态 -->
      <view class="load-more">
        <text v-if="store.squareLoading">加载中...</text>
        <text v-else-if="store.squareList.length >= store.squareTotal">— 没有更多了 —</text>
      </view>

      <!-- 空态 -->
      <view class="empty" v-if="!store.squareLoading && store.squareList.length === 0">
        <text class="empty-icon">🌌</text>
        <text class="empty-text">还没有人发布情绪</text>
        <text class="empty-sub">去发布第一条心情吧</text>
      </view>
    </scroll-view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { EmotionItem } from '@/api/emotion'
import { useEmotionStore } from '@/stores/emotion'
import EmotionCard from '@/components/emotion-card/emotion-card.vue'

const store = useEmotionStore()
const refreshing = ref(false)

// 首屏加载
store.loadSquareList(true)

async function onRefresh() {
  refreshing.value = true
  await store.loadSquareList(true)
  refreshing.value = false
}

function onLoadMore() {
  if (store.squareList.length < store.squareTotal) {
    store.loadSquareList(false)
  }
}

function onItemUpdate(item: EmotionItem) {
  store.updateItem(store.squareList, item.id, item)
}
</script>

<style scoped>
.square-page {
  height: 100vh;
  background: #f5f5f5;
}
.scroll-box {
  height: 100%;
}
.load-more {
  padding: 24rpx;
  text-align: center;
  font-size: 24rpx;
  color: #999;
}
.empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-top: 200rpx;
}
.empty-icon {
  font-size: 100rpx;
  margin-bottom: 24rpx;
}
.empty-text {
  font-size: 28rpx;
  color: #999;
  margin-bottom: 8rpx;
}
.empty-sub {
  font-size: 24rpx;
  color: #bbb;
}
</style>
