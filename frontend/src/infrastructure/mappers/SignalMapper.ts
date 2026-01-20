import type { SignalDTO } from '@/application/dto/SignalDTO'
import { Signal } from '@/domain/entities/Signal'
import type { SignalType } from '@/domain/types/SignalTypes'

export class SignalMapper {
  static toDomain(dto: SignalDTO): Signal {
    return new Signal(
      dto.symbol,
      dto.signal_type as SignalType,
      dto.price,
      new Date(dto.timestamp),
      dto.source || 'unknown',
      dto.confidence,
      dto.metadata
    )
  }

  static toDTO(signal: Signal): SignalDTO {
    return {
      symbol: signal.symbol,
      signal_type: signal.signalType,
      price: signal.price,
      timestamp: signal.timestamp.toISOString(),
      confidence: signal.confidence,
      source: signal.source,
      metadata: signal.metadata
    }
  }
}
