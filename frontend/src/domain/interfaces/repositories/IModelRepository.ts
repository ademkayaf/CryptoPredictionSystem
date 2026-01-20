import type { Model } from '../../entities/Model'
import type { ModelFilters } from '../../types/ModelTypes'

export interface IModelRepository {
  findAll(filters?: ModelFilters): Promise<Model[]>
  findById(id: string): Promise<Model | null>
  deploy(modelId: string, activate?: boolean): Promise<Model>
}
