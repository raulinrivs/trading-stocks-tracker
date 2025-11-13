import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import TransactionsView from '../views/TransactionsView.vue'
import TransactionForm from '../components/TransactionForm.vue'
import PositionsView from '../views/PositionsView.vue'
import CEISettingsView from '../views/CEISettingsView.vue'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: LoginView,
    meta: { requiresAuth: false }
  },
  {
    path: '/',
    redirect: '/transactions'
  },
  {
    path: '/transactions',
    name: 'Transactions',
    component: TransactionsView,
    meta: { requiresAuth: true }
  },
  {
    path: '/new-transaction',
    name: 'NewTransaction',
    component: TransactionForm,
    meta: { requiresAuth: true }
  },
  {
    path: '/positions',
    name: 'Positions',
    component: PositionsView,
    meta: { requiresAuth: true }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: CEISettingsView,
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Navigation guard para verificar autenticação
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('access_token')
  const requiresAuth = to.meta.requiresAuth !== false
  
  if (requiresAuth && !token) {
    // Redirecionar para login se não estiver autenticado
    next('/login')
  } else if (to.path === '/login' && token) {
    // Redirecionar para transactions se já estiver logado
    next('/transactions')
  } else {
    next()
  }
})

export default router
