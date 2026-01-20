<template>
  <Card>
    <template #title>Run Backtest</template>
    <template #content>
      <div class="backtest-form">
        <div class="form-field">
          <label>Symbol</label>
          <InputText v-model="formData.symbol" placeholder="e.g., BTCUSDT" />
        </div>
        <div class="form-field">
          <label>Start Date</label>
          <Calendar v-model="formData.startDate" />
        </div>
        <div class="form-field">
          <label>End Date</label>
          <Calendar v-model="formData.endDate" />
        </div>
        <div class="form-field">
          <label>Initial Capital</label>
          <InputNumber v-model="formData.initialCapital" />
        </div>
        <Button label="Run Backtest" @click="handleSubmit" />
      </div>
    </template>
  </Card>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Card from 'primevue/card'
import InputText from 'primevue/inputtext'
import InputNumber from 'primevue/inputnumber'
import Calendar from 'primevue/calendar'
import Button from 'primevue/button'

const emit = defineEmits<{
  submit: [request: { symbol: string; startDate: Date; endDate: Date; initialCapital?: number }]
}>()

const formData = ref({
  symbol: '',
  startDate: new Date(),
  endDate: new Date(),
  initialCapital: 10000
})

const handleSubmit = () => {
  emit('submit', {
    symbol: formData.value.symbol,
    startDate: formData.value.startDate as Date,
    endDate: formData.value.endDate as Date,
    initialCapital: formData.value.initialCapital
  })
}
</script>

<style scoped>
.backtest-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.form-field {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}
</style>
