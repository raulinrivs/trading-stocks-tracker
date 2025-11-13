<template>
  <div class="bg-surface-0 dark:bg-surface-900 px-4 py-6 sm:px-8 shadow-lg border-b-4 border-primary-500">
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-surface-900 dark:text-surface-0 text-2xl sm:text-3xl font-bold flex items-center gap-3">
        <i class="pi pi-chart-line text-primary-500"></i> 
        Ações - Gerenciar Transações
      </h1>
      
      <div v-if="user" class="flex items-center gap-6">
        <div class="text-right">
          <p class="text-sm text-surface-600 dark:text-surface-400">Saldo Disponível</p>
          <p class="text-2xl font-bold text-green-600 dark:text-green-400">{{ formatCurrency(user.balance) }}</p>
        </div>
        <div class="flex items-center gap-3">
          <div class="text-right">
            <p class="text-sm font-semibold text-surface-700 dark:text-surface-200">{{ user.username }}</p>
            <p class="text-xs text-surface-500 dark:text-surface-400">{{ user.email }}</p>
          </div>
          
          <!-- Toggle Dark Mode -->
          <Button 
            :icon="isDarkMode ? 'pi pi-sun' : 'pi pi-moon'" 
            rounded 
            outlined
            severity="secondary"
            @click="toggleDarkMode"
            v-tooltip.bottom="isDarkMode ? 'Modo Claro' : 'Modo Escuro'"
          />
          
          <Button 
            icon="pi pi-sign-out" 
            rounded 
            severity="danger"
            outlined
            @click="handleLogout"
            v-tooltip.bottom="'Sair'"
          />
        </div>
      </div>
    </div>
    
    <div class="flex flex-wrap gap-4">
      <router-link to="/transactions" custom v-slot="{ navigate, isActive }">
        <Button 
          label="Transações" 
          icon="pi pi-list" 
          :class="{ 'p-button-outlined': !isActive }"
          @click="navigate" 
        />
      </router-link>
      <router-link to="/new-transaction" custom v-slot="{ navigate, isActive }">
        <Button 
          label="Nova Transação" 
          icon="pi pi-plus" 
          :class="{ 'p-button-outlined': !isActive }"
          @click="navigate" 
        />
      </router-link>
      <router-link to="/positions" custom v-slot="{ navigate, isActive }">
        <Button 
          label="Posições" 
          icon="pi pi-wallet" 
          :class="{ 'p-button-outlined': !isActive }"
          @click="navigate" 
        />
      </router-link>
      <router-link to="/settings" custom v-slot="{ navigate, isActive }">
        <Button 
          label="Configurações" 
          icon="pi pi-cog" 
          :class="{ 'p-button-outlined': !isActive }"
          @click="navigate"
          v-tooltip.bottom="'Configurações do Sistema'" 
        />
      </router-link>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import axios from '../utils/axios'
import Button from 'primevue/button'
import { useDarkMode } from '../composables/useDarkMode'

const router = useRouter()
const route = useRoute()
const user = ref<any>(null)
const { isDarkMode, toggleDarkMode, initDarkMode } = useDarkMode()

const fetchUser = async () => {
  try {
    const response = await axios.get('/api/auth/me/')
    user.value = response.data
  } catch (error) {
    console.error('Erro ao buscar usuário:', error)
  }
}

const handleLogout = () => {
  localStorage.removeItem('access_token')
  localStorage.removeItem('refresh_token')
  user.value = null
  router.push('/login')
}

const formatCurrency = (value: any) => {
  if (!value) return 'R$ 0,00'
  return parseFloat(value).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

// Atualizar usuário quando a rota mudar
watch(() => route.path, (newPath) => {
  if (newPath !== '/login' && !user.value) {
    fetchUser()
  }
})

onMounted(() => {
  initDarkMode()
  if (route.path !== '/login') {
    fetchUser()
  }
})
</script>
