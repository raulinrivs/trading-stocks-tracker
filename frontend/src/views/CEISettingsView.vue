<template>
  <MainLayout>
    <div>
      <h2 class="mb-6 text-surface-900 dark:text-surface-0 text-xl font-semibold flex items-center gap-2">
        <i class="pi pi-cog"></i> Configurações
      </h2>
      
      <Card class="max-w-2xl">
        <template #content>
          <div class="flex flex-col gap-6">
            <!-- Informações -->
            <div class="bg-primary-50 dark:bg-surface-800 border-l-4 border-primary-500 p-4 rounded">
              <div class="flex items-start gap-3">
                <i class="pi pi-info-circle text-primary-500 text-xl"></i>
                <div class="text-sm text-surface-700 dark:text-surface-200">
                  <p class="font-semibold mb-2">Configurações do Sistema</p>
                  <p>
                    Esta página será utilizada futuramente para configurações gerais do sistema.
                  </p>
                </div>
              </div>
            </div>

            <!-- Status da Configuração CEI -->
            <div v-if="hasCredentials" class="flex items-center gap-3 p-4 bg-green-50 dark:bg-green-900/20 rounded-lg">
              <i class="pi pi-check-circle text-green-600 dark:text-green-400 text-2xl"></i>
              <div>
                <p class="font-semibold text-green-800 dark:text-green-300">Credenciais CEI configuradas</p>
                <p class="text-sm text-green-700 dark:text-green-400">CPF: {{ formatCPF(ceiCpf) }}</p>
              </div>
            </div>

            <!-- Formulário CEI -->
            <div class="border border-surface-200 dark:border-surface-700 rounded-lg p-4">
              <h3 class="font-semibold text-surface-900 dark:text-surface-0 mb-4">Credenciais CEI</h3>
              
              <form @submit.prevent="saveCredentials" class="flex flex-col gap-4">
                <div class="flex flex-col gap-2">
                  <label for="cpf" class="font-semibold text-surface-700 dark:text-surface-200 text-sm">
                    CPF (usado no CEI)
                  </label>
                  <InputMask
                    id="cpf"
                    v-model="form.cpf"
                    mask="999.999.999-99"
                    placeholder="000.000.000-00"
                    :disabled="loading"
                    class="w-full"
                  />
                </div>

                <div class="flex flex-col gap-2">
                  <label for="password" class="font-semibold text-surface-700 dark:text-surface-200 text-sm">
                    Senha do CEI
                  </label>
                  <Password
                    id="password"
                    v-model="form.password"
                    placeholder="Digite sua senha do CEI"
                    :disabled="loading"
                    :feedback="false"
                    toggleMask
                    class="w-full"
                  />
                  <small class="text-surface-500 dark:text-surface-400">
                    Sua senha será criptografada e armazenada com segurança
                  </small>
                </div>

                <!-- Botões -->
                <div class="flex gap-3 pt-4">
                  <Button
                    type="submit"
                    label="Salvar Credenciais"
                    icon="pi pi-save"
                    :loading="loading"
                    :disabled="!form.cpf || !form.password"
                  />

                  <Button
                    v-if="hasCredentials"
                    type="button"
                    label="Remover"
                    icon="pi pi-trash"
                    severity="danger"
                    outlined
                    :loading="loading"
                    @click="removeCredentials"
                  />
                </div>
              </form>
            </div>
          </div>
        </template>
      </Card>
    </div>
  </MainLayout>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import MainLayout from '@/layouts/MainLayout.vue'
import Card from 'primevue/card'
import Button from 'primevue/button'
import InputMask from 'primevue/inputmask'
import Password from 'primevue/password'
import { useToast } from 'primevue/usetoast'
import api from '@/utils/axios'

const toast = useToast()

const loading = ref(false)
const hasCredentials = ref(false)
const ceiCpf = ref('')

const form = ref({
  cpf: '',
  password: ''
})

const formatCPF = (cpf: string) => {
  if (!cpf) return ''
  return cpf.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, '$1.$2.$3-$4')
}

const loadCredentials = async () => {
  try {
    const response = await api.get('/api/cei/credentials/')
    
    if (response.data.cei_cpf) {
      hasCredentials.value = true
      ceiCpf.value = response.data.cei_cpf
    } else {
      hasCredentials.value = false
      ceiCpf.value = ''
    }
  } catch (error) {
    hasCredentials.value = false
  }
}

const saveCredentials = async () => {
  loading.value = true
  try {
    const response = await api.post('/api/cei/credentials/', {
      cei_cpf: form.value.cpf.replace(/\D/g, ''),
      cei_password: form.value.password
    })
    
    toast.add({
      severity: 'success',
      summary: 'Sucesso',
      detail: response.data.message,
      life: 3000
    })

    form.value.password = ''
    await loadCredentials()
  } catch (error: any) {
    toast.add({
      severity: 'error',
      summary: 'Erro',
      detail: error.response?.data?.error || 'Erro ao salvar credenciais',
      life: 5000
    })
  } finally {
    loading.value = false
  }
}

const removeCredentials = async () => {
  if (!confirm('Tem certeza que deseja remover as credenciais do CEI?')) {
    return
  }

  loading.value = true
  try {
    const response = await api.delete('/api/cei/credentials/')
    
    toast.add({
      severity: 'success',
      summary: 'Sucesso',
      detail: response.data.message,
      life: 3000
    })

    form.value.cpf = ''
    form.value.password = ''
    await loadCredentials()
  } catch (error: any) {
    toast.add({
      severity: 'error',
      summary: 'Erro',
      detail: error.response?.data?.error || 'Erro ao remover credenciais',
      life: 5000
    })
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadCredentials()
})
</script>
