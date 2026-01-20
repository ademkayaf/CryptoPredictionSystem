<template>
  <div class="empty-state">
    <i :class="icon" class="empty-icon" />
    <h3>{{ title }}</h3>
    <p>{{ message }}</p>
    <Button v-if="actionLabel" :label="actionLabel" @click="$emit('action')" />
  </div>
</template>

<script setup lang="ts">
import Button from 'primevue/button'

defineProps<{
  icon?: string
  title: string
  message: string
  actionLabel?: string
}>()

defineEmits<{
  action: []
}>()
</script>

<style scoped>
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 3rem;
  text-align: center;
  color: var(--text-color-secondary);
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  opacity: 0.5;
}

.empty-state h3 {
  margin-bottom: 0.5rem;
  color: var(--text-color);
}

.empty-state p {
  margin-bottom: 1.5rem;
}
</style>
