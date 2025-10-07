import React, { useState, useEffect } from 'react';
import SearchBar from '../components/SearchBar';
import PriceComparisonChart from '../components/PriceComparisonChart';
import { PriceComparison } from '../types';
import { pricesApi } from '../services/api';

const ComparePage: React.FC = () => {
  const [comparisons, setComparisons] = useState<PriceComparison[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    loadComparisons();
  }, []);

  const loadComparisons = async () => {
    try {
      setLoading(true);
      setError(null);
      
      const results = await pricesApi.comparePrices({ limit: 20 });
      setComparisons(results);
      
    } catch (err) {
      setError('Failed to load price comparisons');
      console.error('Error loading comparisons:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async (query: string) => {
    try {
      setLoading(true);
      setError(null);
      setSearchQuery(query);
      
      const results = await pricesApi.comparePrices({ 
        product_name: query,
        limit: 20 
      });
      setComparisons(results);
      
    } catch (err) {
      setError('Failed to search comparisons');
      console.error('Search error:', err);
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
          <h1 className="text-3xl font-bold text-gray-900 mb-4">Price Comparison</h1>
          <p className="text-lg text-gray-600 mb-6">
            Compare prices across different retailers to find the best deals
          </p>
          <div className="max-w-2xl">
            <SearchBar 
              onSearch={handleSearch}
              placeholder="Search for products to compare..."
            />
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
              onClick={loadComparisons}
              className="px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
            >
              Try Again
            </button>
          </div>
        )}

        {/* Results */}
        {!loading && !error && (
          <>
            {comparisons.length === 0 ? (
              <div className="text-center py-12">
                <div className="text-gray-400 text-6xl mb-4">📊</div>
                <h3 className="text-lg font-medium text-gray-900 mb-2">
                  {searchQuery ? 'No comparisons found' : 'No price comparisons available'}
                </h3>
                <p className="text-gray-600">
                  {searchQuery 
                    ? 'Try searching for a different product'
                    : 'Search for a product to see price comparisons'
                  }
                </p>
              </div>
            ) : (
              <div className="space-y-8">
                {/* Search Results Header */}
                {searchQuery && (
                  <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4">
                    <h2 className="text-lg font-semibold text-gray-900">
                      Results for "{searchQuery}"
                    </h2>
                    <p className="text-sm text-gray-600">
                      {comparisons.length} product{comparisons.length !== 1 ? 's' : ''} found
                    </p>
                  </div>
                )}

                {/* Comparison Cards */}
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {comparisons.map((comparison, index) => (
                    <div key={index} className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                      <div className="mb-4">
                        <h3 className="text-xl font-semibold text-gray-900 mb-2">
                          {comparison.product_name}
                        </h3>
                        {comparison.brand && (
                          <p className="text-sm text-gray-600 mb-2">
                            Brand: {comparison.brand}
                          </p>
                        )}
                        {comparison.category && (
                          <p className="text-sm text-gray-500">
                            Category: {comparison.category}
                          </p>
                        )}
                      </div>

                      <PriceComparisonChart comparison={comparison} />

                      {/* Quick Stats */}
                      <div className="mt-6 grid grid-cols-2 gap-4 text-sm">
                        <div className="bg-gray-50 rounded-lg p-3">
                          <div className="text-gray-600">Average Price</div>
                          <div className="font-semibold text-lg">
                            {comparison.average_price ? formatPrice(comparison.average_price) : 'N/A'}
                          </div>
                        </div>
                        <div className="bg-gray-50 rounded-lg p-3">
                          <div className="text-gray-600">Price Range</div>
                          <div className="font-semibold text-lg">
                            {comparison.price_range ? formatPrice(comparison.price_range) : 'N/A'}
                          </div>
                        </div>
                      </div>

                      {/* Retailers Count */}
                      <div className="mt-4 text-sm text-gray-600">
                        Available at {comparison.prices.length} retailer{comparison.prices.length !== 1 ? 's' : ''}
                      </div>
                    </div>
                  ))}
                </div>

                {/* Load More Button */}
                {comparisons.length >= 20 && (
                  <div className="text-center">
                    <button className="px-6 py-3 bg-primary-600 text-white rounded-md hover:bg-primary-700 transition-colors">
                      Load More Comparisons
                    </button>
                  </div>
                )}
              </div>
            )}
          </>
        )}
      </div>
    </div>
  );
};

export default ComparePage;




