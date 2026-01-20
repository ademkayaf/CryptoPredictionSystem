import { z } from 'zod'

export const signalSchema = z.object({
  symbol: z.string().min(1),
  signal_type: z.enum(['buy', 'sell', 'hold']),
  price: z.number().positive(),
  timestamp: z.string().datetime(),
  confidence: z.number().min(0).max(1).optional()
})

export const predictionSchema = z.object({
  symbol: z.string().min(1),
  signal_type: z.string(),
  confidence: z.number().min(0).max(1),
  predicted_direction: z.string(),
  predicted_price: z.number().optional(),
  ensemble_method: z.string().optional()
})

export const modelInfoSchema = z.object({
  model_id: z.string(),
  model_type: z.string(),
  version: z.string(),
  status: z.string(),
  is_active: z.boolean(),
  weight: z.number(),
  performance_metrics: z.record(z.unknown())
})

export const trainingRequestSchema = z.object({
  X_train: z.array(z.array(z.number())),
  y_train: z.array(z.number()),
  X_val: z.array(z.array(z.number())).optional(),
  y_val: z.array(z.number()).optional(),
  model_types: z.array(z.string()).optional(),
  hyperparameters: z.record(z.unknown()).optional()
})

export const backtestRequestSchema = z.object({
  symbol: z.string().min(1),
  start_date: z.string().datetime(),
  end_date: z.string().datetime(),
  initial_capital: z.number().positive().optional()
})
