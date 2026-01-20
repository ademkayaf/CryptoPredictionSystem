import type { SignalType } from '../types/SignalTypes'

export class Signal {
  constructor(
    public readonly symbol: string,
    public readonly signalType: SignalType,
    public readonly price: number,
    public readonly timestamp: Date,
    public readonly source: string,
    public readonly confidence?: number,
    public readonly metadata?: Record<string, unknown>
  ) {
    this.validate()
  }

  private validate(): void {
    if (this.price <= 0) {
      throw new Error('Price must be positive')
    }
    if (this.confidence !== undefined && (this.confidence < 0 || this.confidence > 1)) {
      throw new Error('Confidence must be between 0 and 1')
    }
  }

  isHighConfidence(): boolean {
    return this.confidence !== undefined && this.confidence > 0.7
  }

  isBuy(): boolean {
    return this.signalType === 'buy'
  }

  isSell(): boolean {
    return this.signalType === 'sell'
  }

  isHold(): boolean {
    return this.signalType === 'hold'
  }
}
