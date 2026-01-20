import { ApiClient } from '@/core/api/client'
import type { PredictionDTO } from '@/application/dto/PredictionDTO'
import { predictionSchema } from '@/core/validation/schemas'
import { validate } from '@/core/validation/validators'
import { z } from 'zod'

export interface CreatePredictionRequest {
  symbol: string
  features: Record<string, unknown>
  model_types?: string[]
  use_ensemble?: boolean
}

export class PredictionsApi {
  constructor(private client: ApiClient) {}

  async createPrediction(request: CreatePredictionRequest): Promise<PredictionDTO> {
    const response = await this.client.post<PredictionDTO>('/api/v1/predict', request)
    return validate(predictionSchema, response)
  }

  async getPredictions(filters?: Record<string, unknown>): Promise<PredictionDTO[]> {
    const response = await this.client.get<PredictionDTO[]>('/api/v1/predictions', {
      params: filters
    })
    return z.array(predictionSchema).parse(response)
  }

  async getPredictionById(id: string): Promise<PredictionDTO> {
    const response = await this.client.get<PredictionDTO>(`/api/v1/predictions/${id}`)
    return validate(predictionSchema, response)
  }
}
