import { ApiClient } from '@/core/api/client'
import type { ModelDTO } from '@/application/dto/ModelDTO'
import { modelInfoSchema } from '@/core/validation/schemas'
import { validate } from '@/core/validation/validators'
import { z } from 'zod'

export class ModelsApi {
  constructor(private client: ApiClient) {}

  async getModels(filters?: Record<string, unknown>): Promise<ModelDTO[]> {
    const response = await this.client.get<ModelDTO[]>('/api/v1/models', {
      params: filters
    })
    return z.array(modelInfoSchema).parse(response)
  }

  async deployModel(modelId: string, activate: boolean = true): Promise<ModelDTO> {
    const response = await this.client.post<ModelDTO>(
      `/api/v1/models/${modelId}/deploy`,
      { activate }
    )
    return validate(modelInfoSchema, response)
  }
}
