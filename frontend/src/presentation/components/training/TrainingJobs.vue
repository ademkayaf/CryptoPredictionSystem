<template>
  <DataTable :value="jobs" :paginator="true" :rows="10">
    <Column field="jobId" header="Job ID" />
    <Column field="status" header="Status" sortable>
      <template #body="{ data }">
        <StatusBadge :status="data.status" />
      </template>
    </Column>
    <Column field="modelTypes" header="Models">
      <template #body="{ data }">
        {{ data.modelTypes.join(', ') }}
      </template>
    </Column>
    <Column field="progress" header="Progress">
      <template #body="{ data }">
        <ProgressBar :value="data.progress" />
      </template>
    </Column>
    <Column field="createdAt" header="Created">
      <template #body="{ data }">
        {{ formatDate(data.createdAt) }}
      </template>
    </Column>
  </DataTable>
</template>

<script setup lang="ts">
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import ProgressBar from 'primevue/progressbar'
import StatusBadge from '../common/StatusBadge.vue'
import type { TrainingJob } from '@/domain/entities/TrainingJob'
import { formatDate } from '@/shared/utils/formatters'

defineProps<{
  jobs: TrainingJob[]
}>()
</script>
