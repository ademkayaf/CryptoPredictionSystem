import type { IRealtimeService, RealtimeOptions } from '@/domain/interfaces/services/IRealtimeService'

export class RealtimeService implements IRealtimeService {
  private intervals = new Map<string, number>()
  private sseConnections = new Map<string, EventSource>()

  subscribe(
    key: string,
    callback: () => Promise<void>,
    options?: RealtimeOptions
  ): void {
    // Clean up existing subscription
    this.unsubscribe(key)

    if (options?.enabled === false) {
      return
    }

    const interval = options?.interval || 5000

    // Initial call
    callback().catch(console.error)

    // Set up polling
    const intervalId = window.setInterval(() => {
      // Check if page is visible
      if (document.visibilityState === 'visible') {
        callback().catch(console.error)
      }
    }, interval)

    this.intervals.set(key, intervalId)
  }

  subscribeSSE(key: string, url: string, onMessage: (data: unknown) => void): void {
    // Clean up existing subscription
    this.unsubscribe(key)

    const eventSource = new EventSource(url)

    eventSource.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data)
        onMessage(data)
      } catch (error) {
        console.error('Failed to parse SSE message', error)
      }
    }

    eventSource.onerror = (error) => {
      console.error('SSE connection error', error)
      eventSource.close()
      this.sseConnections.delete(key)
    }

    this.sseConnections.set(key, eventSource)
  }

  unsubscribe(key: string): void {
    const intervalId = this.intervals.get(key)
    if (intervalId) {
      clearInterval(intervalId)
      this.intervals.delete(key)
    }

    const eventSource = this.sseConnections.get(key)
    if (eventSource) {
      eventSource.close()
      this.sseConnections.delete(key)
    }
  }

  isSubscribed(key: string): boolean {
    return this.intervals.has(key) || this.sseConnections.has(key)
  }
}
