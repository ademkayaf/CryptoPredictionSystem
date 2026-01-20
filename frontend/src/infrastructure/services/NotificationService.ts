import type {
  INotificationService,
  NotificationOptions
} from '@/domain/interfaces/services/INotificationService'

export class NotificationService implements INotificationService {
  show(options: NotificationOptions): void {
    if (!this.hasPermission()) {
      console.warn('Notification permission not granted')
      return
    }

    new Notification(options.title, {
      body: options.body,
      icon: options.icon,
      badge: options.badge,
      tag: options.tag,
      requireInteraction: options.requireInteraction
    })
  }

  async requestPermission(): Promise<NotificationPermission> {
    if (!('Notification' in window)) {
      return 'denied'
    }

    if (Notification.permission === 'default') {
      return await Notification.requestPermission()
    }

    return Notification.permission
  }

  hasPermission(): boolean {
    return 'Notification' in window && Notification.permission === 'granted'
  }
}
