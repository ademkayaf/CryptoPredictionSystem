export interface RealtimeOptions {
  interval?: number
  enabled?: boolean
}

export interface IRealtimeService {
  subscribe(
    key: string,
    callback: () => Promise<void>,
    options?: RealtimeOptions
  ): void
  subscribeSSE(key: string, url: string, onMessage: (data: unknown) => void): void
  unsubscribe(key: string): void
  isSubscribed(key: string): boolean
}
