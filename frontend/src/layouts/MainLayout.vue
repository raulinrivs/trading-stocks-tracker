<template>
  <div class="min-h-screen bg-gradient-to-br from-primary-500 to-purple-600 dark:from-surface-950 dark:to-surface-900">
    <Navbar />
    
    <div class="max-w-7xl mx-auto my-8 px-4 sm:px-8">
      <Card class="bg-surface-0 dark:bg-surface-800">
        <template #content>
          <slot />
        </template>
      </Card>
    </div>
  </div>
</template>

<script setup lang="ts">
import Navbar from '../components/Navbar.vue'
import Card from 'primevue/card'
</script>
