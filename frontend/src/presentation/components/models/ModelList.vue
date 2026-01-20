<template>
  <DataTable :value="models" :paginator="true" :rows="10">
    <Column field="modelType" header="Type" sortable />
    <Column field="version" header="Version" sortable />
    <Column field="status" header="Status" sortable>
      <template #body="{ data }">
        <StatusBadge :status="data.status" />
      </template>
    </Column>
    <Column field="isActive" header="Active" sortable>
      <template #body="{ data }">
        <i :class="data.isActive ? 'pi pi-check' : 'pi pi-times'" />
      </template>
    </Column>
    <Column field="weight" header="Weight" sortable>
      <template #body="{ data }">
        {{ (data.weight * 100).toFixed(1) }}%
      </template>
    </Column>
    <Column header="Actions">
      <template #body="{ data }">
        <Button
          v-if="!data.isActive"
          label="Deploy"
          size="small"
          @click="$emit('deploy', data.modelId)"
        />
      </template>
    </Column>
  </DataTable>
</template>

<script setup lang="ts">
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Button from 'primevue/button'
import StatusBadge from '../common/StatusBadge.vue'
import type { Model } from '@/domain/entities/Model'

defineProps<{
  models: Model[]
}>()

defineEmits<{
  deploy: [modelId: string]
}>()
</script>
