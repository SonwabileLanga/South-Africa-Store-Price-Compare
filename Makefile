.PHONY: help install up down build clean test lint

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Install all dependencies
	@echo "Installing backend dependencies..."
	cd backend && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && npm install
	@echo "Installing Playwright browsers..."
	cd backend && playwright install

up: ## Start all services
	docker-compose up -d

down: ## Stop all services
	docker-compose down

build: ## Build all Docker images
	docker-compose build

clean: ## Clean up containers and volumes
	docker-compose down -v
	docker system prune -f

test: ## Run tests
	cd backend && python -m pytest
	cd frontend && npm test

lint: ## Run linters
	cd backend && flake8 . && black --check .
	cd frontend && npm run lint

dev: ## Start development environment
	docker-compose up postgres redis
	@echo "Starting backend in development mode..."
	cd backend && python main.py &
	@echo "Starting frontend in development mode..."
	cd frontend && npm start

migrate: ## Run database migrations
	cd backend && alembic upgrade head

seed: ## Seed database with initial data
	cd backend && python scripts/seed_data.py

