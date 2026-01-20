import type { IModelRepository } from '@/domain/interfaces/repositories/IModelRepository'
import type { Model } from '@/domain/entities/Model'
import type { ILogger } from '@/core/logging/Logger'

export class DeployModelUseCase {
  constructor(
    private modelRepository: IModelRepository,
    private logger: ILogger
  ) {}

  async execute(modelId: string, activate: boolean = true): Promise<Model> {
    try {
      this.logger.info('Deploying model', { modelId, activate })
      const model = await this.modelRepository.deploy(modelId, activate)
      this.logger.info('Model deployed successfully', { modelId })
      return model
    } catch (error) {
      this.logger.error('Failed to deploy model', error)
      throw error
    }
  }
}
