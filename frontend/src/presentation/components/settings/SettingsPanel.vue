<template>
  <Card>
    <template #title>Settings</template>
    <template #content>
      <div class="settings-content">
        <div class="setting-item">
          <label>Theme</label>
          <Select
            v-model="theme"
            :options="themes"
            @change="updateTheme"
          />
        </div>
        <div class="setting-item">
          <label>Polling Interval (ms)</label>
          <InputNumber v-model="pollingInterval" @update:modelValue="updatePollingInterval" />
        </div>
        <div class="setting-item">
          <label>Notifications</label>
          <InputSwitch v-model="notifications" @update:modelValue="updateNotifications" />
        </div>
      </div>
    </template>
  </Card>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import Card from 'primevue/card'
import Select from 'primevue/select'
import InputNumber from 'primevue/inputnumber'
import InputSwitch from 'primevue/inputswitch'
import { useSettingsStore } from '../../stores/settings.store'

const settingsStore = useSettingsStore()

const theme = ref(settingsStore.userSettings.theme)
const pollingInterval = ref(settingsStore.userSettings.pollingInterval)
const notifications = ref(settingsStore.userSettings.notifications)

const themes = ['light', 'dark']

const updateTheme = () => {
  settingsStore.updateSettings({ theme: theme.value })
  document.documentElement.setAttribute('data-theme', theme.value)
}

const updatePollingInterval = () => {
  settingsStore.updateSettings({ pollingInterval: pollingInterval.value })
}

const updateNotifications = () => {
  settingsStore.updateSettings({ notifications: notifications.value })
}

onMounted(() => {
  document.documentElement.setAttribute('data-theme', theme.value)
})
</script>

<style scoped>
.settings-content {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.setting-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.setting-item label {
  font-weight: 500;
}
</style>
