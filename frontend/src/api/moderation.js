import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
});

export const classifyPost = async (text) => {
  const response = await api.post('/moderate', { content: text });
  return response.data;
};

export const fetchHistory = async (skip = 0, limit = 100) => {
  const response = await api.get('/history', { params: { skip, limit } });
  return response.data;
};

export const fetchHealth = async () => {
  const response = await api.get('/health');
  return response.data;
};
