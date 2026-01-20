import type { BacktestResultDTO } from '@/application/dto/BacktestDTO'
import { BacktestResult, type Trade } from '@/domain/entities/BacktestResult'

export class BacktestMapper {
  static toDomain(dto: BacktestResultDTO): BacktestResult {
    const trades: Trade[] = dto.trades.map((trade) => ({
      date: new Date(trade.date),
      action: trade.action as 'buy' | 'sell',
      price: trade.price,
      capital: trade.capital
    }))

    return new BacktestResult(
      dto.backtest_id,
      dto.symbol,
      dto.initial_capital,
      dto.final_equity,
      dto.total_return,
      dto.total_trades,
      trades,
      dto.equity_curve,
      dto.metrics
    )
  }
}
