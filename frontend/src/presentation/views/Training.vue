<template>
  <div class="training-page">
    <div class="page-header">
      <h2>Training</h2>
    </div>

    <TrainingForm @submit="handleSubmit" />

    <div class="training-jobs">
      <h3>Training Jobs</h3>
      <LoadingSpinner v-if="loading" />
      <TrainingJobs v-else :jobs="trainingJobs" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useTrainingStore } from '../stores/training.store'
import TrainingForm from '../components/training/TrainingForm.vue'
import TrainingJobs from '../components/training/TrainingJobs.vue'
import LoadingSpinner from '../components/common/LoadingSpinner.vue'

const trainingStore = useTrainingStore()

const trainingJobs = computed(() => trainingStore.trainingJobs)
const loading = computed(() => trainingStore.loading)

const handleSubmit = async (data: {
  X_train: number[][]
  y_train: number[]
  X_val?: number[][]
  y_val?: number[]
  model_types?: string[]
  hyperparameters?: Record<string, Record<string, unknown>>
}) => {
  await trainingStore.startTraining(data)
  await trainingStore.fetchJobs()
}

onMounted(() => {
  trainingStore.fetchJobs()
})
</script>

<style scoped>
.training-page {
  padding: 1rem;
}

.page-header {
  margin-bottom: 1.5rem;
}

.training-jobs {
  margin-top: 2rem;
}
</style>
