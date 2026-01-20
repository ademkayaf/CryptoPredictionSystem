import type { ModelType, ModelStatus } from '../types/ModelTypes'

export class Model {
  constructor(
    public readonly modelId: string,
    public readonly modelType: ModelType,
    public readonly version: string,
    public readonly status: ModelStatus,
    public readonly isActive: boolean,
    public readonly weight: number,
    public readonly performanceMetrics: Record<string, unknown>,
    public readonly createdAt?: Date,
    public readonly updatedAt?: Date
  ) {
    this.validate()
  }

  private validate(): void {
    if (this.weight < 0 || this.weight > 1) {
      throw new Error('Weight must be between 0 and 1')
    }
  }

  isActiveModel(): boolean {
    return this.isActive && this.status === 'active'
  }

  isTraining(): boolean {
    return this.status === 'training'
  }

  hasFailed(): boolean {
    return this.status === 'failed'
  }
}
