<template>
  <Card>
    <template #title>Start Training</template>
    <template #content>
      <div class="training-form">
        <p>Training form will be implemented with proper data input fields.</p>
        <Button label="Start Training" @click="handleSubmit" />
      </div>
    </template>
  </Card>
</template>

<script setup lang="ts">
import Card from 'primevue/card'
import Button from 'primevue/button'

const emit = defineEmits<{
  submit: [data: {
    X_train: number[][]
    y_train: number[]
    X_val?: number[][]
    y_val?: number[]
    model_types?: string[]
    hyperparameters?: Record<string, Record<string, unknown>>
  }]
}>()

const handleSubmit = () => {
  // Placeholder - will be implemented with proper form
  emit('submit', {
    X_train: [[1, 2, 3]],
    y_train: [1],
    model_types: ['xgboost']
  })
}
</script>
