<template>
  <MainLayout>
    <div>
      <h2 class="mb-2 text-surface-900 dark:text-surface-0 text-xl font-semibold flex items-center gap-2">
        <i class="pi pi-wallet"></i> Posições em Carteira
      </h2>
      <p class="text-surface-600 dark:text-surface-400 mb-6 text-sm">Agregação de transações por símbolo (BUY - SELL)</p>    <DataTable 
      :value="positions" 
      :loading="loading"
      stripedRows
      class="p-datatable-sm"
      responsiveLayout="scroll"
    >
      <Column field="symbol" header="Símbolo" :sortable="true"></Column>
      <Column field="net_quantity" header="Quantidade" :sortable="true">
        <template #body="slotProps">
          <span :class="slotProps.data.net_quantity > 0 ? 'text-green-600 font-semibold' : 'text-red-600 font-semibold'">
            {{ formatNumber(slotProps.data.net_quantity, 0) }}
          </span>
        </template>
      </Column>
      <Column field="avg_price" header="Preço Médio" :sortable="true">
        <template #body="slotProps">
          {{ formatCurrency(slotProps.data.avg_price) }}
        </template>
      </Column>
      <Column field="total_invested" header="Total Investido" :sortable="true">
        <template #body="slotProps">
          {{ formatCurrency(slotProps.data.total_invested) }}
        </template>
      </Column>
    </DataTable>
  </div>
</MainLayout>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from '../utils/axios'
import MainLayout from '../layouts/MainLayout.vue'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'

const positions = ref([])
const loading = ref(false)

const load = async () => {
  loading.value = true
  try {
    const resp = await axios.get('/api/transactions/')
    const data = resp.data
    const map: any = {}
    
    for (const t of data) {
      if (!map[t.symbol]) {
        map[t.symbol] = { 
          quantity: 0, 
          total_cost: 0 
        }
      }
      
      if (t.type === 'BUY') {
        map[t.symbol].quantity += parseFloat(t.quantity)
        map[t.symbol].total_cost += parseFloat(t.quantity) * parseFloat(t.price || 0)
      } else if (t.type === 'SELL') {
        map[t.symbol].quantity -= parseFloat(t.quantity)
      }
    }
    
    positions.value = Object.keys(map).map(symbol => ({
      symbol,
      net_quantity: map[symbol].quantity,
      avg_price: map[symbol].quantity > 0 ? map[symbol].total_cost / map[symbol].quantity : 0,
      total_invested: map[symbol].total_cost
    })).filter(p => p.net_quantity !== 0)
  } catch (error) {
    console.error('Erro ao carregar posições:', error)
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

onMounted(load)
</script>
