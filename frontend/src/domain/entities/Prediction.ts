import type { PredictionDirection } from '../types/PredictionTypes'
import type { ModelType } from '../types/ModelTypes'

export class Prediction {
  constructor(
    public readonly symbol: string,
    public readonly modelType: ModelType,
    public readonly direction: PredictionDirection,
    public readonly confidence: number,
    public readonly predictedPrice?: number,
    public readonly timestamp: Date = new Date(),
    public readonly modelVersion?: string,
    public readonly metadata?: Record<string, unknown>
  ) {
    this.validate()
  }

  private validate(): void {
    if (!(0.0 <= this.confidence && this.confidence <= 1.0)) {
      throw new Error('Confidence must be between 0.0 and 1.0')
    }
  }

  isHighConfidence(): boolean {
    return this.confidence > 0.7
  }

  isBullish(): boolean {
    return this.direction === 'up'
  }

  isBearish(): boolean {
    return this.direction === 'down'
  }

  isNeutral(): boolean {
    return this.direction === 'neutral'
  }
}
