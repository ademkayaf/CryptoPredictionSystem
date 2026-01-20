import type { IBacktestRepository, BacktestRequest } from '@/domain/interfaces/repositories/IBacktestRepository'
import type { BacktestResult } from '@/domain/entities/BacktestResult'
import type { ILogger } from '@/core/logging/Logger'

export class RunBacktestUseCase {
  constructor(
    private backtestRepository: IBacktestRepository,
    private logger: ILogger
  ) {}

  async execute(request: BacktestRequest): Promise<BacktestResult> {
    try {
      this.logger.info('Running backtest', { symbol: request.symbol })
      const result = await this.backtestRepository.run(request)
      this.logger.info('Backtest completed', { backtestId: result.backtestId })
      return result
    } catch (error) {
      this.logger.error('Failed to run backtest', error)
      throw error
    }
  }
}
