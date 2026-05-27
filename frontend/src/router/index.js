import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', name: 'PlotList', component: () => import('@/views/PlotList.vue') },
  { path: '/plot/:id', name: 'PlotDetail', component: () => import('@/views/PlotDetail.vue') },
  { path: '/record/new', name: 'RecordNew', component: () => import('@/views/RecordForm.vue') },
  { path: '/record/:id/edit', name: 'RecordEdit', component: () => import('@/views/RecordForm.vue') },
  { path: '/history', name: 'SeasonHistory', component: () => import('@/views/SeasonHistory.vue') },
  { path: '/compare', name: 'YieldCompare', component: () => import('@/views/YieldCompare.vue') },
  { path: '/anomalies', name: 'AnomalyFilter', component: () => import('@/views/AnomalyFilter.vue') },
  { path: '/costs', name: 'CostManage', component: () => import('@/views/CostManage.vue') },
  { path: '/export', name: 'ExportSummary', component: () => import('@/views/ExportSummary.vue') },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
