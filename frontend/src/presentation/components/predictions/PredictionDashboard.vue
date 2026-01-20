<template>
  <div class="prediction-dashboard">
    <div class="dashboard-grid">
      <Card v-for="prediction in predictions" :key="prediction.symbol" class="prediction-card">
        <template #title>{{ prediction.symbol }}</template>
        <template #content>
          <div class="prediction-content">
            <div class="prediction-direction">
              <i
                :class="
                  prediction.isBullish()
                    ? 'pi pi-arrow-up'
                    : prediction.isBearish()
                      ? 'pi pi-arrow-down'
                      : 'pi pi-minus'
                "
                :style="{
                  color: prediction.isBullish()
                    ? 'var(--green-500)'
                    : prediction.isBearish()
                      ? 'var(--red-500)'
                      : 'var(--gray-500)'
                }"
              />
              <span>{{ prediction.direction }}</span>
            </div>
            <div class="prediction-confidence">
              <ProgressBar :value="prediction.confidence * 100" />
              <span>{{ (prediction.confidence * 100).toFixed(1) }}%</span>
            </div>
            <div v-if="prediction.predictedPrice" class="prediction-price">
              Price: {{ formatCurrency(prediction.predictedPrice) }}
            </div>
          </div>
        </template>
      </Card>
    </div>
  </div>
</template>

<script setup lang="ts">
import Card from 'primevue/card'
import ProgressBar from 'primevue/progressbar'
import type { Prediction } from '@/domain/entities/Prediction'
import { formatCurrency } from '@/shared/utils/formatters'

defineProps<{
  predictions: Prediction[]
}>()
</script>

<style scoped>
.prediction-dashboard {
  padding: 1rem 0;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.prediction-card {
  min-height: 200px;
}

.prediction-content {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.prediction-direction {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1.25rem;
  font-weight: 600;
}

.prediction-confidence {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.prediction-price {
  font-size: 1.1rem;
  color: var(--text-color-secondary);
}
</style>
