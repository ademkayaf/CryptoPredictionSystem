<template>
  <header class="app-header">
    <div class="header-content">
      <div class="header-left">
        <h1 class="app-title">Crypto Prediction System</h1>
      </div>
      <div class="header-right">
        <Button
          :icon="isDark ? 'pi pi-sun' : 'pi pi-moon'"
          text
          rounded
          @click="toggleTheme"
          v-tooltip="isDark ? 'Light Mode' : 'Dark Mode'"
        />
      </div>
    </div>
  </header>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import Button from 'primevue/button'
import { useSettingsStore } from '../../stores/settings.store'

const settingsStore = useSettingsStore()
const isDark = ref(settingsStore.userSettings.theme === 'dark')

const toggleTheme = () => {
  isDark.value = !isDark.value
  settingsStore.updateSettings({ theme: isDark.value ? 'dark' : 'light' })
  document.documentElement.setAttribute('data-theme', isDark.value ? 'dark' : 'light')
}

onMounted(() => {
  document.documentElement.setAttribute('data-theme', isDark.value ? 'dark' : 'light')
})
</script>

<style scoped>
.app-header {
  background-color: var(--surface-section);
  border-bottom: 1px solid var(--surface-border);
  padding: 1rem 1.5rem;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.app-title {
  margin: 0;
  font-size: 1.5rem;
  font-weight: 600;
  color: var(--text-color);
}
</style>
