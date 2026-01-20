<template>
  <Card class="filters-card">
    <template #title>Filters</template>
    <template #content>
      <div class="filters-form">
        <div class="filter-field">
          <label>Symbol</label>
          <InputText v-model="filters.symbol" placeholder="e.g., BTCUSDT" />
        </div>
        <div class="filter-field">
          <label>Signal Type</label>
          <Select
            v-model="filters.signal_type"
            :options="signalTypes"
            placeholder="Select type"
            showClear
          />
        </div>
        <Button label="Apply Filters" @click="applyFilters" />
      </div>
    </template>
  </Card>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Card from 'primevue/card'
import InputText from 'primevue/inputtext'
import Select from 'primevue/select'
import Button from 'primevue/button'
import type { SignalFilters } from '@/domain/types/SignalTypes'

const emit = defineEmits<{
  filter: [filters: SignalFilters]
}>()

const filters = ref<SignalFilters>({})
const signalTypes = ['buy', 'sell', 'hold']

const applyFilters = () => {
  emit('filter', { ...filters.value })
}
</script>

<style scoped>
.filters-card {
  margin-bottom: 1.5rem;
}

.filters-form {
  display: flex;
  gap: 1rem;
  align-items: flex-end;
}

.filter-field {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  flex: 1;
}

.filter-field label {
  font-weight: 500;
}
</style>
