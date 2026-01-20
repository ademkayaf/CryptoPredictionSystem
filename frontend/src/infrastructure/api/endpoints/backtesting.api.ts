import { ApiClient } from '@/core/api/client'
import type { BacktestRequestDTO, BacktestResultDTO } from '@/application/dto/BacktestDTO'
import { backtestRequestSchema } from '@/core/validation/schemas'
import { validate } from '@/core/validation/validators'

export class BacktestingApi {
  constructor(private client: ApiClient) {}

  async runBacktest(request: BacktestRequestDTO): Promise<BacktestResultDTO> {
    validate(backtestRequestSchema, request)
    return await this.client.post<BacktestResultDTO>('/api/v1/backtest', request)
  }

  async getBacktestResult(backtestId: string): Promise<BacktestResultDTO> {
    return await this.client.get<BacktestResultDTO>(`/api/v1/backtest/${backtestId}`)
  }
}
