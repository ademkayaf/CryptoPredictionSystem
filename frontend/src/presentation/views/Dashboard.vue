<template>
  <div class="dashboard">
    <h2>Dashboard</h2>
    <div class="dashboard-grid">
      <Card class="dashboard-card">
        <template #title>System Status</template>
        <template #content>
          <div class="status-content">
            <i class="pi pi-check-circle status-icon success" />
            <span>System is running</span>
          </div>
        </template>
      </Card>

      <Card class="dashboard-card">
        <template #title>Active Models</template>
        <template #content>
          <div class="stat-value">{{ activeModelsCount }}</div>
        </template>
      </Card>

      <Card class="dashboard-card">
        <template #title>Recent Signals</template>
        <template #content>
          <div class="stat-value">{{ recentSignalsCount }}</div>
        </template>
      </Card>

      <Card class="dashboard-card">
        <template #title>Total Predictions</template>
        <template #content>
          <div class="stat-value">{{ totalPredictionsCount }}</div>
        </template>
      </Card>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import Card from 'primevue/card'
import { useModelStore } from '../stores/models.store'
import { useSignalStore } from '../stores/signals.store'
import { usePredictionStore } from '../stores/predictions.store'

const modelStore = useModelStore()
const signalStore = useSignalStore()
const predictionStore = usePredictionStore()

const activeModelsCount = computed(() => modelStore.activeModels.length)
const recentSignalsCount = computed(() => signalStore.signals.length)
const totalPredictionsCount = computed(() => predictionStore.predictions.length)

onMounted(async () => {
  await Promise.all([
    modelStore.fetchModels(),
    signalStore.fetchSignals({ limit: 10 }),
    predictionStore.fetchPredictions({ limit: 10 })
  ])
})
</script>

<style scoped>
.dashboard {
  padding: 1rem;
}

.dashboard h2 {
  margin-bottom: 1.5rem;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
}

.dashboard-card {
  min-height: 150px;
}

.stat-value {
  font-size: 2rem;
  font-weight: bold;
  color: var(--primary-color);
}

.status-content {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.status-icon {
  font-size: 1.5rem;
}

.status-icon.success {
  color: var(--green-500);
}
</style>
