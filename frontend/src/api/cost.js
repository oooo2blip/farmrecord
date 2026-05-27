import api from './index'

export const getCosts = (recordId) => api.get(`/records/${recordId}/costs`)
export const createCost = (recordId, data) => api.post(`/records/${recordId}/costs`, data)
export const updateCost = (id, data) => api.put(`/costs/${id}`, data)
export const deleteCost = (id) => api.delete(`/costs/${id}`)
export const getCostSummary = (params) => api.get('/costs/summary', { params })

export const exportSummary = (params) => {
  const query = new URLSearchParams(params).toString()
  window.open(`/api/export/summary?${query}`, '_blank')
}
