import { defineStore } from 'pinia'
import { ref, readonly } from 'vue'
import type { TrainingJob } from '@/domain/entities/TrainingJob'
import { TrainingApi } from '@/infrastructure/api/endpoints/training.api'
import { ApiClient } from '@/core/api/client'
import { ConsoleLogger } from '@/core/logging/ConsoleLogger'
import { env } from '@/core/config/env'

export const useTrainingStore = defineStore('training', () => {
  const trainingJobs = ref<TrainingJob[]>([])
  const currentJob = ref<TrainingJob | null>(null)
  const loading = ref(false)
  const error = ref<Error | null>(null)

  // Dependency injection setup
  const apiClient = new ApiClient(env.API_BASE_URL)
  const trainingApi = new TrainingApi(apiClient)
  const logger = new ConsoleLogger()

  const startTraining = async (request: {
    X_train: number[][]
    y_train: number[]
    X_val?: number[][]
    y_val?: number[]
    model_types?: string[]
    hyperparameters?: Record<string, Record<string, unknown>>
  }) => {
    loading.value = true
    error.value = null

    try {
      const response = await trainingApi.startTraining(request)
      // Create a TrainingJob from the response
      const job = new TrainingJob(
        response.job_id,
        'running',
        request.model_types || [],
        0
      )
      currentJob.value = job
      trainingJobs.value.push(job)
      return job
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to start training', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  const fetchJobs = async () => {
    loading.value = true
    error.value = null

    try {
      const jobs = await trainingApi.getTrainingJobs()
      // Map API response to TrainingJob entities
      trainingJobs.value = jobs.map(
        (job: any) =>
          new TrainingJob(
            job.job_id || job.id,
            job.status || 'pending',
            job.model_types || [],
            job.progress || 0,
            job.created_at ? new Date(job.created_at) : new Date(),
            job.started_at ? new Date(job.started_at) : undefined,
            job.completed_at ? new Date(job.completed_at) : undefined,
            job.error,
            job.results
          )
      )
    } catch (err) {
      error.value = err as Error
      logger.error('Failed to fetch training jobs', err)
    } finally {
      loading.value = false
    }
  }

  const cancelJob = async (jobId: string) => {
    // This will be implemented when backend supports cancellation
    logger.warn('Cancel job not yet implemented', { jobId })
  }

  return {
    trainingJobs: readonly(trainingJobs),
    currentJob: readonly(currentJob),
    loading: readonly(loading),
    error: readonly(error),
    startTraining,
    fetchJobs,
    cancelJob
  }
})
