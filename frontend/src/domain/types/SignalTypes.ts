export type SignalType = 'buy' | 'sell' | 'hold'

export interface SignalFilters {
  symbol?: string
  signal_type?: SignalType
  start_date?: string
  end_date?: string
  limit?: number
}
