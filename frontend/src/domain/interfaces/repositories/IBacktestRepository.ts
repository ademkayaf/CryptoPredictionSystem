import type { BacktestResult } from '../../entities/BacktestResult'

export interface BacktestRequest {
  symbol: string
  startDate: Date
  endDate: Date
  initialCapital?: number
}

export interface IBacktestRepository {
  run(request: BacktestRequest): Promise<BacktestResult>
  findById(id: string): Promise<BacktestResult | null>
}
