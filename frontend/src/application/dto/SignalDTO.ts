export interface SignalDTO {
  symbol: string
  signal_type: string
  price: number
  timestamp: string
  confidence?: number
  source?: string
  metadata?: Record<string, unknown>
}
