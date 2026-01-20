<template>
  <aside class="app-sidebar">
    <Menu :model="menuItems" />
  </aside>
</template>

<script setup lang="ts">
import { h } from 'vue'
import Menu from 'primevue/menu'
import { useRouter } from 'vue-router'
import type { MenuItem } from 'primevue/menuitem'

const router = useRouter()

const menuItems: MenuItem[] = [
  {
    label: 'Dashboard',
    icon: 'pi pi-home',
    command: () => router.push('/')
  },
  {
    label: 'Signals',
    icon: 'pi pi-bell',
    command: () => router.push('/signals')
  },
  {
    label: 'Predictions',
    icon: 'pi pi-chart-line',
    command: () => router.push('/predictions')
  },
  {
    label: 'Models',
    icon: 'pi pi-cog',
    command: () => router.push('/models')
  },
  {
    label: 'Training',
    icon: 'pi pi-play',
    command: () => router.push('/training')
  },
  {
    label: 'Backtesting',
    icon: 'pi pi-chart-bar',
    command: () => router.push('/backtesting')
  },
  {
    label: 'Settings',
    icon: 'pi pi-sliders-h',
    command: () => router.push('/settings')
  }
]
</script>

<style scoped>
.app-sidebar {
  width: 250px;
  background-color: var(--surface-section);
  border-right: 1px solid var(--surface-border);
  padding: 1rem 0;
}
</style>
