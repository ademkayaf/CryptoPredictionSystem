import type { IPredictionRepository } from '@/domain/interfaces/repositories/IPredictionRepository'
import type { Prediction } from '@/domain/entities/Prediction'
import type { PredictionFilters } from '@/domain/types/PredictionTypes'
import { PredictionsApi } from '../endpoints/predictions.api'
import { PredictionMapper } from '../mappers/PredictionMapper'

export class PredictionRepository implements IPredictionRepository {
  constructor(private api: PredictionsApi) {}

  async findAll(filters?: PredictionFilters): Promise<Prediction[]> {
    const dtos = await this.api.getPredictions(filters)
    return dtos.map((dto) => PredictionMapper.toDomain(dto))
  }

  async findById(id: string): Promise<Prediction | null> {
    try {
      const dto = await this.api.getPredictionById(id)
      return PredictionMapper.toDomain(dto)
    } catch {
      return null
    }
  }

  async create(prediction: Prediction): Promise<Prediction> {
    // This will be implemented when backend supports creating predictions
    throw new Error('Create prediction not yet implemented')
  }
}
