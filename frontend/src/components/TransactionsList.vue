<template>
  <div>
    <h2 class="mb-6 text-surface-900 dark:text-surface-0 text-xl font-semibold flex items-center gap-2">
      <i class="pi pi-list"></i> Lista de Transações
    </h2>
    <DataTable 
      :value="transactions" 
      :paginator="true" 
      :rows="10"
      :loading="loading"
      stripedRows
      class="p-datatable-sm"
      responsiveLayout="scroll"
    >
      <Column field="id" header="ID" :sortable="true" style="width: 80px"></Column>
      <Column field="symbol" header="Símbolo" :sortable="true"></Column>
      <Column field="type" header="Tipo" :sortable="true">
        <template #body="slotProps">
          <Tag 
            :value="slotProps.data.type" 
            :severity="getTypeSeverity(slotProps.data.type)"
          />
        </template>
      </Column>
      <Column field="quantity" header="Quantidade" :sortable="true">
        <template #body="slotProps">
          {{ formatNumber(slotProps.data.quantity, 0) }}
        </template>
      </Column>
      <Column field="price" header="Preço" :sortable="true">
        <template #body="slotProps">
          {{ formatCurrency(slotProps.data.price) }}
        </template>
      </Column>
      <Column field="total" header="Preço Total" :sortable="true">
        <template #body="slotProps">
          {{ formatCurrency(slotProps.data.price * slotProps.data.quantity) }}
        </template>
      </Column>
      <Column field="trade_date" header="Data" :sortable="true">
        <template #body="slotProps">
          {{ formatDate(slotProps.data.trade_date) }}
        </template>
      </Column>
    </DataTable>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from '../utils/axios'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Tag from 'primevue/tag'
import TransactionPanels from './TransactionPanels.vue'

const transactions = ref([])
const loading = ref(false)

const load = async () => {
  loading.value = true
  try {
    const resp = await axios.get('/api/transactions/')
    transactions.value = resp.data
  } catch (error) {
    console.error('Erro ao carregar transações:', error)
  } finally {
    loading.value = false
  }
}

const formatNumber = (value: any, decimals: number = 2) => {
  if (!value) return '0.00'
  return parseFloat(value).toLocaleString('pt-BR', {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals
  })
}

const formatCurrency = (value: any) => {
  if (!value) return 'R$ 0,00'
  return parseFloat(value).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

const formatDate = (value: string) => {
  return new Date(value).toLocaleString('pt-BR', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const getTypeSeverity = (type: string) => {
  switch (type) {
    case 'BUY': return 'success'
    case 'SELL': return 'danger'
    case 'DIVIDEND': return 'info'
    default: return 'secondary'
  }
}

onMounted(load)
</script>
