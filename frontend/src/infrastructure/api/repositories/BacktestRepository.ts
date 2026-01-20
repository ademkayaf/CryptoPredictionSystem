import type {
  IBacktestRepository,
  BacktestRequest
} from '@/domain/interfaces/repositories/IBacktestRepository'
import type { BacktestResult } from '@/domain/entities/BacktestResult'
import { BacktestingApi } from '../endpoints/backtesting.api'
import { BacktestMapper } from '../mappers/BacktestMapper'

export class BacktestRepository implements IBacktestRepository {
  constructor(private api: BacktestingApi) {}

  async run(request: BacktestRequest): Promise<BacktestResult> {
    const dto = await this.api.runBacktest({
      symbol: request.symbol,
      start_date: request.startDate.toISOString(),
      end_date: request.endDate.toISOString(),
      initial_capital: request.initialCapital
    })
    return BacktestMapper.toDomain(dto)
  }

  async findById(id: string): Promise<BacktestResult | null> {
    try {
      const dto = await this.api.getBacktestResult(id)
      return BacktestMapper.toDomain(dto)
    } catch {
      return null
    }
  }
}
