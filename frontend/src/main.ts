import { createApp } from 'vue'
import PrimeVue from 'primevue/config'
import Aura from '@primevue/themes/aura'
import { definePreset } from '@primevue/themes'
import ToastService from 'primevue/toastservice'
import router from './router'
import App from './App.vue'
// Configurar Axios com interceptors JWT
import './utils/axios'
// Ordem crítica: Tailwind antes do PrimeIcons
import './style.css'
import 'primeicons/primeicons.css'

// Customizar preset do Aura para dark mode
const AuraDark = definePreset(Aura, {
    semantic: {
        primary: {
            50: '{indigo.50}',
            100: '{indigo.100}',
            200: '{indigo.200}',
            300: '{indigo.300}',
            400: '{indigo.400}',
            500: '{indigo.500}',
            600: '{indigo.600}',
            700: '{indigo.700}',
            800: '{indigo.800}',
            900: '{indigo.900}',
            950: '{indigo.950}'
        }
    }
})

const app = createApp(App)
app.use(PrimeVue, {
    theme: {
        preset: AuraDark,
        options: {
            darkModeSelector: '.dark-mode'
        }
    }
})
app.use(ToastService)
app.use(router)
app.mount('#app')
