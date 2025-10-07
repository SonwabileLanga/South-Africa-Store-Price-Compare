import axios from 'axios';
import { Product, ProductWithPrices, Price, PriceComparison, Retailer, Category, ScrapingJob, ScrapingStatus, SearchFilters } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: `${API_BASE_URL}/api/v1`,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

// Products API
export const productsApi = {
  getProducts: async (filters: SearchFilters = {}) => {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== '') {
        params.append(key, value.toString());
      }
    });
    
    const response = await api.get(`/products?${params.toString()}`);
    return response.data;
  },

  getProduct: async (id: number, includePrices: boolean = true, days: number = 30) => {
    const response = await api.get(`/products/${id}?include_prices=${includePrices}&days=${days}`);
    return response.data;
  },

  getSearchSuggestions: async (query: string, limit: number = 10) => {
    const response = await api.get(`/products/search/suggestions?q=${encodeURIComponent(query)}&limit=${limit}`);
    return response.data;
  },
};

// Prices API
export const pricesApi = {
  getPrices: async (filters: {
    product_id?: number;
    retailer_id?: number;
    start_date?: string;
    end_date?: string;
    skip?: number;
    limit?: number;
  } = {}) => {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== '') {
        params.append(key, value.toString());
      }
    });
    
    const response = await api.get(`/prices?${params.toString()}`);
    return response.data;
  },

  comparePrices: async (filters: {
    product_name?: string;
    category_id?: number;
    brand?: string;
    limit?: number;
  } = {}) => {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== '') {
        params.append(key, value.toString());
      }
    });
    
    const response = await api.get(`/prices/comparison?${params.toString()}`);
    return response.data;
  },

  getPriceTrends: async (productId: number, days: number = 30) => {
    const response = await api.get(`/prices/trends/${productId}?days=${days}`);
    return response.data;
  },

  getCheapestProducts: async (categoryId?: number, limit: number = 20) => {
    const params = new URLSearchParams();
    if (categoryId) params.append('category_id', categoryId.toString());
    params.append('limit', limit.toString());
    
    const response = await api.get(`/prices/cheapest?${params.toString()}`);
    return response.data;
  },

  getProductsOnSale: async (minDiscount: number = 10.0, limit: number = 20) => {
    const response = await api.get(`/prices/on-sale?min_discount=${minDiscount}&limit=${limit}`);
    return response.data;
  },
};

// Retailers API
export const retailersApi = {
  getRetailers: async (activeOnly: boolean = true) => {
    const response = await api.get(`/retailers?active_only=${activeOnly}`);
    return response.data;
  },

  getRetailer: async (id: number) => {
    const response = await api.get(`/retailers/${id}`);
    return response.data;
  },
};

// Categories API
export const categoriesApi = {
  getCategories: async (parentId?: number) => {
    const params = parentId ? `?parent_id=${parentId}` : '';
    const response = await api.get(`/categories${params}`);
    return response.data;
  },

  getCategory: async (id: number) => {
    const response = await api.get(`/categories/${id}`);
    return response.data;
  },
};

// Scraping API
export const scrapingApi = {
  startScraping: async (retailerIds?: number[]) => {
    const response = await api.post('/scraping/start', { retailer_ids: retailerIds });
    return response.data;
  },

  getScrapingStatus: async (jobId: string) => {
    const response = await api.get(`/scraping/status/${jobId}`);
    return response.data;
  },

  getScrapingJobs: async (limit: number = 10) => {
    const response = await api.get(`/scraping/jobs?limit=${limit}`);
    return response.data;
  },

  stopScrapingJob: async (jobId: string) => {
    const response = await api.post(`/scraping/stop/${jobId}`);
    return response.data;
  },

  testRetailerScraper: async (retailerId: number) => {
    const response = await api.get(`/scraping/retailers/${retailerId}/test`);
    return response.data;
  },
};

export default api;




