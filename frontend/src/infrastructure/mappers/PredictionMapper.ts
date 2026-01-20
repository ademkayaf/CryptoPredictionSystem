import type { PredictionDTO } from '@/application/dto/PredictionDTO'
import { Prediction } from '@/domain/entities/Prediction'
import type { PredictionDirection } from '@/domain/types/PredictionTypes'
import type { ModelType } from '@/domain/types/ModelTypes'

export class PredictionMapper {
  static toDomain(dto: PredictionDTO): Prediction {
    return new Prediction(
      dto.symbol,
      (dto.model_type as ModelType) || 'xgboost',
      dto.predicted_direction as PredictionDirection,
      dto.confidence,
      dto.predicted_price,
      dto.timestamp ? new Date(dto.timestamp) : new Date()
    )
  }

  static toDTO(prediction: Prediction): PredictionDTO {
    return {
      symbol: prediction.symbol,
      signal_type: prediction.direction,
      confidence: prediction.confidence,
      predicted_direction: prediction.direction,
      predicted_price: prediction.predictedPrice,
      model_type: prediction.modelType,
      timestamp: prediction.timestamp.toISOString()
    }
  }
}
