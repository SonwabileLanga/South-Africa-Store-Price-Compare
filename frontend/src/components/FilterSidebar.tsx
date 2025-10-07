import React from 'react';
import { SearchFilters, Retailer, Category } from '../types';

interface FilterSidebarProps {
  filters: SearchFilters;
  retailers: Retailer[];
  categories: Category[];
  onFilterChange: (filters: Partial<SearchFilters>) => void;
  onClearFilters: () => void;
}

const FilterSidebar: React.FC<FilterSidebarProps> = ({
  filters,
  retailers,
  categories,
  onFilterChange,
  onClearFilters
}) => {
  const handleRetailerChange = (retailerId: number, checked: boolean) => {
    const currentRetailers = filters.retailer_id ? [filters.retailer_id] : [];
    
    if (checked) {
      onFilterChange({ retailer_id: retailerId });
    } else {
      onFilterChange({ retailer_id: undefined });
    }
  };

  const handleCategoryChange = (categoryId: number, checked: boolean) => {
    if (checked) {
      onFilterChange({ category_id: categoryId });
    } else {
      onFilterChange({ category_id: undefined });
    }
  };

  const handlePriceRangeChange = (field: 'min_price' | 'max_price', value: string) => {
    const numValue = value ? parseFloat(value) : undefined;
    onFilterChange({ [field]: numValue });
  };

  const handleBrandChange = (brand: string) => {
    onFilterChange({ brand: brand || undefined });
  };

  const handleSaleOnlyChange = (checked: boolean) => {
    onFilterChange({ on_sale_only: checked || undefined });
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
      <div className="flex justify-between items-center mb-6">
        <h3 className="text-lg font-semibold text-gray-900">Filters</h3>
        <button
          onClick={onClearFilters}
          className="text-sm text-primary-600 hover:text-primary-700"
        >
          Clear all
        </button>
      </div>

      <div className="space-y-6">
        {/* Retailers */}
        <div>
          <h4 className="text-sm font-medium text-gray-900 mb-3">Retailers</h4>
          <div className="space-y-2">
            {retailers.map((retailer) => (
              <label key={retailer.id} className="flex items-center">
                <input
                  type="radio"
                  name="retailer"
                  checked={filters.retailer_id === retailer.id}
                  onChange={(e) => handleRetailerChange(retailer.id, e.target.checked)}
                  className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300"
                />
                <span className="ml-2 text-sm text-gray-700">{retailer.display_name}</span>
              </label>
            ))}
          </div>
        </div>

        {/* Categories */}
        <div>
          <h4 className="text-sm font-medium text-gray-900 mb-3">Categories</h4>
          <div className="space-y-2 max-h-40 overflow-y-auto">
            {categories.map((category) => (
              <label key={category.id} className="flex items-center">
                <input
                  type="radio"
                  name="category"
                  checked={filters.category_id === category.id}
                  onChange={(e) => handleCategoryChange(category.id, e.target.checked)}
                  className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300"
                />
                <span className="ml-2 text-sm text-gray-700">{category.name}</span>
              </label>
            ))}
          </div>
        </div>

        {/* Price Range */}
        <div>
          <h4 className="text-sm font-medium text-gray-900 mb-3">Price Range</h4>
          <div className="space-y-3">
            <div>
              <label className="block text-xs text-gray-600 mb-1">Min Price (R)</label>
              <input
                type="number"
                value={filters.min_price || ''}
                onChange={(e) => handlePriceRangeChange('min_price', e.target.value)}
                placeholder="0"
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>
            <div>
              <label className="block text-xs text-gray-600 mb-1">Max Price (R)</label>
              <input
                type="number"
                value={filters.max_price || ''}
                onChange={(e) => handlePriceRangeChange('max_price', e.target.value)}
                placeholder="1000"
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>
          </div>
        </div>

        {/* Brand */}
        <div>
          <h4 className="text-sm font-medium text-gray-900 mb-3">Brand</h4>
          <input
            type="text"
            value={filters.brand || ''}
            onChange={(e) => handleBrandChange(e.target.value)}
            placeholder="Enter brand name"
            className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
          />
        </div>

        {/* On Sale Only */}
        <div>
          <label className="flex items-center">
            <input
              type="checkbox"
              checked={filters.on_sale_only || false}
              onChange={(e) => handleSaleOnlyChange(e.target.checked)}
              className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
            />
            <span className="ml-2 text-sm text-gray-700">On sale only</span>
          </label>
        </div>
      </div>
    </div>
  );
};

export default FilterSidebar;




