export type ModelType = 'lstm' | 'xgboost' | 'random_forest' | 'lightgbm' | 'prophet' | 'transformer'

export type ModelStatus = 'training' | 'active' | 'inactive' | 'archived' | 'failed'

export interface ModelFilters {
  model_type?: ModelType
  status?: ModelStatus
  is_active?: boolean
}
