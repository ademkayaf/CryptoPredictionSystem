import { defineStore } from 'pinia'
import { ref, readonly, computed } from 'vue'
import type { Signal } from '@/domain/entities/Signal'
import type { SignalFilters } from '@/domain/types/SignalTypes'
import { FetchSignalsUseCase } from '@/application/use-cases/signals/FetchSignalsUseCase'
import { FilterSignalsUseCase } from '@/application/use-cases/signals/FilterSignalsUseCase'
import { SignalRepository } from '@/infrastructure/api/repositories/SignalRepository'
import { SignalsApi } from '@/infrastructure/api/endpoints/signals.api'
import { ApiClient } from '@/core/api/client'
import { ConsoleLogger } from '@/core/logging/ConsoleLogger'
import { env } from '@/core/config/env'

export const useSignalStore = defineStore('signals', () => {
  const signals = ref<Signal[]>([])
  const loading = ref(false)
  const error = ref<Error | null>(null)
  const filters = ref<SignalFilters>({})

  // Dependency injection setup
  const apiClient = new ApiClient(env.API_BASE_URL)
  const signalsApi = new SignalsApi(apiClient)
  const signalRepository = new SignalRepository(signalsApi)
  const logger = new ConsoleLogger()
  const fetchSignalsUseCase = new FetchSignalsUseCase(signalRepository, logger)
  const filterSignalsUseCase = new FilterSignalsUseCase(signalRepository, logger)

  const fetchSignals = async (newFilters?: SignalFilters) => {
    if (newFilters) {
      filters.value = newFilters
    }

    loading.value = true
    error.value = null

    try {
      signals.value = await fetchSignalsUseCase.execute(filters.value)
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to fetch signals', err)
    } finally {
      loading.value = false
    }
  }

  const filterSignals = async (newFilters: SignalFilters) => {
    filters.value = newFilters
    loading.value = true
    error.value = null

    try {
      signals.value = await filterSignalsUseCase.execute(filters.value)
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to filter signals', err)
    } finally {
      loading.value = false
    }
  }

  const highConfidenceSignals = computed(() => {
    return signals.value.filter((signal) => signal.isHighConfidence())
  })

  const buySignals = computed(() => {
    return signals.value.filter((signal) => signal.isBuy())
  })

  const sellSignals = computed(() => {
    return signals.value.filter((signal) => signal.isSell())
  })

  return {
    signals: readonly(signals),
    loading: readonly(loading),
    error: readonly(error),
    filters,
    highConfidenceSignals,
    buySignals,
    sellSignals,
    fetchSignals,
    filterSignals
  }
})
