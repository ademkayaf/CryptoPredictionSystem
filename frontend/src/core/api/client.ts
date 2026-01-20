import axios, { AxiosInstance, AxiosError, AxiosRequestConfig } from 'axios'
import type { ApiError, ApiResponse, ApiRequestConfig as CustomApiRequestConfig } from './types'
import { ErrorHandler } from '../errors/ErrorHandler'
import { env } from '../config/env'
import { API_TIMEOUT } from '../config/constants'

export class ApiClient {
  private client: AxiosInstance

  constructor(baseURL: string = env.API_BASE_URL) {
    this.client = axios.create({
      baseURL,
      timeout: API_TIMEOUT,
      headers: {
        'Content-Type': 'application/json'
      }
    })

    this.setupInterceptors()
  }

  private setupInterceptors(): void {
    // Request interceptor
    this.client.interceptors.request.use(
      (config) => {
        // Add auth token, logging, etc. in the future
        return config
      },
      (error) => Promise.reject(error)
    )

    // Response interceptor
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError<ApiError>) => {
        ErrorHandler.handle(error)
        return Promise.reject(error)
      }
    )
  }

  async get<T>(url: string, config?: CustomApiRequestConfig): Promise<T> {
    const axiosConfig: AxiosRequestConfig = {
      params: config?.params,
      headers: config?.headers,
      timeout: config?.timeout
    }
    const response = await this.client.get<ApiResponse<T>>(url, axiosConfig)
    return response.data.data || (response.data as unknown as T)
  }

  async post<T>(url: string, data?: unknown, config?: CustomApiRequestConfig): Promise<T> {
    const axiosConfig: AxiosRequestConfig = {
      headers: config?.headers,
      timeout: config?.timeout
    }
    const response = await this.client.post<ApiResponse<T>>(url, data, axiosConfig)
    return response.data.data || (response.data as unknown as T)
  }

  async put<T>(url: string, data?: unknown, config?: CustomApiRequestConfig): Promise<T> {
    const axiosConfig: AxiosRequestConfig = {
      headers: config?.headers,
      timeout: config?.timeout
    }
    const response = await this.client.put<ApiResponse<T>>(url, data, axiosConfig)
    return response.data.data || (response.data as unknown as T)
  }

  async delete<T>(url: string, config?: CustomApiRequestConfig): Promise<T> {
    const axiosConfig: AxiosRequestConfig = {
      params: config?.params,
      headers: config?.headers,
      timeout: config?.timeout
    }
    const response = await this.client.delete<ApiResponse<T>>(url, axiosConfig)
    return response.data.data || (response.data as unknown as T)
  }
}
