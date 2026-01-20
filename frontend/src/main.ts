import { createApp } from 'vue'
import App from './App.vue'
import router from './presentation/router'
import pinia from './presentation/plugins/pinia'
import PrimeVue from './presentation/plugins/primevue'

const app = createApp(App)

app.use(pinia)
app.use(router)
app.use(PrimeVue)

app.mount('#app')
