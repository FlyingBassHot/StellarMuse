<template>
  <view class="et-wrap">
    <text class="et-label" v-if="label">{{ label }}</text>
    <view class="et-list">
      <view
        v-for="t in tags"
        :key="t"
        class="et-item"
        :class="{ 'et-active': modelValue === t }"
        @tap="select(t)"
      >
        {{ t }}
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
const props = defineProps<{
  modelValue: string
  label?: string
}>()
const emit = defineEmits<{ (e: 'update:modelValue', v: string): void }>()

const tags = ['工作', '感情', '家庭', '成长', '日常', '梦想', '孤独', '焦虑', '喜悦', '其他']

function select(tag: string) {
  // 点击已选中标签则取消选中
  emit('update:modelValue', props.modelValue === tag ? '' : tag)
}
</script>

<style scoped>
.et-wrap {
  margin: 16rpx 0;
}
.et-label {
  font-size: 26rpx;
  color: #666;
  margin-bottom: 12rpx;
  display: block;
}
.et-list {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
}
.et-item {
  padding: 10rpx 28rpx;
  border-radius: 32rpx;
  background: #f0f0f0;
  color: #666;
  font-size: 24rpx;
}
.et-active {
  background: #5B8FF9;
  color: #fff;
}
</style>
