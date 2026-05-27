import api from './index'

export const getPlots = () => api.get('/plots')
export const createPlot = (data) => api.post('/plots', data)
export const getPlot = (id) => api.get(`/plots/${id}`)
export const updatePlot = (id, data) => api.put(`/plots/${id}`, data)
export const deletePlot = (id) => api.delete(`/plots/${id}`)
