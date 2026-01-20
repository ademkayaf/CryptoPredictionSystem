import type { Signal } from '../../entities/Signal'
import type { SignalFilters } from '../../types/SignalTypes'

export interface ISignalRepository {
  findAll(filters?: SignalFilters): Promise<Signal[]>
  findById(id: string): Promise<Signal | null>
  findBySymbol(symbol: string, limit?: number): Promise<Signal[]>
}
