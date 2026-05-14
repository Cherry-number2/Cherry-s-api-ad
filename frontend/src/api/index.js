import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

// ==================== 商家 API ====================

export const merchantAPI = {
  // 获取所有商家
  getAll: () => api.get('/merchants'),
  
  // 创建商家
  create: (data) => api.post('/merchants', data),
};

// ==================== 商品 API ====================

export const productAPI = {
  // 获取所有商品
  getAll: (page = 1, limit = 20) => 
    api.get('/products', { params: { page, limit } }),
  
  // 搜索商品
  search: (keyword = '', page = 1, limit = 20, sort = 'rank') => 
    api.get('/products/search', { 
      params: { keyword, page, limit, sort } 
    }),
  
  // 获取推荐商品
  getRecommended: (limit = 10) => 
    api.get('/products/recommended', { params: { limit } }),
  
  // 创建商品
  create: (data) => api.post('/products', data),
  
  // 获取单个商品
  getById: (id) => api.get(`/products/${id}`),
  
  // 记录点击
  recordClick: (id, data = {}) => 
    api.post(`/products/${id}/click`, data),
  
  // 记录购买
  recordPurchase: (id, data) => 
    api.post(`/products/${id}/purchase`, data),
};

// ==================== 广告投放 API ====================

export const advertisementAPI = {
  // 获取所有广告投放
  getAll: (page = 1, limit = 20) => 
    api.get('/advertisements', { params: { page, limit } }),
  
  // 创建广告投放
  create: (data) => api.post('/advertisements', data),
  
  // 获取单个广告投放
  getById: (id) => api.get(`/advertisements/${id}`),
  
  // 更新广告投放
  update: (id, data) => api.put(`/advertisements/${id}`, data),
};

// ==================== 统计 API ====================

export const statisticsAPI = {
  // 获取商品统计
  getProductStats: (id) => 
    api.get(`/statistics/product/${id}`),
  
  // 获取排名
  getRankings: (limit = 20) => 
    api.get('/statistics/rankings', { params: { limit } }),
};

// ==================== 健康检查 ====================

export const healthAPI = {
  check: () => api.get('/health'),
};

export default api;
