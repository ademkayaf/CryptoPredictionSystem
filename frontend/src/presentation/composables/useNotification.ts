import { ref, onMounted } from 'vue'
import type { INotificationService, NotificationOptions } from '@/domain/interfaces/services/INotificationService'
import { NotificationService } from '@/infrastructure/services/NotificationService'

export function useNotification() {
  const notificationService: INotificationService = new NotificationService()
  const permission = ref<NotificationPermission>('default')

  const requestPermission = async () => {
    permission.value = await notificationService.requestPermission()
    return permission.value
  }

  const show = (options: NotificationOptions) => {
    notificationService.show(options)
  }

  onMounted(async () => {
    if ('Notification' in window) {
      permission.value = Notification.permission
    }
  })

  return {
    permission,
    hasPermission: () => notificationService.hasPermission(),
    requestPermission,
    show
  }
}
