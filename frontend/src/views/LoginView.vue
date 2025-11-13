<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-primary-500 to-purple-600 dark:from-surface-950 dark:to-surface-900 px-4">
    <Card class="w-full max-w-md bg-surface-0 dark:bg-surface-800">
      <template #header>
        <div class="text-center py-6">
          <i class="pi pi-chart-line text-5xl text-primary-500 mb-4"></i>
          <h2 class="text-2xl font-bold text-surface-900 dark:text-surface-0">Ações - Login</h2>
          <p class="text-surface-600 dark:text-surface-400 mt-2">Entre com suas credenciais</p>
        </div>
      </template>
      
      <template #content>
        <form @submit.prevent="handleLogin" class="flex flex-col gap-6">
          <div class="flex flex-col gap-2">
            <label for="username" class="font-semibold text-surface-700 dark:text-surface-200">Usuário</label>
            <InputText 
              id="username"
              v-model="form.username" 
              placeholder="Digite seu usuário"
              required
              :disabled="loading"
              class="w-full"
            />
          </div>

          <div class="flex flex-col gap-2">
            <label for="password" class="font-semibold text-surface-700 dark:text-surface-200">Senha</label>
            <Password 
              id="password"
              v-model="form.password" 
              placeholder="Digite sua senha"
              :feedback="false"
              toggleMask
              required
              :disabled="loading"
              class="w-full"
            />
          </div>

          <Message v-if="error" severity="error" :closable="false">
            {{ error }}
          </Message>

          <Button 
            type="submit" 
            label="Entrar" 
            icon="pi pi-sign-in"
            :loading="loading"
            class="w-full"
          />
        </form>
      </template>
      
      <template #footer>
        <div class="text-center text-sm text-surface-600 dark:text-surface-400">
          <p>Usuário padrão: <strong class="text-surface-900 dark:text-surface-0">admin</strong></p>
          <p>Senha: <strong class="text-surface-900 dark:text-surface-0">admin123</strong></p>
        </div>
      </template>
    </Card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from '../utils/axios'
import Card from 'primevue/card'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'
import Message from 'primevue/message'

const router = useRouter()
const form = ref({ username: '', password: '' })
const loading = ref(false)
const error = ref('')

const handleLogin = async () => {
  loading.value = true
  error.value = ''
  
  try {
    const response = await axios.post('/api/auth/login/', form.value)
    
    // Armazenar tokens no localStorage
    localStorage.setItem('access_token', response.data.access)
    localStorage.setItem('refresh_token', response.data.refresh)
    
    // Redirecionar para transactions
    router.push('/transactions')
  } catch (err: any) {
    console.error('Erro no login:', err)
    error.value = err.response?.data?.detail || 'Usuário ou senha inválidos'
  } finally {
    loading.value = false
  }
}
</script>
