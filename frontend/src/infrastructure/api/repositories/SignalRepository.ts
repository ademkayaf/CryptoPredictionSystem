import type { ISignalRepository } from '@/domain/interfaces/repositories/ISignalRepository'
import type { Signal } from '@/domain/entities/Signal'
import type { SignalFilters } from '@/domain/types/SignalTypes'
import { SignalsApi } from '../endpoints/signals.api'
import { SignalMapper } from '../mappers/SignalMapper'

export class SignalRepository implements ISignalRepository {
  constructor(private api: SignalsApi) {}

  async findAll(filters?: SignalFilters): Promise<Signal[]> {
    const dtos = await this.api.getSignals(filters)
    return dtos.map((dto) => SignalMapper.toDomain(dto))
  }

  async findById(id: string): Promise<Signal | null> {
    try {
      const dto = await this.api.getSignalById(id)
      return SignalMapper.toDomain(dto)
    } catch {
      return null
    }
  }

  async findBySymbol(symbol: string, limit?: number): Promise<Signal[]> {
    const filters: SignalFilters = { symbol, limit }
    return this.findAll(filters)
  }
}
