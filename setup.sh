#!/bin/bash

# Food Price Crawler Setup Script
echo "🛒 Setting up Food Price Crawler..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! docker compose version &> /dev/null; then
    echo "❌ Docker Compose is not available. Please install Docker Compose first."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp env.example .env
    echo "✅ .env file created. Please review and update the configuration."
fi

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p backend/logs
mkdir -p frontend/build
mkdir -p data/postgres
mkdir -p data/redis

# Set permissions
echo "🔐 Setting permissions..."
chmod +x setup.sh
chmod +x scripts/*.sh

# Build and start services
echo "🐳 Building and starting Docker containers..."
docker compose build

echo "🚀 Starting services..."
docker compose up -d postgres redis

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

# Run database migrations and seed data
echo "🗄️ Setting up database..."
docker compose exec backend python scripts/seed_data.py

echo "✅ Setup complete!"
echo ""
echo "🌐 Services are now running:"
echo "   - Frontend: http://localhost:3000"
echo "   - Backend API: http://localhost:8000"
echo "   - API Documentation: http://localhost:8000/docs"
echo ""
echo "📋 Next steps:"
echo "   1. Review the .env file configuration"
echo "   2. Start scraping: docker compose up -d"
echo "   3. Monitor logs: docker compose logs -f"
echo ""
echo "🛠️ Useful commands:"
echo "   - Stop services: docker compose down"
echo "   - View logs: docker compose logs -f [service_name]"
echo "   - Restart service: docker compose restart [service_name]"
echo "   - Access database: docker compose exec postgres psql -U user -d food_price_crawler"
