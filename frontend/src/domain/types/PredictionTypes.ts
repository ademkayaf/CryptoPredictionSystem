export type PredictionDirection = 'up' | 'down' | 'neutral'

export interface PredictionFilters {
  symbol?: string
  model_type?: string
  start_date?: string
  end_date?: string
  limit?: number
}
