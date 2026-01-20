import { ApiClient } from '@/core/api/client'
import { trainingRequestSchema } from '@/core/validation/schemas'
import { validate } from '@/core/validation/validators'

export interface TrainingRequest {
  X_train: number[][]
  y_train: number[]
  X_val?: number[][]
  y_val?: number[]
  model_types?: string[]
  hyperparameters?: Record<string, Record<string, unknown>>
}

export interface TrainingResponse {
  job_id: string
  status: string
  models_trained: number
}

export class TrainingApi {
  constructor(private client: ApiClient) {}

  async startTraining(request: TrainingRequest): Promise<TrainingResponse> {
    validate(trainingRequestSchema, request)
    return await this.client.post<TrainingResponse>('/api/v1/train', request)
  }

  async getTrainingJobs(): Promise<unknown[]> {
    return await this.client.get<unknown[]>('/api/v1/training/jobs')
  }

  async getTrainingJob(jobId: string): Promise<unknown> {
    return await this.client.get<unknown>(`/api/v1/training/jobs/${jobId}`)
  }
}
