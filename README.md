# Food Price Crawler API

A comprehensive food price comparison system for South African online retailers, built with FastAPI, Playwright, and React.

## Features

- **Web Scraping**: Automated price scraping from major SA retailers using Playwright
- **Price Comparison**: Real-time price comparison across multiple retailers
- **REST API**: FastAPI backend with comprehensive endpoints
- **Modern Frontend**: React-based web interface with responsive design
- **Database**: PostgreSQL for storing product and price data
- **Scheduling**: Automated scraping with configurable intervals

## Supported Retailers

- Checkers Sixty60
- Pick n Pay Online
- Woolworths Online
- Spar Online
- Food Lover's Market

## Tech Stack

### Backend
- FastAPI (Python web framework)
- Playwright (Web scraping)
- PostgreSQL (Database)
- SQLAlchemy (ORM)
- Celery (Task queue)
- Redis (Cache)

### Frontend
- React 18
- TypeScript
- Tailwind CSS
- Chart.js (Price visualization)
- Axios (HTTP client)

## Quick Start

1. Clone the repository
2. Install dependencies: `make install`
3. Set up environment variables: `cp .env.example .env`
4. Start the services: `make up`
5. Access the application at `http://localhost:3000`

## Project Structure

```
├── backend/           # FastAPI backend
├── frontend/          # React frontend
├── scrapers/          # Playwright scrapers
├── docker-compose.yml # Docker configuration
└── Makefile          # Development commands
```

# Food Price Crawler API - Updated Tue Oct  7 01:21:12 PM CAT 2025
