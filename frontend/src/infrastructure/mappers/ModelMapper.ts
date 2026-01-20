import type { ModelDTO } from '@/application/dto/ModelDTO'
import { Model } from '@/domain/entities/Model'
import type { ModelType, ModelStatus } from '@/domain/types/ModelTypes'

export class ModelMapper {
  static toDomain(dto: ModelDTO): Model {
    return new Model(
      dto.model_id,
      dto.model_type as ModelType,
      dto.version,
      dto.status as ModelStatus,
      dto.is_active,
      dto.weight,
      dto.performance_metrics
    )
  }

  static toDTO(model: Model): ModelDTO {
    return {
      model_id: model.modelId,
      model_type: model.modelType,
      version: model.version,
      status: model.status,
      is_active: model.isActive,
      weight: model.weight,
      performance_metrics: model.performanceMetrics
    }
  }
}
