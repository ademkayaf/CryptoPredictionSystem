export interface ApiResponse<T> {
  data: T
  message?: string
  status?: number
}

export interface ApiError {
  message: string
  code?: string
  statusCode: number
  details?: Record<string, unknown>
}

export interface ApiRequestConfig {
  params?: Record<string, unknown>
  headers?: Record<string, string>
  timeout?: number
}
