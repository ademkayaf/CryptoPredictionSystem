import type { IPredictionRepository } from '@/domain/interfaces/repositories/IPredictionRepository'
import type { Prediction } from '@/domain/entities/Prediction'
import type { PredictionFilters } from '@/domain/types/PredictionTypes'
import type { ILogger } from '@/core/logging/Logger'

export class GetPredictionHistoryUseCase {
  constructor(
    private predictionRepository: IPredictionRepository,
    private logger: ILogger
  ) {}

  async execute(filters?: PredictionFilters): Promise<Prediction[]> {
    try {
      this.logger.info('Fetching prediction history', { filters })
      const predictions = await this.predictionRepository.findAll(filters)
      this.logger.info(`Fetched ${predictions.length} predictions`)
      return predictions
    } catch (error) {
      this.logger.error('Failed to fetch prediction history', error)
      throw error
    }
  }
}
