import type { IPredictionRepository } from '@/domain/interfaces/repositories/IPredictionRepository'
import type { Prediction } from '@/domain/entities/Prediction'
import type { ILogger } from '@/core/logging/Logger'

export interface CreatePredictionRequest {
  symbol: string
  features: Record<string, unknown>
  modelTypes?: string[]
  useEnsemble?: boolean
}

export class CreatePredictionUseCase {
  constructor(
    private predictionRepository: IPredictionRepository,
    private logger: ILogger
  ) {}

  async execute(request: CreatePredictionRequest): Promise<Prediction> {
    try {
      this.logger.info('Creating prediction', { symbol: request.symbol })
      // This will be implemented when backend API is ready
      // For now, we'll create a placeholder prediction
      throw new Error('CreatePredictionUseCase not yet implemented')
    } catch (error) {
      this.logger.error('Failed to create prediction', error)
      throw error
    }
  }
}
