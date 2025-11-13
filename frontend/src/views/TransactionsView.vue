<template>
  <MainLayout>
    <div class="flex flex-col gap-6">
      <TransactionPanels />
      <TransactionsList @edit="handleEdit" />
    </div>
  </MainLayout>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import MainLayout from '../layouts/MainLayout.vue'
import TransactionPanels from '../components/TransactionPanels.vue'
import TransactionsList from '../components/TransactionsList.vue'

const router = useRouter()

const handleEdit = (transaction: any) => {
  router.push('/new-transaction')
}
</script>
