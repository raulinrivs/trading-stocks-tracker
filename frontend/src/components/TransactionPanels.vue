<template>
  <div class="mb-8">
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
      <!-- Card 1: P&L Total -->
      <Card class="transition-all duration-200 hover:-translate-y-1 hover:shadow-2xl bg-surface-0 dark:bg-surface-800">
        <template #content>
          <div class="flex flex-col gap-4">
            <div class="flex items-center gap-3 text-surface-600 dark:text-surface-400">
              <i class="pi pi-chart-line text-2xl text-primary-500"></i>
              <span class="text-sm font-semibold uppercase tracking-wide">P&L Total</span>
            </div>
            <div class="text-3xl font-bold" :class="totalPnL >= 0 ? 'text-green-600 dark:text-green-400' : 'text-red-600 dark:text-red-400'">
              {{ formatCurrency(totalPnL) }}
            </div>
            <div class="flex items-center justify-between gap-2 pt-2 border-t border-surface-200 dark:border-surface-700">
              <Tag :severity="totalPnL >= 0 ? 'success' : 'danger'" :value="totalPnL >= 0 ? 'Lucro' : 'Prejuízo'"></Tag>
              <span class="text-sm text-surface-600 dark:text-surface-400">{{ totalSales }} venda(s)</span>
            </div>
          </div>
        </template>
      </Card>

      <!-- Card 2: Rentabilidade % -->
      <Card class="transition-all duration-200 hover:-translate-y-1 hover:shadow-2xl bg-surface-0 dark:bg-surface-800">
        <template #content>
          <div class="flex flex-col gap-4">
            <div class="flex items-center gap-3 text-surface-600 dark:text-surface-400">
              <i class="pi pi-percentage text-2xl text-primary-500"></i>
              <span class="text-sm font-semibold uppercase tracking-wide">Rentabilidade</span>
            </div>
            <div class="text-3xl font-bold" :class="totalReturnPct >= 0 ? 'text-green-600 dark:text-green-400' : 'text-red-600 dark:text-red-400'">
              {{ totalReturnPct >= 0 ? '+' : '' }}{{ totalReturnPct.toFixed(2) }}%
            </div>
            <div class="pt-2 border-t border-surface-200 dark:border-surface-700">
              <span class="text-sm text-surface-600 dark:text-surface-400">Sobre {{ formatCurrency(totalInvested) }} investido</span>
            </div>
          </div>
        </template>
      </Card>

      <!-- Card 3: Posições Ativas -->
      <Card class="transition-all duration-200 hover:-translate-y-1 hover:shadow-2xl bg-surface-0 dark:bg-surface-800">
        <template #content>
          <div class="flex flex-col gap-4">
            <div class="flex items-center gap-3 text-surface-600 dark:text-surface-400">
              <i class="pi pi-wallet text-2xl text-primary-500"></i>
              <span class="text-sm font-semibold uppercase tracking-wide">Posições Ativas</span>
            </div>
            <div class="text-3xl font-bold text-surface-800 dark:text-surface-100">
              {{ activePositions }}
            </div>
            <div class="pt-2 border-t border-surface-200 dark:border-surface-700">
              <span class="text-sm text-surface-600 dark:text-surface-400">{{ totalQuantityHeld.toFixed(2) }} cotas em carteira</span>
            </div>
          </div>
        </template>
      </Card>

      <!-- Card 4: Última Operação -->
      <Card class="transition-all duration-200 hover:-translate-y-1 hover:shadow-2xl bg-surface-0 dark:bg-surface-800">
        <template #content>
          <div class="flex flex-col gap-4">
            <div class="flex items-center gap-3 text-surface-600 dark:text-surface-400">
              <i class="pi pi-clock text-2xl text-primary-500"></i>
              <span class="text-sm font-semibold uppercase tracking-wide">Última Operação</span>
            </div>
            <div v-if="lastTransaction" class="flex flex-col gap-2">
              <div class="flex items-center gap-2 text-lg">
                <Tag :severity="getTypeSeverity(lastTransaction.type)">{{ lastTransaction.type }}</Tag>
                <strong class="text-surface-900 dark:text-surface-0">{{ lastTransaction.symbol }}</strong>
              </div>
              <div class="text-surface-700 dark:text-surface-300">
                <span>{{ formatNumber(lastTransaction.quantity, 0) }} cotas à {{ formatCurrency(lastTransaction.price) }}</span>
              </div>
              <div class="text-sm text-surface-500 dark:text-surface-400">
                {{ formatRelativeDate(lastTransaction.trade_date) }}
              </div>
            </div>
            <div v-else class="text-surface-400 dark:text-surface-500 italic text-center py-4">Nenhuma transação</div>
          </div>
        </template>
      </Card>

      <!-- Card 5: Melhor Trade -->
      <Card class="transition-all duration-200 hover:-translate-y-1 hover:shadow-2xl bg-surface-0 dark:bg-surface-800">
        <template #content>
          <div class="flex flex-col gap-4">
            <div class="flex items-center gap-3 text-surface-600 dark:text-surface-400">
              <i class="pi pi-trophy text-2xl text-primary-500"></i>
              <span class="text-sm font-semibold uppercase tracking-wide">Melhor Venda</span>
            </div>
            <div v-if="bestSale" class="flex flex-col gap-2">
              <div class="text-lg">
                <strong class="text-surface-900 dark:text-surface-0">{{ bestSale.symbol }}</strong>
              </div>
              <div class="text-2xl font-bold text-green-600 dark:text-green-400">
                {{ formatCurrency(bestSale.pnl) }}
              </div>
              <div class="text-sm text-surface-600 dark:text-surface-400">
                +{{ bestSale.returnPct.toFixed(2) }}% de retorno
              </div>
            </div>
            <div v-else class="text-surface-400 dark:text-surface-500 italic text-center py-4">Sem vendas ainda</div>
          </div>
        </template>
      </Card>

      <!-- Card 6: Pior Trade -->
      <Card class="transition-all duration-200 hover:-translate-y-1 hover:shadow-2xl bg-surface-0 dark:bg-surface-800">
        <template #content>
          <div class="flex flex-col gap-4">
            <div class="flex items-center gap-3 text-surface-600 dark:text-surface-400">
              <i class="pi pi-exclamation-triangle text-2xl text-primary-500"></i>
              <span class="text-sm font-semibold uppercase tracking-wide">Pior Venda</span>
            </div>
            <div v-if="worstSale" class="flex flex-col gap-2">
              <div class="text-lg">
                <strong class="text-surface-900 dark:text-surface-0">{{ worstSale.symbol }}</strong>
              </div>
              <div class="text-2xl font-bold text-red-600 dark:text-red-400">
                {{ formatCurrency(worstSale.pnl) }}
              </div>
              <div class="text-sm text-surface-600 dark:text-surface-400">
                {{ worstSale.returnPct.toFixed(2) }}% de retorno
              </div>
            </div>
            <div v-else class="text-surface-400 dark:text-surface-500 italic text-center py-4">Sem vendas ainda</div>
          </div>
        </template>
      </Card>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import axios from '../utils/axios'
