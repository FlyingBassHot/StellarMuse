import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { EmotionItem, EmotionStats } from '@/api/emotion'
import { getEmotionList, getMyEmotions } from '@/api/emotion'

export const useEmotionStore = defineStore('emotion', () => {
  // ---- 广场列表 ----
  const squareList = ref<EmotionItem[]>([])
  const squarePage = ref(1)
  const squareTotal = ref(0)
  const squareLoading = ref(false)

  // ---- 我的情绪 ----
  const myList = ref<EmotionItem[]>([])
  const myPage = ref(1)
  const myTotal = ref(0)
  const myStats = ref<EmotionStats | null>(null)
  const myLoading = ref(false)

  /** 加载广场列表（支持下拉刷新和上拉加载更多） */
  async function loadSquareList(reset: boolean = false) {
    if (squareLoading.value) return
    if (reset) squarePage.value = 1
    squareLoading.value = true
    try {
      const res = await getEmotionList(squarePage.value, 20)
      if (reset) {
        squareList.value = res.items
      } else {
        squareList.value = [...squareList.value, ...res.items]
      }
      squareTotal.value = res.total
      squarePage.value++
    } finally {
      squareLoading.value = false
    }
  }

  /** 加载我的情绪（支持下拉刷新和上拉加载更多） */
  async function loadMyList(reset: boolean = false) {
    if (myLoading.value) return
    if (reset) myPage.value = 1
    myLoading.value = true
    try {
      const res = await getMyEmotions(myPage.value, 20)
      if (reset) {
        myList.value = res.items
      } else {
        myList.value = [...myList.value, ...res.items]
      }
      myTotal.value = res.total
      myStats.value = res.stats
      myPage.value++
    } finally {
      myLoading.value = false
    }
  }

  /** 更新单条情绪（点赞后同步） */
  function updateItem(list: EmotionItem[], id: number, changes: Partial<EmotionItem>) {
    const idx = list.findIndex((e) => e.id === id)
    if (idx !== -1) {
      list[idx] = { ...list[idx], ...changes }
    }
  }

  return {
    squareList, squarePage, squareTotal, squareLoading,
    myList, myPage, myTotal, myStats, myLoading,
    loadSquareList, loadMyList, updateItem,
  }
})
