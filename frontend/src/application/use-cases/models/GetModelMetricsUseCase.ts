import type { IModelRepository } from '@/domain/interfaces/repositories/IModelRepository'
import type { Model } from '@/domain/entities/Model'
import type { ModelFilters } from '@/domain/types/ModelTypes'
import type { ILogger } from '@/core/logging/Logger'

export class GetModelMetricsUseCase {
  constructor(
    private modelRepository: IModelRepository,
    private logger: ILogger
  ) {}

  async execute(filters?: ModelFilters): Promise<Model[]> {
    try {
      this.logger.info('Fetching model metrics', { filters })
      const models = await this.modelRepository.findAll(filters)
      this.logger.info(`Fetched ${models.length} models`)
      return models
    } catch (error) {
      this.logger.error('Failed to fetch model metrics', error)
      throw error
    }
  }
}
