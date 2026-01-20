export interface ModelDTO {
  model_id: string
  model_type: string
  version: string
  status: string
  is_active: boolean
  weight: number
  performance_metrics: Record<string, unknown>
}
