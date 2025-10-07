import React from 'react';
import { PriceComparison } from '../types';

interface PriceComparisonChartProps {
  comparison: PriceComparison;
}

const PriceComparisonChart: React.FC<PriceComparisonChartProps> = ({ comparison }) => {
  const formatPrice = (price: number) => {
    return new Intl.NumberFormat('en-ZA', {
      style: 'currency',
      currency: 'ZAR'
    }).format(price);
  };

  const getRetailerColor = (retailerName: string) => {
    const colors = [
      'bg-blue-500',
      'bg-green-500',
      'bg-red-500',
      'bg-yellow-500',
      'bg-purple-500',
      'bg-pink-500',
      'bg-indigo-500',
      'bg-orange-500'
    ];
    
    const index = retailerName.length % colors.length;
    return colors[index];
  };

  const maxPrice = Math.max(...comparison.prices.map(p => p.price));
  const minPrice = Math.min(...comparison.prices.map(p => p.price));

  return (
    <div className="space-y-4">
      {/* Price Range */}
      <div className="flex justify-between text-sm text-gray-600">
        <span>Lowest: {formatPrice(minPrice)}</span>
        <span>Highest: {formatPrice(maxPrice)}</span>
        <span>Range: {formatPrice(comparison.price_range || 0)}</span>
      </div>

      {/* Price Bars */}
      <div className="space-y-2">
        {comparison.prices
          .sort((a, b) => b.price - a.price)
          .map((price, index) => {
            const percentage = ((price.price - minPrice) / (maxPrice - minPrice)) * 100;
            const isCheapest = price.price === minPrice;
            const isMostExpensive = price.price === maxPrice;
            
            return (
              <div key={index} className="space-y-1">
                <div className="flex justify-between items-center text-sm">
                  <span className="font-medium">
                    {price.retailer?.display_name || 'Unknown Retailer'}
                  </span>
                  <div className="flex items-center space-x-2">
                    <span className="font-bold text-lg">
                      {formatPrice(price.price)}
                    </span>
                    {isCheapest && (
                      <span className="bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full">
                        Best Price
                      </span>
                    )}
                    {isMostExpensive && (
                      <span className="bg-red-100 text-red-800 text-xs px-2 py-1 rounded-full">
                        Highest
                      </span>
                    )}
                    {price.is_on_sale && (
                      <span className="bg-orange-100 text-orange-800 text-xs px-2 py-1 rounded-full">
                        On Sale
                      </span>
                    )}
                  </div>
                </div>
                
                <div className="relative">
                  <div className="w-full bg-gray-200 rounded-full h-3">
                    <div
                      className={`h-3 rounded-full ${getRetailerColor(price.retailer?.display_name || 'default')} transition-all duration-500`}
                      style={{ width: `${Math.max(percentage, 10)}%` }}
                    ></div>
                  </div>
                </div>
              </div>
            );
          })}
      </div>

      {/* Average Price */}
      {comparison.average_price && (
        <div className="pt-2 border-t border-gray-200">
          <div className="flex justify-between items-center text-sm">
            <span className="font-medium text-gray-600">Average Price:</span>
            <span className="font-bold text-lg text-gray-900">
              {formatPrice(comparison.average_price)}
            </span>
          </div>
        </div>
      )}

      {/* Savings Information */}
      {comparison.cheapest_price && comparison.most_expensive_price && (
        <div className="bg-green-50 rounded-lg p-3">
          <div className="text-sm text-green-800">
            <span className="font-medium">Potential Savings:</span>{' '}
            {formatPrice(comparison.most_expensive_price.price - comparison.cheapest_price.price)} by choosing{' '}
            {comparison.cheapest_price.retailer?.display_name}
          </div>
        </div>
      )}
    </div>
  );
};

export default PriceComparisonChart;




