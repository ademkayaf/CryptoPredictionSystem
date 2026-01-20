import { defineStore } from 'pinia'
import { ref, readonly } from 'vue'
import { StorageService } from '@/infrastructure/services/StorageService'

export interface UserSettings {
  theme: 'light' | 'dark'
  pollingInterval: number
  notifications: boolean
}

export interface SystemSettings {
  apiBaseUrl: string
  timeout: number
}

const defaultUserSettings: UserSettings = {
  theme: 'light',
  pollingInterval: 5000,
  notifications: false
}

const defaultSystemSettings: SystemSettings = {
  apiBaseUrl: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  timeout: 30000
}

export const useSettingsStore = defineStore('settings', () => {
  const storage = new StorageService()
  const SETTINGS_KEY = 'user_settings'
  const SYSTEM_SETTINGS_KEY = 'system_settings'

  const userSettings = ref<UserSettings>(
    storage.get<UserSettings>(SETTINGS_KEY) || defaultUserSettings
  )
  const systemSettings = ref<SystemSettings>(
    storage.get<SystemSettings>(SYSTEM_SETTINGS_KEY) || defaultSystemSettings
  )

  const updateSettings = (settings: Partial<UserSettings>) => {
    userSettings.value = { ...userSettings.value, ...settings }
    storage.set(SETTINGS_KEY, userSettings.value)
  }

  const updateSystemSettings = (settings: Partial<SystemSettings>) => {
    systemSettings.value = { ...systemSettings.value, ...settings }
    storage.set(SYSTEM_SETTINGS_KEY, systemSettings.value)
  }

  const resetSettings = () => {
    userSettings.value = defaultUserSettings
    systemSettings.value = defaultSystemSettings
    storage.remove(SETTINGS_KEY)
    storage.remove(SYSTEM_SETTINGS_KEY)
  }

  return {
    userSettings: readonly(userSettings),
    systemSettings: readonly(systemSettings),
    updateSettings,
    updateSystemSettings,
    resetSettings
  }
})
