import type { IBacktestRepository } from '@/domain/interfaces/repositories/IBacktestRepository'
import type { BacktestResult } from '@/domain/entities/BacktestResult'
import type { ILogger } from '@/core/logging/Logger'

export class GetBacktestResultsUseCase {
  constructor(
    private backtestRepository: IBacktestRepository,
    private logger: ILogger
  ) {}

  async execute(backtestId: string): Promise<BacktestResult | null> {
    try {
      this.logger.info('Fetching backtest results', { backtestId })
      const result = await this.backtestRepository.findById(backtestId)
      return result
    } catch (error) {
      this.logger.error('Failed to fetch backtest results', error)
      throw error
    }
  }
}
