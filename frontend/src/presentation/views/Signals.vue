<template>
  <div class="signals-page">
    <div class="page-header">
      <h2>Signals</h2>
      <Button label="Refresh" icon="pi pi-refresh" @click="refresh" />
    </div>

    <SignalFilters @filter="handleFilter" />

    <LoadingSpinner v-if="loading" />
    <ErrorMessage v-else-if="error" :error="error" />
    <SignalList v-else :signals="signals" />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import Button from 'primevue/button'
import { useSignalStore } from '../stores/signals.store'
import SignalList from '../components/signals/SignalList.vue'
import SignalFilters from '../components/signals/SignalFilters.vue'
import LoadingSpinner from '../components/common/LoadingSpinner.vue'
import ErrorMessage from '../components/common/ErrorMessage.vue'
import type { SignalFilters as SignalFiltersType } from '@/domain/types/SignalTypes'

const signalStore = useSignalStore()

const signals = computed(() => signalStore.signals)
const loading = computed(() => signalStore.loading)
const error = computed(() => signalStore.error)

const handleFilter = (filters: SignalFiltersType) => {
  signalStore.filterSignals(filters)
}

const refresh = () => {
  signalStore.fetchSignals()
}

onMounted(() => {
  signalStore.fetchSignals()
})
</script>

<style scoped>
.signals-page {
  padding: 1rem;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}
</style>
