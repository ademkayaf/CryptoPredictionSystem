export interface BacktestRequestDTO {
  symbol: string
  start_date: string
  end_date: string
  initial_capital?: number
}

export interface BacktestResultDTO {
  backtest_id: string
  symbol: string
  initial_capital: number
  final_equity: number
  total_return: number
  total_trades: number
  trades: Array<{
    date: string
    action: string
    price: number
    capital: number
  }>
  equity_curve: number[]
  metrics: Record<string, number>
}
