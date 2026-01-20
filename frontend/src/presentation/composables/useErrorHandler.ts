import { ref } from 'vue'
import { ErrorHandler } from '@/core/errors/ErrorHandler'
import { AppError } from '@/core/errors/AppError'

export function useErrorHandler() {
  const error = ref<AppError | null>(null)

  const handleError = (err: unknown) => {
    const appError = ErrorHandler.handle(err)
    error.value = appError
    return appError
  }

  const clearError = () => {
    error.value = null
  }

  return {
    error,
    handleError,
    clearError
  }
}
