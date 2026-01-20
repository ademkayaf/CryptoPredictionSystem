export interface NotificationOptions {
  title: string
  body: string
  icon?: string
  badge?: string
  tag?: string
  requireInteraction?: boolean
}

export interface INotificationService {
  show(options: NotificationOptions): void
  requestPermission(): Promise<NotificationPermission>
  hasPermission(): boolean
}
