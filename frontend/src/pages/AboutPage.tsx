import React from 'react';

const AboutPage: React.FC = () => {
  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            About Food Price Crawler
          </h1>
          <p className="text-xl text-gray-600">
            Helping South African consumers make informed shopping decisions
          </p>
        </div>

        {/* Mission Section */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Our Mission</h2>
          <p className="text-gray-600 leading-relaxed">
            Food Price Crawler is dedicated to helping South African consumers save money on their grocery shopping 
            by providing real-time price comparisons across major retailers. We believe that everyone deserves access 
            to transparent pricing information to make the best purchasing decisions for their families.
          </p>
        </div>

        {/* Features Section */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12">
          <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div className="text-3xl mb-4">🔄</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-3">Real-time Updates</h3>
            <p className="text-gray-600">
              Our system continuously monitors prices across major South African retailers to ensure you always have 
              the most current information.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div className="text-3xl mb-4">📊</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-3">Price Trends</h3>
            <p className="text-gray-600">
              Track price changes over time to identify the best times to buy and spot seasonal patterns in pricing.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div className="text-3xl mb-4">🏪</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-3">Multiple Retailers</h3>
            <p className="text-gray-600">
              Compare prices across Checkers Sixty60, Pick n Pay, Woolworths, and other major South African retailers.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div className="text-3xl mb-4">💰</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-3">Save Money</h3>
            <p className="text-gray-600">
              Find the best deals and discounts to maximize your savings on every grocery shopping trip.
            </p>
          </div>
        </div>

        {/* Technology Section */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Technology</h2>
          <p className="text-gray-600 mb-6">
            Food Price Crawler is built using modern web technologies to ensure fast, reliable, and accurate price monitoring:
          </p>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Backend</h3>
              <ul className="text-gray-600 space-y-1">
                <li>• FastAPI for high-performance API</li>
                <li>• PostgreSQL for reliable data storage</li>
                <li>• Playwright for web scraping</li>
                <li>• Celery for background tasks</li>
                <li>• Redis for caching</li>
              </ul>
            </div>
            
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Frontend</h3>
              <ul className="text-gray-600 space-y-1">
                <li>• React 18 with TypeScript</li>
                <li>• Tailwind CSS for styling</li>
                <li>• Chart.js for data visualization</li>
                <li>• Responsive design</li>
                <li>• Progressive Web App features</li>
              </ul>
            </div>
          </div>
        </div>

        {/* Supported Retailers */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Supported Retailers</h2>
          <p className="text-gray-600 mb-6">
            We currently monitor prices from these major South African retailers:
          </p>
          
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {[
              { name: 'Checkers Sixty60', description: 'Online grocery delivery' },
              { name: 'Pick n Pay Online', description: 'Supermarket chain' },
              { name: 'Woolworths Online', description: 'Premium grocery store' },
              { name: 'Spar Online', description: 'Convenience store chain' },
              { name: 'Food Lover\'s Market', description: 'Fresh produce specialist' },
              { name: 'Makro', description: 'Wholesale retailer' }
            ].map((retailer, index) => (
              <div key={index} className="border border-gray-200 rounded-lg p-4">
                <h3 className="font-semibold text-gray-900">{retailer.name}</h3>
                <p className="text-sm text-gray-600">{retailer.description}</p>
              </div>
            ))}
          </div>
        </div>

        {/* Contact Section */}
        <div className="bg-primary-50 rounded-lg p-8 text-center">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Get in Touch</h2>
          <p className="text-gray-600 mb-6">
            Have questions, suggestions, or found a bug? We'd love to hear from you!
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a
              href="mailto:contact@foodpricecrawler.co.za"
              className="px-6 py-3 bg-primary-600 text-white rounded-md hover:bg-primary-700 transition-colors"
            >
              Contact Us
            </a>
            <a
              href="https://github.com/foodpricecrawler"
              className="px-6 py-3 border border-primary-600 text-primary-600 rounded-md hover:bg-primary-50 transition-colors"
            >
              View on GitHub
            </a>
          </div>
        </div>
      </div>
    </div>
  );
};

export default AboutPage;




