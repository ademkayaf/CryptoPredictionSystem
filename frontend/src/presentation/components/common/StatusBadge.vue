<template>
  <Tag :value="label" :severity="severity" />
</template>

<script setup lang="ts">
import Tag from 'primevue/tag'
import { computed } from 'vue'

const props = defineProps<{
  status: string
}>()

const severity = computed(() => {
  const statusMap: Record<string, 'success' | 'info' | 'warning' | 'danger'> = {
    active: 'success',
    completed: 'success',
    running: 'info',
    training: 'info',
    pending: 'warning',
    inactive: 'warning',
    failed: 'danger',
    cancelled: 'danger'
  }
  return statusMap[props.status.toLowerCase()] || 'info'
})

const label = computed(() => {
  return props.status.charAt(0).toUpperCase() + props.status.slice(1)
})
</script>
