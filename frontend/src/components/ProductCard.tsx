import React from 'react';
import { Product } from '../types';

interface ProductCardProps {
  product: Product;
  showRetailer?: boolean;
  showPriceHistory?: boolean;
}

const ProductCard: React.FC<ProductCardProps> = ({ 
  product, 
  showRetailer = true,
  showPriceHistory = false 
}) => {
  const formatPrice = (price: number) => {
    return new Intl.NumberFormat('en-ZA', {
      style: 'currency',
      currency: 'ZAR'
    }).format(price);
  };

  const getPriceTrendColor = (trend?: string) => {
    switch (trend) {
      case 'up':
        return 'text-red-600';
      case 'down':
        return 'text-green-600';
      default:
        return 'text-gray-600';
    }
  };

  const getPriceTrendIcon = (trend?: string) => {
    switch (trend) {
      case 'up':
        return '↗';
      case 'down':
        return '↘';
      default:
        return '→';
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow duration-200 overflow-hidden">
      {/* Product Image */}
      <div className="aspect-w-16 aspect-h-12 bg-gray-200">
        {product.image_url ? (
          <img
            src={product.image_url}
            alt={product.name}
            className="w-full h-48 object-cover"
            onError={(e) => {
              (e.target as HTMLImageElement).src = '/placeholder-product.png';
            }}
          />
        ) : (
          <div className="w-full h-48 bg-gray-200 flex items-center justify-center">
            <span className="text-gray-400 text-4xl">📦</span>
          </div>
        )}
      </div>

      {/* Product Info */}
      <div className="p-4">
        {/* Product Name */}
        <h3 className="text-lg font-semibold text-gray-900 mb-2 line-clamp-2">
          {product.name}
        </h3>

        {/* Brand */}
        {product.brand && (
          <p className="text-sm text-gray-600 mb-2">
            {product.brand}
          </p>
        )}

        {/* Size/Unit */}
        {product.size && (
          <p className="text-sm text-gray-500 mb-2">
            {product.size}
          </p>
        )}

        {/* Price */}
        <div className="flex items-center justify-between mb-2">
          <div className="flex items-center space-x-2">
            <span className="text-2xl font-bold text-primary-600">
              {product.current_price ? formatPrice(product.current_price.price) : 'N/A'}
            </span>
            {product.current_price?.is_on_sale && product.current_price.original_price && (
              <span className="text-sm text-gray-500 line-through">
                {formatPrice(product.current_price.original_price)}
              </span>
            )}
          </div>
          
          {showPriceHistory && product.price_trend && (
            <span className={`text-sm font-medium ${getPriceTrendColor(product.price_trend)}`}>
              {getPriceTrendIcon(product.price_trend)}
            </span>
          )}
        </div>

        {/* Discount Badge */}
        {product.current_price?.is_on_sale && product.current_price.discount_percentage && (
          <div className="inline-block bg-red-100 text-red-800 text-xs font-semibold px-2 py-1 rounded-full mb-2">
            {product.current_price.discount_percentage}% OFF
          </div>
        )}

        {/* Retailer */}
        {showRetailer && product.retailer && (
          <div className="flex items-center justify-between text-sm text-gray-600">
            <span>{product.retailer.display_name}</span>
            {product.retailer.logo_url && (
              <img
                src={product.retailer.logo_url}
                alt={product.retailer.display_name}
                className="h-4 w-auto"
              />
            )}
          </div>
        )}

        {/* Category */}
        {product.category && (
          <div className="mt-2">
            <span className="inline-block bg-gray-100 text-gray-700 text-xs px-2 py-1 rounded">
              {product.category.name}
            </span>
          </div>
        )}

        {/* Action Buttons */}
        <div className="mt-4 flex space-x-2">
          <button className="flex-1 bg-primary-600 text-white py-2 px-4 rounded-md hover:bg-primary-700 transition-colors text-sm font-medium">
            View Details
          </button>
          <button className="px-4 py-2 border border-gray-300 text-gray-700 rounded-md hover:bg-gray-50 transition-colors text-sm font-medium">
            Compare
          </button>
        </div>
      </div>
    </div>
  );
};

export default ProductCard;




