import { defineStore } from 'pinia'
import { ref, readonly } from 'vue'
import type { BacktestResult } from '@/domain/entities/BacktestResult'
import { RunBacktestUseCase } from '@/application/use-cases/backtesting/RunBacktestUseCase'
import { GetBacktestResultsUseCase } from '@/application/use-cases/backtesting/GetBacktestResultsUseCase'
import { BacktestRepository } from '@/infrastructure/api/repositories/BacktestRepository'
import { BacktestingApi } from '@/infrastructure/api/endpoints/backtesting.api'
import { ApiClient } from '@/core/api/client'
import { ConsoleLogger } from '@/core/logging/ConsoleLogger'
import { env } from '@/core/config/env'
import type { BacktestRequest } from '@/domain/interfaces/repositories/IBacktestRepository'

export const useBacktestingStore = defineStore('backtesting', () => {
  const backtestResults = ref<BacktestResult[]>([])
  const currentResult = ref<BacktestResult | null>(null)
  const loading = ref(false)
  const error = ref<Error | null>(null)

  // Dependency injection setup
  const apiClient = new ApiClient(env.API_BASE_URL)
  const backtestingApi = new BacktestingApi(apiClient)
  const backtestRepository = new BacktestRepository(backtestingApi)
  const logger = new ConsoleLogger()
  const runBacktestUseCase = new RunBacktestUseCase(backtestRepository, logger)
  const getBacktestResultsUseCase = new GetBacktestResultsUseCase(backtestRepository, logger)

  const runBacktest = async (request: BacktestRequest) => {
    loading.value = true
    error.value = null

    try {
      const result = await runBacktestUseCase.execute(request)
      currentResult.value = result
      backtestResults.value.push(result)
      return result
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to run backtest', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  const fetchBacktestResult = async (backtestId: string) => {
    loading.value = true
    error.value = null

    try {
      const result = await getBacktestResultsUseCase.execute(backtestId)
      if (result) {
        currentResult.value = result
      }
      return result
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to fetch backtest result', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    backtestResults: readonly(backtestResults),
    currentResult: readonly(currentResult),
    loading: readonly(loading),
    error: readonly(error),
    runBacktest,
    fetchBacktestResult
  }
})
