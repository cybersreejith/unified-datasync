import axios from 'axios';

const api = axios.create({ baseURL: '/api' });

export const getSystems = () => api.get('/systems').then(r => r.data);
export const listJobs = () => api.get('/jobs').then(r => r.data);
export const migrate = (payload) => api.post('/migrate', payload).then(r => r.data);
export const getMock = (system) => api.get(`/mock/${system}`).then(r => r.data);
export const getSyncConfig = () => api.get('/sync/config').then(r => r.data);
export const setSyncConfig = (cfg) => api.post('/sync/config', cfg).then(r => r.data);
export const pushEvent = (record) => api.post('/sync/event', { record }).then(r => r.data);

export default api;
