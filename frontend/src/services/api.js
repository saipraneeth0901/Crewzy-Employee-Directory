import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
});

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const login = (username, password) => {
  return api.post('/login', { username, password });
};

export const register = (userData) => {
  // Ensure we're sending the correct fields for user registration
  const registrationData = {
    email: userData.email,
    name: userData.name,
    password: userData.password
  };
  return api.post('/users', registrationData);
};

export const registerAdmin = (userData) => {
  return api.post('/register-admin', userData);
};

export const getEmployees = (search = '') => {
  return api.get(`/employees?search=${encodeURIComponent(search)}`);
};

export const addEmployee = (employeeData) => {
  return api.post('/employees/', employeeData);
};

export const updateEmployee = (id, employeeData) => {
  return api.put(`/employees/${id}`, employeeData);
};

export const deleteEmployee = (id) => {
  return api.delete(`/employees/${id}`);
};

export default api;