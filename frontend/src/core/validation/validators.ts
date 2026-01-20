import { z } from 'zod'
import type { ZodSchema } from 'zod'
import { ValidationError } from '../errors/AppError'

export function validate<T>(schema: ZodSchema<T>, data: unknown): T {
  try {
    return schema.parse(data)
  } catch (error) {
    if (error instanceof z.ZodError) {
      throw new ValidationError('Validation failed', {
        errors: error.errors
      })
    }
    throw error
  }
}

export function validateAsync<T>(schema: ZodSchema<T>, data: unknown): Promise<T> {
  return Promise.resolve(validate(schema, data))
}
