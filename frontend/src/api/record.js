import api from './index'

export const getRecords = (params) => api.get('/records', { params })
export const createRecord = (data) => api.post('/records', data)
export const getRecord = (id) => api.get(`/records/${id}`)
export const updateRecord = (id, data) => api.put(`/records/${id}`, data)
export const deleteRecord = (id) => api.delete(`/records/${id}`)
export const getRecordsBySeason = (params) => api.get('/records/by-season', { params })
export const compareRecords = (ids) => api.get('/records/compare', { params: { ids: ids.join(',') } })
export const getAnomalies = () => api.get('/records/anomalies')

export const getActivities = (recordId) => api.get(`/records/${recordId}/activities`)
export const createActivity = (recordId, data) => api.post(`/records/${recordId}/activities`, data)
export const updateActivity = (id, data) => api.put(`/activities/${id}`, data)
export const deleteActivity = (id) => api.delete(`/activities/${id}`)
