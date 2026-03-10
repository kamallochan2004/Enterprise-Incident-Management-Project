import axios from 'axios';

const API_URL = 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  login: async (email, password) => {
    const response = await api.post('/auth/login', { email, password });
    return response.data;
  },
  register: async (name, email, password, role = 'user') => {
    const response = await api.post('/auth/register', { name, email, password, role });
    return response.data;
  },
};

// Tickets API
export const ticketsAPI = {
  getMyTickets: async () => {
    const response = await api.get('/tickets/my');
    return response.data;
  },
  createTicket: async (data) => {
    const response = await api.post('/tickets', data);
    return response.data;
  },
  updateTicket: async (id, data) => {
    const response = await api.put(`/tickets/${id}`, data);
    return response.data;
  },
  deleteTicket: async (id) => {
    await api.delete(`/tickets/${id}`);
  },
};

// Admin API
export const adminAPI = {
  getAllTickets: async (params = {}) => {
    const response = await api.get('/admin/tickets', { params });
    return response.data;
  },
  updateTicketStatus: async (id, status) => {
    const response = await api.put(`/admin/tickets/${id}/status`, { status });
    return response.data;
  },
  assignTicket: async (id, userId) => {
    const response = await api.put(`/admin/tickets/${id}/assign`, { assigned_to: userId });
    return response.data;
  },
  deleteTicket: async (id) => {
    await api.delete(`/admin/tickets/${id}`);
  },
  getUsers: async () => {
    const response = await api.get('/admin/users');
    return response.data;
  },
  exportReport: async () => {
    const response = await api.get('/admin/report', {
      responseType: 'blob',
    });
    return response.data;
  },
};

export default api;
