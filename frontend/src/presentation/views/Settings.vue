<template>
  <div class="settings-page">
    <h2>Settings</h2>
    <SettingsPanel />
  </div>
</template>

<script setup lang="ts">
import SettingsPanel from '../components/settings/SettingsPanel.vue'
</script>

<style scoped>
.settings-page {
  padding: 1rem;
}
</style>
