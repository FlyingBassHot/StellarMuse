<template>
  <view class="login-page">
    <view class="login-card">
      <!-- Logo 区域 -->
      <view class="logo-area">
        <text class="logo-icon">🌟</text>
        <text class="logo-title">星绪</text>
        <text class="logo-desc">匿名情绪社交 · 让每份心情都被看见</text>
      </view>

      <!-- 登录按钮 -->
      //loading 这个props当值为true时按钮不可选，常用于执行阶段防止用户重复点击
      <button class="wx-login-btn" :loading="loading" @tap="handleLogin">
        <text class="wx-icon">💬</text>
        <text>微信一键登录</text>
      </button>

      <text class="login-tip">登录即表示同意《用户协议》和《隐私政策》</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const loading = ref(false)

async function handleLogin() {
  if (loading.value) return
  loading.value = true
  try {
    // 1. 获取微信临时 code
    //数组解构赋值，uniapp封装的login函数捕获并处理了异常，返回一个数组包含两个元素，err，res
    const [err, loginRes] = await uni.login({ provider: 'weixin' })
    if (err || !loginRes.code) {
      uni.showToast({ title: '获取微信授权失败', icon: 'none' })
      return
    }

    // 2. 发送 code 到后端换取 JWT
    await userStore.login(loginRes.code)

    uni.showToast({ title: '登录成功', icon: 'success' })
    setTimeout(() => {
      uni.switchTab({ url: '/pages/square/square' })
    }, 500)
  } catch (e: any) {
    uni.showToast({ title: e.message || '登录失败', icon: 'none' })
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(180deg, #e8f0fe, #f5f5f5);
  padding: 40rpx;
}

.login-card {
  width: 100%;
  max-width: 600rpx;
  padding: 80rpx 48rpx;
  background: #fff;
  border-radius: 32rpx;
  box-shadow: 0 8rpx 40rpx rgba(0, 0, 0, 0.08);
  text-align: center;
}

.logo-area {
  margin-bottom: 60rpx;
}

.logo-icon {
  font-size: 80rpx;
  display: block;
  margin-bottom: 16rpx;
}

.logo-title {
  font-size: 48rpx;
  font-weight: 700;
  color: #333;
  display: block;
  margin-bottom: 12rpx;
}

.logo-desc {
  font-size: 26rpx;
  color: #999;
}

.wx-login-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12rpx;
  width: 100%;
  height: 96rpx;
  background: #07c160;
  color: #fff;
  font-size: 32rpx;
  font-weight: 600;
  border-radius: 48rpx;
  border: none;
}

.wx-login-btn::after {
  border: none;
}

.wx-icon {
  font-size: 36rpx;
}

.login-tip {
  display: block;
  margin-top: 24rpx;
  font-size: 22rpx;
  color: #bbb;
}
</style>
