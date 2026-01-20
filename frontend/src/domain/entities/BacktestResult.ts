export interface Trade {
  date: Date
  action: 'buy' | 'sell'
  price: number
  capital: number
}

export class BacktestResult {
  constructor(
    public readonly backtestId: string,
    public readonly symbol: string,
    public readonly initialCapital: number,
    public readonly finalEquity: number,
    public readonly totalReturn: number,
    public readonly totalTrades: number,
    public readonly trades: Trade[],
    public readonly equityCurve: number[],
    public readonly metrics: Record<string, number>,
    public readonly createdAt: Date = new Date()
  ) {
    this.validate()
  }

  private validate(): void {
    if (this.initialCapital <= 0) {
      throw new Error('Initial capital must be positive')
    }
  }

  getReturnPercentage(): number {
    return this.totalReturn * 100
  }

  isProfitable(): boolean {
    return this.totalReturn > 0
  }
}
