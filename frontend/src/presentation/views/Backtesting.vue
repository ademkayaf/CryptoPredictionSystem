<template>
  <div class="backtesting-page">
    <div class="page-header">
      <h2>Backtesting</h2>
    </div>

    <BacktestForm @submit="handleSubmit" />

    <div v-if="currentResult" class="backtest-results">
      <h3>Results</h3>
      <BacktestResults :result="currentResult" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useBacktestingStore } from '../stores/backtesting.store'
import BacktestForm from '../components/backtesting/BacktestForm.vue'
import BacktestResults from '../components/backtesting/BacktestResults.vue'

const backtestingStore = useBacktestingStore()

const currentResult = computed(() => backtestingStore.currentResult)

const handleSubmit = async (request: {
  symbol: string
  startDate: Date
  endDate: Date
  initialCapital?: number
}) => {
  await backtestingStore.runBacktest(request)
}
</script>

<style scoped>
.backtesting-page {
  padding: 1rem;
}

.page-header {
  margin-bottom: 1.5rem;
}

.backtest-results {
  margin-top: 2rem;
}
</style>
