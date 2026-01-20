import { defineStore } from 'pinia'
import { ref, readonly, computed } from 'vue'
import type { Model } from '@/domain/entities/Model'
import type { ModelFilters } from '@/domain/types/ModelTypes'
import { GetModelMetricsUseCase } from '@/application/use-cases/models/GetModelMetricsUseCase'
import { DeployModelUseCase } from '@/application/use-cases/models/DeployModelUseCase'
import { ModelRepository } from '@/infrastructure/api/repositories/ModelRepository'
import { ModelsApi } from '@/infrastructure/api/endpoints/models.api'
import { ApiClient } from '@/core/api/client'
import { ConsoleLogger } from '@/core/logging/ConsoleLogger'
import { env } from '@/core/config/env'

export const useModelStore = defineStore('models', () => {
  const models = ref<Model[]>([])
  const selectedModel = ref<Model | null>(null)
  const loading = ref(false)
  const error = ref<Error | null>(null)

  // Dependency injection setup
  const apiClient = new ApiClient(env.API_BASE_URL)
  const modelsApi = new ModelsApi(apiClient)
  const modelRepository = new ModelRepository(modelsApi)
  const logger = new ConsoleLogger()
  const getModelMetricsUseCase = new GetModelMetricsUseCase(modelRepository, logger)
  const deployModelUseCase = new DeployModelUseCase(modelRepository, logger)

  const fetchModels = async (filters?: ModelFilters) => {
    loading.value = true
    error.value = null

    try {
      models.value = await getModelMetricsUseCase.execute(filters)
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to fetch models', err)
    } finally {
      loading.value = false
    }
  }

  const deployModel = async (modelId: string, activate: boolean = true) => {
    loading.value = true
    error.value = null

    try {
      const model = await deployModelUseCase.execute(modelId, activate)
      // Update the model in the list
      const index = models.value.findIndex((m) => m.modelId === modelId)
      if (index !== -1) {
        models.value[index] = model
      }
      return model
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to deploy model', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  const activateModel = async (modelId: string) => {
    return deployModel(modelId, true)
  }

  const activeModels = computed(() => {
    return models.value.filter((model) => model.isActiveModel())
  })

  return {
    models: readonly(models),
    selectedModel: readonly(selectedModel),
    loading: readonly(loading),
    error: readonly(error),
    activeModels,
    fetchModels,
    deployModel,
    activateModel
  }
})
