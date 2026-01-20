<template>
  <div class="models-page">
    <div class="page-header">
      <h2>Models</h2>
      <Button label="Refresh" icon="pi pi-refresh" @click="refresh" />
    </div>

    <LoadingSpinner v-if="loading" />
    <ErrorMessage v-else-if="error" :error="error" />
    <ModelList v-else :models="models" @deploy="handleDeploy" />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import Button from 'primevue/button'
import { useModelStore } from '../stores/models.store'
import ModelList from '../components/models/ModelList.vue'
import LoadingSpinner from '../components/common/LoadingSpinner.vue'
import ErrorMessage from '../components/common/ErrorMessage.vue'

const modelStore = useModelStore()

const models = computed(() => modelStore.models)
const loading = computed(() => modelStore.loading)
const error = computed(() => modelStore.error)

const handleDeploy = async (modelId: string) => {
  await modelStore.deployModel(modelId, true)
}

const refresh = () => {
  modelStore.fetchModels()
}

onMounted(() => {
  modelStore.fetchModels()
})
</script>

<style scoped>
.models-page {
  padding: 1rem;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}
</style>