import Card from 'primevue/card'
import Tag from 'primevue/tag'

const transactions = ref<any[]>([])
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

// Calcular P&L total
const totalPnL = computed(() => {
  let pnl = 0
  const positions: any = {}
  
  for (const t of transactions.value) {
    if (!positions[t.symbol]) {
      positions[t.symbol] = { quantity: 0, totalCost: 0 }
    }
    
    if (t.type === 'BUY') {
      positions[t.symbol].quantity += parseFloat(t.quantity)
      positions[t.symbol].totalCost += parseFloat(t.quantity) * parseFloat(t.price)
    } else if (t.type === 'SELL') {
      const avgCost = positions[t.symbol].quantity > 0 
        ? positions[t.symbol].totalCost / positions[t.symbol].quantity 
        : 0
      const proceeds = parseFloat(t.quantity) * parseFloat(t.price)
      const cost = parseFloat(t.quantity) * avgCost
      pnl += proceeds - cost
      
      positions[t.symbol].quantity -= parseFloat(t.quantity)
      positions[t.symbol].totalCost -= cost
    }
  }
  
  return pnl
})

// Total investido
const totalInvested = computed(() => {
  return transactions.value
    .filter(t => t.type === 'BUY')
    .reduce((sum, t) => sum + parseFloat(t.quantity) * parseFloat(t.price), 0)
})

