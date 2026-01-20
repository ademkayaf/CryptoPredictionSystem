<template>
  <Card>
    <template #title>Backtest Results</template>
    <template #content>
      <div class="results-content">
        <div class="result-metric">
          <label>Total Return</label>
          <span :class="{ positive: result.isProfitable(), negative: !result.isProfitable() }">
            {{ formatPercentage(result.totalReturn) }}
          </span>
        </div>
        <div class="result-metric">
          <label>Final Equity</label>
          <span>{{ formatCurrency(result.finalEquity) }}</span>
        </div>
        <div class="result-metric">
          <label>Total Trades</label>
          <span>{{ result.totalTrades }}</span>
        </div>
      </div>
    </template>
  </Card>
</template>

<script setup lang="ts">
import Card from 'primevue/card'
import type { BacktestResult } from '@/domain/entities/BacktestResult'
import { formatCurrency, formatPercentage } from '@/shared/utils/formatters'

defineProps<{
  result: BacktestResult
}>()
</script>

<style scoped>
.results-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
}

.result-metric {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.result-metric label {
  font-weight: 500;
  color: var(--text-color-secondary);
}

.result-metric span {
  font-size: 1.5rem;
  font-weight: bold;
}

.result-metric span.positive {
  color: var(--green-500);
}

.result-metric span.negative {
  color: var(--red-500);
}
</style>
