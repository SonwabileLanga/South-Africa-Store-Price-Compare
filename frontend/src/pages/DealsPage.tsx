import React, { useState, useEffect } from 'react';
import ProductCard from '../components/ProductCard';
import { Product } from '../types';
import { pricesApi } from '../services/api';

const DealsPage: React.FC = () => {
  const [deals, setDeals] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [minDiscount, setMinDiscount] = useState(10);

  useEffect(() => {
    loadDeals();
  }, [minDiscount]);

  const loadDeals = async () => {
    try {
      setLoading(true);
      setError(null);
      
      const results = await pricesApi.getProductsOnSale(minDiscount, 24);
      setDeals(results);
      
    } catch (err) {
      setError('Failed to load deals');
      console.error('Error loading deals:', err);
    } finally {
      setLoading(false);
    }
  };

  const formatPrice = (price: number) => {
    return new Intl.NumberFormat('en-ZA', {
      style: 'currency',
      currency: 'ZAR'
    }).format(price);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-4">Best Deals</h1>
          <p className="text-lg text-gray-600 mb-6">
            Find the best discounts and deals across South African retailers
          </p>
          
          {/* Filter Controls */}
          <div className="flex flex-col sm:flex-row gap-4 items-start sm:items-center">
            <div className="flex items-center space-x-4">
              <label className="text-sm font-medium text-gray-700">
                Minimum Discount:
              </label>
              <select
                value={minDiscount}
                onChange={(e) => setMinDiscount(Number(e.target.value))}
                className="px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              >
                <option value={5}>5% or more</option>
                <option value={10}>10% or more</option>
                <option value={20}>20% or more</option>
                <option value={30}>30% or more</option>
                <option value={50}>50% or more</option>
              </select>
            </div>
            
            <div className="text-sm text-gray-600">
              {loading ? 'Loading...' : `${deals.length} deals found`}
            </div>
          </div>
        </div>

        {/* Loading State */}
        {loading && (
          <div className="flex justify-center items-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
          </div>
        )}

        {/* Error State */}
        {error && (
          <div className="text-center py-12">
            <p className="text-red-600 mb-4">{error}</p>
            <button
              onClick={loadDeals}
              className="px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
            >
              Try Again
            </button>
          </div>
        )}

        {/* Deals Grid */}
        {!loading && !error && (
          <>
            {deals.length === 0 ? (
              <div className="text-center py-12">
                <div className="text-gray-400 text-6xl mb-4">🏷️</div>
                <h3 className="text-lg font-medium text-gray-900 mb-2">No deals found</h3>
                <p className="text-gray-600">
                  Try lowering the minimum discount percentage
                </p>
              </div>
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                {deals.map((deal) => (
                  <div key={deal.id} className="relative">
                    {/* Discount Badge */}
                    {deal.current_price?.discount_percentage && (
                      <div className="absolute top-2 left-2 z-10 bg-red-500 text-white text-xs font-bold px-2 py-1 rounded-full">
                        {deal.current_price.discount_percentage}% OFF
                      </div>
                    )}
                    
                    <ProductCard product={deal} />
                  </div>
                ))}
              </div>
            )}

            {/* Featured Deals Section */}
            {deals.length > 0 && (
              <div className="mt-16">
                <h2 className="text-2xl font-bold text-gray-900 mb-8 text-center">
                  Featured Deals
                </h2>
                
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                  {deals.slice(0, 3).map((deal) => (
                    <div key={`featured-${deal.id}`} className="bg-white rounded-lg shadow-lg border border-gray-200 overflow-hidden">
                      <div className="relative">
                        {deal.image_url ? (
                          <img
                            src={deal.image_url}
                            alt={deal.name}
                            className="w-full h-48 object-cover"
                          />
                        ) : (
                          <div className="w-full h-48 bg-gray-200 flex items-center justify-center">
                            <span className="text-gray-400 text-4xl">📦</span>
                          </div>
                        )}
                        
                        {deal.current_price?.discount_percentage && (
                          <div className="absolute top-4 right-4 bg-red-500 text-white text-lg font-bold px-3 py-1 rounded-full">
                            {deal.current_price.discount_percentage}% OFF
                          </div>
                        )}
                      </div>
                      
                      <div className="p-6">
                        <h3 className="text-xl font-semibold text-gray-900 mb-2">
                          {deal.name}
                        </h3>
                        
                        {deal.brand && (
                          <p className="text-sm text-gray-600 mb-3">
                            {deal.brand}
                          </p>
                        )}
                        
                        <div className="flex items-center justify-between mb-4">
                          <div className="flex items-center space-x-2">
                            <span className="text-2xl font-bold text-primary-600">
                              {deal.current_price ? formatPrice(deal.current_price.price) : 'N/A'}
                            </span>
                            {deal.current_price?.original_price && (
                              <span className="text-lg text-gray-500 line-through">
                                {formatPrice(deal.current_price.original_price)}
                              </span>
                            )}
                          </div>
                        </div>
                        
                        <div className="flex items-center justify-between text-sm text-gray-600">
                          <span>{deal.retailer?.display_name}</span>
                          {deal.current_price?.discount_percentage && (
                            <span className="text-green-600 font-medium">
                              Save {formatPrice(deal.current_price.original_price! - deal.current_price.price)}
                            </span>
                          )}
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </>
        )}
      </div>
    </div>
  );
};

export default DealsPage;