// Rentabilidade %
const totalReturnPct = computed(() => {
  if (totalInvested.value === 0) return 0
  return (totalPnL.value / totalInvested.value) * 100
})

// Número de vendas
const totalSales = computed(() => {
  return transactions.value.filter(t => t.type === 'SELL').length
})

// Posições ativas
const activePositions = computed(() => {
  const positions: any = {}
  
  for (const t of transactions.value) {
    if (!positions[t.symbol]) positions[t.symbol] = 0
    if (t.type === 'BUY') positions[t.symbol] += parseFloat(t.quantity)
    if (t.type === 'SELL') positions[t.symbol] -= parseFloat(t.quantity)
  }
  
  return Object.values(positions).filter(q => q !== 0).length
})

// Total de cotas em carteira
const totalQuantityHeld = computed(() => {
  const positions: any = {}
  
  for (const t of transactions.value) {
    if (!positions[t.symbol]) positions[t.symbol] = 0
    if (t.type === 'BUY') positions[t.symbol] += parseFloat(t.quantity)
    if (t.type === 'SELL') positions[t.symbol] -= parseFloat(t.quantity)
  }
  
  return Object.values(positions).reduce((sum: number, q: any) => sum + q, 0)
})

// Última transação
const lastTransaction = computed(() => {
  if (transactions.value.length === 0) return null
  return [...transactions.value].sort((a, b) => 
    new Date(b.trade_date).getTime() - new Date(a.trade_date).getTime()
  )[0]
})

// Melhor venda
const bestSale = computed(() => {
  const sales = transactions.value.filter(t => t.type === 'SELL')
  if (sales.length === 0) return null
  
  const salesWithPnL = sales.map(sale => {
    const symbol = sale.symbol
    const buys = transactions.value.filter(t => t.type === 'BUY' && t.symbol === symbol)
    const avgCost = buys.reduce((sum, b) => sum + parseFloat(b.quantity) * parseFloat(b.price), 0) / 
                    buys.reduce((sum, b) => sum + parseFloat(b.quantity), 0)
    
    const proceeds = parseFloat(sale.quantity) * parseFloat(sale.price)
    const cost = parseFloat(sale.quantity) * avgCost
    const pnl = proceeds - cost
    const returnPct = (pnl / cost) * 100
    
    return { ...sale, pnl, returnPct }
  })
  
  return salesWithPnL.reduce((best, current) => 
    current.pnl > best.pnl ? current : best
  )
})

// Pior venda
const worstSale = computed(() => {
  const sales = transactions.value.filter(t => t.type === 'SELL')
  if (sales.length === 0) return null
  
  const salesWithPnL = sales.map(sale => {
    const symbol = sale.symbol
    const buys = transactions.value.filter(t => t.type === 'BUY' && t.symbol === symbol)
    const avgCost = buys.reduce((sum, b) => sum + parseFloat(b.quantity) * parseFloat(b.price), 0) / 
                    buys.reduce((sum, b) => sum + parseFloat(b.quantity), 0)
    
    const proceeds = parseFloat(sale.quantity) * parseFloat(sale.price)
    const cost = parseFloat(sale.quantity) * avgCost
    const pnl = proceeds - cost
    const returnPct = (pnl / cost) * 100
    
    return { ...sale, pnl, returnPct }
  })
  
  return salesWithPnL.reduce((worst, current) => 
    current.pnl < worst.pnl ? current : worst
  )
})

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

const formatRelativeDate = (dateString: string) => {
  const date = new Date(dateString)
  const now = new Date()
  const diffMs = now.getTime() - date.getTime()
  const diffMins = Math.floor(diffMs / 60000)
  const diffHours = Math.floor(diffMs / 3600000)
  const diffDays = Math.floor(diffMs / 86400000)
  
  if (diffMins < 60) return `há ${diffMins} min`
  if (diffHours < 24) return `há ${diffHours}h`
  if (diffDays === 0) return 'hoje'
  if (diffDays === 1) return 'ontem'
  if (diffDays < 7) return `há ${diffDays} dias`
  return date.toLocaleDateString('pt-BR')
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
