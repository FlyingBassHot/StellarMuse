<template>
  <view class="index-page">
    <text>跳转中...</text>
  </view>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { isLoggedIn } from '@/utils/auth'

onMounted(() => {
  if (isLoggedIn()) {
    uni.switchTab({ url: '/pages/square/square' })
  } else {
    uni.redirectTo({ url: '/pages/login/login' })
  }
})
</script>

<style scoped>
.index-page {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100vh;
  color: #999;
  font-size: 28rpx;
}
</style>
