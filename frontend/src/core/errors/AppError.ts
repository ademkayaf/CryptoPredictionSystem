export abstract class AppError extends Error {
  abstract statusCode: number
  abstract code: string

  constructor(message: string, public readonly details?: Record<string, unknown>) {
    super(message)
    this.name = this.constructor.name
    Object.setPrototypeOf(this, AppError.prototype)
  }
}

export class ValidationError extends AppError {
  statusCode = 400
  code = 'VALIDATION_ERROR'

  constructor(message: string, details?: Record<string, unknown>) {
    super(message, details)
  }
}

export class NotFoundError extends AppError {
  statusCode = 404
  code = 'NOT_FOUND'

  constructor(message: string = 'Resource not found', details?: Record<string, unknown>) {
    super(message, details)
  }
}

export class ApiError extends AppError {
  statusCode = 500
  code = 'API_ERROR'

  constructor(message: string, details?: Record<string, unknown>) {
    super(message, details)
  }
}

export class NetworkError extends AppError {
  statusCode = 0
  code = 'NETWORK_ERROR'

  constructor(message: string = 'Network error occurred', details?: Record<string, unknown>) {
    super(message, details)
  }
}
