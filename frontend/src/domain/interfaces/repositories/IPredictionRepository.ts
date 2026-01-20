import type { Prediction } from '../../entities/Prediction'
import type { PredictionFilters } from '../../types/PredictionTypes'

export interface IPredictionRepository {
  findAll(filters?: PredictionFilters): Promise<Prediction[]>
  findById(id: string): Promise<Prediction | null>
  create(prediction: Prediction): Promise<Prediction>
}
