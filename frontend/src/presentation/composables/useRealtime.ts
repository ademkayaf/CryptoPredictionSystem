import { ref, onMounted, onUnmounted, readonly } from 'vue'
import type { IRealtimeService } from '@/domain/interfaces/services/IRealtimeService'
import { RealtimeService } from '@/infrastructure/services/RealtimeService'
import type { RealtimeOptions } from '@/domain/interfaces/services/IRealtimeService'

export function useRealtime<T>(
  key: string,
  fetcher: () => Promise<T>,
  options?: RealtimeOptions
) {
  const data = ref<T | null>(null)
  const loading = ref(false)
  const error = ref<Error | null>(null)

  const realtimeService: IRealtimeService = new RealtimeService()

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

  onMounted(() => {
    realtimeService.subscribe(key, fetch, options)
    // Initial fetch
    fetch()
  })

  onUnmounted(() => {
    realtimeService.unsubscribe(key)
  })

  return {
    data: readonly(data),
    loading: readonly(loading),
    error: readonly(error),
    refetch: fetch
  }
}
