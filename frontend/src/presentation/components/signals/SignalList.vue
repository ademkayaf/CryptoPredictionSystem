<template>
  <DataTable :value="signals" :paginator="true" :rows="20" :loading="false">
    <Column field="symbol" header="Symbol" sortable />
    <Column field="signalType" header="Type" sortable>
      <template #body="{ data }">
        <StatusBadge :status="data.signalType" />
      </template>
    </Column>
    <Column field="price" header="Price" sortable>
      <template #body="{ data }">
        {{ formatCurrency(data.price) }}
      </template>
    </Column>
    <Column field="confidence" header="Confidence" sortable>
      <template #body="{ data }">
        <ProgressBar :value="(data.confidence || 0) * 100" />
      </template>
    </Column>
    <Column field="timestamp" header="Time" sortable>
      <template #body="{ data }">
        {{ formatDate(data.timestamp) }}
      </template>
    </Column>
  </DataTable>
</template>

<script setup lang="ts">
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import ProgressBar from 'primevue/progressbar'
import StatusBadge from '../common/StatusBadge.vue'
import type { Signal } from '@/domain/entities/Signal'
import { formatCurrency, formatDate } from '@/shared/utils/formatters'

defineProps<{
  signals: Signal[]
}>()
</script>
