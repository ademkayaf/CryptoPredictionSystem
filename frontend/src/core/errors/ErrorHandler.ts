import { AxiosError } from 'axios'
import type { ApiError as ApiErrorType } from '../api/types'
import { AppError, ValidationError, NotFoundError, ApiError, NetworkError } from './AppError'

export class ErrorHandler {
  static handle(error: unknown): AppError {
    if (error instanceof AppError) {
      return error
    }

    if (error instanceof AxiosError) {
      return this.handleAxiosError(error)
    }

    if (error instanceof Error) {
      return new ApiError(error.message, { originalError: error })
    }

    return new ApiError('An unknown error occurred', { originalError: error })
  }

  private static handleAxiosError(error: AxiosError<ApiErrorType>): AppError {
    if (!error.response) {
      return new NetworkError('Network request failed', { originalError: error })
    }

    const { status, data } = error.response

    switch (status) {
      case 400:
        return new ValidationError(
          data?.message || 'Validation error',
          data?.details || { originalError: error }
        )
      case 404:
        return new NotFoundError(data?.message || 'Resource not found', {
          originalError: error
        })
      case 500:
      default:
        return new ApiError(data?.message || 'API error occurred', {
          statusCode: status,
          originalError: error
        })
    }
  }
}
