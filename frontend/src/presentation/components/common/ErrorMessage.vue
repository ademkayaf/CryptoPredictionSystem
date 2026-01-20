<template>
  <Message v-if="error" severity="error" :closable="false">
    <template #messageicon>
      <i class="pi pi-exclamation-triangle" />
    </template>
    <div>
      <strong>{{ error.message || 'An error occurred' }}</strong>
      <p v-if="error.details" class="error-details">
        {{ JSON.stringify(error.details) }}
      </p>
    </div>
  </Message>
</template>

<script setup lang="ts">
import Message from 'primevue/message'
import type { AppError } from '@/core/errors/AppError'

defineProps<{
  error: AppError | Error | null
}>()
</script>

<style scoped>
.error-details {
  margin-top: 0.5rem;
  font-size: 0.875rem;
  opacity: 0.8;
}
</style>
