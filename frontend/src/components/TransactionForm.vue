<template>
  <MainLayout>
    <div>
      <h2 class="mb-6 text-surface-900 dark:text-surface-0 text-xl font-semibold flex items-center gap-2">
        <i class="pi pi-plus-circle"></i> Nova Transação
      </h2>
      <form @submit.prevent="save" class="max-w-4xl">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-6 mb-8">
          <div class="flex flex-col gap-2">
            <label for="symbol" class="font-semibold text-surface-700 dark:text-surface-200 text-sm">Símbolo</label>
          <InputText 
            id="symbol"
            v-model="form.symbol" 
            placeholder="Ex: PETR4, VALE3"
            required 
            class="w-full"
          />
        </div>

          <div class="flex flex-col gap-2">
            <label for="type" class="font-semibold text-surface-700 dark:text-surface-200 text-sm">Tipo</label>
          <Dropdown 
            id="type"
            v-model="form.type" 
            :options="typeOptions"
            optionLabel="label"
            optionValue="value"
            placeholder="Selecione o tipo"
            required 
            class="w-full"
          />
        </div>

          <div class="flex flex-col gap-2">
            <label for="quantity" class="font-semibold text-surface-700 dark:text-surface-200 text-sm">Quantidade</label>
          <InputNumber 
            id="quantity"
            v-model="form.quantity" 
            :minFractionDigits="2"
            :maxFractionDigits="8"
            placeholder="0.00"
            required 
            class="w-full"
          />
        </div>

          <div class="flex flex-col gap-2">
            <label for="price" class="font-semibold text-surface-700 dark:text-surface-200 text-sm">Preço (R$)</label>
          <InputNumber 
            id="price"
            v-model="form.price" 
            mode="currency"
            currency="BRL"
            locale="pt-BR"
            placeholder="R$ 0,00"
            class="w-full"
          />
        </div>
      </div>

      <div class="flex flex-wrap gap-4">
        <Button 
          type="submit" 
          label="Salvar Transação" 
          icon="pi pi-check"
          :loading="saving"
        />
        <Button 
          type="button" 
          label="Cancelar" 
          icon="pi pi-times"
          severity="secondary"
          outlined
          @click="$emit('saved')"
        />
      </div>
    </form>
  </div>
</MainLayout>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import axios from '../utils/axios'
import MainLayout from '../layouts/MainLayout.vue'
import InputText from 'primevue/inputtext'
import InputNumber from 'primevue/inputnumber'
import Dropdown from 'primevue/dropdown'
import Button from 'primevue/button'

import { useRouter } from 'vue-router'

const emit = defineEmits(['saved'])
const router = useRouter()

const form = ref({ 
  symbol: '', 
  type: 'BUY', 
  quantity: 0, 
  price: 0 
})

const saving = ref(false)

const typeOptions = [
  { label: 'Compra (BUY)', value: 'BUY' },
  { label: 'Venda (SELL)', value: 'SELL' },
  { label: 'Dividendo (DIVIDEND)', value: 'DIVIDEND' }
]

const save = async () => {
  saving.value = true
  try {
    await axios.post('/api/transactions/', form.value)
    form.value = { symbol: '', type: 'BUY', quantity: 0, price: 0 }
    emit('saved')
    setTimeout(() => router.push('/transactions'), 1500)
  } catch (error) {
    console.error('Erro ao salvar:', error)
    alert('Erro ao salvar transação')
  } finally {
    saving.value = false
  }
}
</script>
