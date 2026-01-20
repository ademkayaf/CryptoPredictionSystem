import type { IModelRepository } from '@/domain/interfaces/repositories/IModelRepository'
import type { Model } from '@/domain/entities/Model'
import type { ModelFilters } from '@/domain/types/ModelTypes'
import { ModelsApi } from '../endpoints/models.api'
import { ModelMapper } from '../mappers/ModelMapper'

export class ModelRepository implements IModelRepository {
  constructor(private api: ModelsApi) {}

  async findAll(filters?: ModelFilters): Promise<Model[]> {
    const dtos = await this.api.getModels(filters)
    return dtos.map((dto) => ModelMapper.toDomain(dto))
  }

  async findById(id: string): Promise<Model | null> {
    try {
      const models = await this.findAll()
      return models.find((m) => m.modelId === id) || null
    } catch {
      return null
    }
  }

  async deploy(modelId: string, activate: boolean = true): Promise<Model> {
    const dto = await this.api.deployModel(modelId, activate)
    return ModelMapper.toDomain(dto)
  }
}
