export interface PredictionDTO {
  symbol: string
  signal_type: string
  confidence: number
  predicted_direction: string
  predicted_price?: number
  ensemble_method?: string
  model_type?: string
  timestamp?: string
}
