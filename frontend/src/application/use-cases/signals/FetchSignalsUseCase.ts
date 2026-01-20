import type { ISignalRepository } from '@/domain/interfaces/repositories/ISignalRepository'
import type { Signal } from '@/domain/entities/Signal'
import type { SignalFilters } from '@/domain/types/SignalTypes'
import type { ILogger } from '@/core/logging/Logger'

export class FetchSignalsUseCase {
  constructor(
    private signalRepository: ISignalRepository,
    private logger: ILogger
  ) {}

  async execute(filters?: SignalFilters): Promise<Signal[]> {
    try {
      this.logger.info('Fetching signals', { filters })
      const signals = await this.signalRepository.findAll(filters)
      this.logger.info(`Fetched ${signals.length} signals`)
      return signals
    } catch (error) {
      this.logger.error('Failed to fetch signals', error)
      throw error
    }
  }
}
