import { defineStore } from 'pinia'
import { ref, readonly, computed } from 'vue'
import type { Prediction } from '@/domain/entities/Prediction'
import type { PredictionFilters } from '@/domain/types/PredictionTypes'
import { GetPredictionHistoryUseCase } from '@/application/use-cases/predictions/GetPredictionHistoryUseCase'
import { CreatePredictionUseCase } from '@/application/use-cases/predictions/CreatePredictionUseCase'
import { PredictionRepository } from '@/infrastructure/api/repositories/PredictionRepository'
import { PredictionsApi } from '@/infrastructure/api/endpoints/predictions.api'
import { ApiClient } from '@/core/api/client'
import { ConsoleLogger } from '@/core/logging/ConsoleLogger'
import { env } from '@/core/config/env'

export const usePredictionStore = defineStore('predictions', () => {
  const predictions = ref<Prediction[]>([])
  const currentPrediction = ref<Prediction | null>(null)
  const predictionHistory = ref<Prediction[]>([])
  const loading = ref(false)
  const error = ref<Error | null>(null)

  // Dependency injection setup
  const apiClient = new ApiClient(env.API_BASE_URL)
  const predictionsApi = new PredictionsApi(apiClient)
  const predictionRepository = new PredictionRepository(predictionsApi)
  const logger = new ConsoleLogger()
  const getPredictionHistoryUseCase = new GetPredictionHistoryUseCase(
    predictionRepository,
    logger
  )
  const createPredictionUseCase = new CreatePredictionUseCase(predictionRepository, logger)

  const fetchPredictions = async (filters?: PredictionFilters) => {
    loading.value = true
    error.value = null

    try {
      predictions.value = await getPredictionHistoryUseCase.execute(filters)
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to fetch predictions', err)
    } finally {
      loading.value = false
    }
  }

  const fetchHistory = async (filters?: PredictionFilters) => {
    loading.value = true
    error.value = null

    try {
      predictionHistory.value = await getPredictionHistoryUseCase.execute(filters)
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to fetch prediction history', err)
    } finally {
      loading.value = false
    }
  }

  const createPrediction = async (request: {
    symbol: string
    features: Record<string, unknown>
    modelTypes?: string[]
    useEnsemble?: boolean
  }) => {
    loading.value = true
    error.value = null

    try {
      currentPrediction.value = await createPredictionUseCase.execute(request)
      return currentPrediction.value
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to create prediction', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  const highConfidencePredictions = computed(() => {
    return predictions.value.filter((prediction) => prediction.isHighConfidence())
  })

  return {
    predictions: readonly(predictions),
    currentPrediction: readonly(currentPrediction),
    predictionHistory: readonly(predictionHistory),
    loading: readonly(loading),
    error: readonly(error),
    highConfidencePredictions,
    fetchPredictions,
    fetchHistory,
    createPrediction
  }
})
