// API Types
export interface Product {
  id: number;
  name: string;
  description?: string;
  brand?: string;
  barcode?: string;
  sku?: string;
  image_url?: string;
  unit?: string;
  size?: string;
  retailer_id: number;
  category_id?: number;
  is_active: boolean;
  created_at: string;
  updated_at?: string;
  retailer?: Retailer;
  category?: Category;
  current_price?: Price;
  price_trend?: 'up' | 'down' | 'stable';
}

export interface ProductWithPrices extends Product {
  prices: Price[];
  current_price?: Price;
  price_trend?: 'up' | 'down' | 'stable';
}

export interface Price {
  id: number;
  price: number;
  original_price?: number;
  discount_percentage?: number;
  is_on_sale: boolean;
  product_id: number;
  retailer_id: number;
  scraped_at: string;
  created_at: string;
  product?: Product;
  retailer?: Retailer;
}

export interface PriceComparison {
  product_name: string;
  product_id: number;
  category?: string;
  brand?: string;
  prices: Price[];
  cheapest_price?: Price;
  most_expensive_price?: Price;
  average_price?: number;
  price_range?: number;
}

export interface Retailer {
  id: number;
  name: string;
  display_name: string;
  website_url: string;
  logo_url?: string;
  is_active: boolean;
  created_at: string;
  updated_at?: string;
}

export interface Category {
  id: number;
  name: string;
  description?: string;
  parent_id?: number;
  created_at: string;
  updated_at?: string;
  parent?: Category;
  children: Category[];
}

export interface ScrapingJob {
  job_id: string;
  status: string;
  message: string;
}

export interface ScrapingStatus {
  job_id: string;
  status: string;
  started_at: string;
  completed_at?: string;
  progress: number;
  total_retailers: number;
  completed_retailers: number;
  errors: string[];
  message?: string;
}

// UI Types
export type Page = 'home' | 'search' | 'compare' | 'deals' | 'about';

export interface SearchFilters {
  query?: string;
  retailer_id?: number;
  category_id?: number;
  brand?: string;
  min_price?: number;
  max_price?: number;
  on_sale_only?: boolean;
}

export interface ChartData {
  labels: string[];
  datasets: {
    label: string;
    data: number[];
    borderColor: string;
    backgroundColor: string;
    tension: number;
  }[];
}




