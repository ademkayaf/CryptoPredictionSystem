import { ApiClient } from '@/core/api/client'
import type { SignalDTO } from '@/application/dto/SignalDTO'
import type { SignalFilters } from '@/domain/types/SignalTypes'
import { signalSchema } from '@/core/validation/schemas'
import { validate } from '@/core/validation/validators'
import { z } from 'zod'

export class SignalsApi {
  constructor(private client: ApiClient) {}

  async getSignals(filters?: SignalFilters): Promise<SignalDTO[]> {
    const response = await this.client.get<SignalDTO[]>('/api/v1/signals', {
      params: filters
    })
    return z.array(signalSchema).parse(response)
  }

  async getSignalById(id: string): Promise<SignalDTO> {
    const response = await this.client.get<SignalDTO>(`/api/v1/signals/${id}`)
    return validate(signalSchema, response)
  }
}
