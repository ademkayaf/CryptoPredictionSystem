import type { RouteRecordRaw } from 'vue-router'

export const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'Dashboard',
    component: () => import('../views/Dashboard.vue'),
    meta: { title: 'Dashboard' }
  },
  {
    path: '/signals',
    name: 'Signals',
    component: () => import('../views/Signals.vue'),
    meta: { title: 'Signals' }
  },
  {
    path: '/predictions',
    name: 'Predictions',
    component: () => import('../views/Predictions.vue'),
    meta: { title: 'Predictions' }
  },
  {
    path: '/models',
    name: 'Models',
    component: () => import('../views/Models.vue'),
    meta: { title: 'Models' }
  },
  {
    path: '/training',
    name: 'Training',
    component: () => import('../views/Training.vue'),
    meta: { title: 'Training' }
  },
  {
    path: '/backtesting',
    name: 'Backtesting',
    component: () => import('../views/Backtesting.vue'),
    meta: { title: 'Backtesting' }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: () => import('../views/Settings.vue'),
    meta: { title: 'Settings' }
  }
]
