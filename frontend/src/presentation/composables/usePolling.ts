import { ref, onMounted, onUnmounted, readonly } from 'vue'

export function usePolling<T>(
  fetcher: () => Promise<T>,
  interval: number = 5000,
  immediate: boolean = true
) {
  const data = ref<T | null>(null)
  const loading = ref(false)
  const error = ref<Error | null>(null)
  let intervalId: number | null = null

  const fetch = async () => {
    loading.value = true
    error.value = null
    try {
      data.value = await fetcher()
    } catch (err) {
      error.value = err as Error
    } finally {
      loading.value = false
    }
  }

  const start = () => {
    if (intervalId) return
    intervalId = window.setInterval(() => {
      if (document.visibilityState === 'visible') {
        fetch()
      }
    }, interval)
  }

  const stop = () => {
    if (intervalId) {
      clearInterval(intervalId)
      intervalId = null
    }
  }

  onMounted(() => {
    if (immediate) {
      fetch()
    }
    start()
  })

  onUnmounted(() => {
    stop()
  })

  return {
    data: readonly(data),
    loading: readonly(loading),
    error: readonly(error),
    refetch: fetch,
    start,
    stop
  }
}
