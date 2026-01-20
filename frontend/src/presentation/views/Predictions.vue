<template>
  <div class="predictions-page">
    <div class="page-header">
      <h2>Predictions</h2>
      <Button label="Create Prediction" icon="pi pi-plus" @click="showCreateDialog = true" />
    </div>

    <LoadingSpinner v-if="loading" />
    <ErrorMessage v-else-if="error" :error="error" />
    <PredictionDashboard v-else :predictions="predictions" />
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted } from 'vue'
import Button from 'primevue/button'
import { usePredictionStore } from '../stores/predictions.store'
import PredictionDashboard from '../components/predictions/PredictionDashboard.vue'
import LoadingSpinner from '../components/common/LoadingSpinner.vue'
import ErrorMessage from '../components/common/ErrorMessage.vue'

const predictionStore = usePredictionStore()
const showCreateDialog = ref(false)

const predictions = computed(() => predictionStore.predictions)
const loading = computed(() => predictionStore.loading)
const error = computed(() => predictionStore.error)

onMounted(() => {
  predictionStore.fetchPredictions()
})
</script>

<style scoped>
.predictions-page {
  padding: 1rem;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}
</style>
