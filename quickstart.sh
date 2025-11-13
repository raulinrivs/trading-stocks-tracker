#!/usr/bin/env bash
# Quick start script for development

set -e

echo "🚀 Ações - Quick Start"
echo ""

if command -v docker-compose &> /dev/null; then
    echo "✅ Docker Compose found"
    echo "Starting services..."
    docker-compose up -d --build
    
    echo ""
    echo "Waiting for services to be ready..."
    sleep 5
    
    echo "Running migrations..."
    docker-compose exec -T web python manage.py migrate
    
    echo "Loading sample data..."
    docker-compose exec -T web python manage.py loaddata trades/fixtures/sample_transactions.json || true
    
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "📍 Access the application:"
    echo "   - API: http://localhost:8000/api/transactions/"
    echo "   - Swagger: http://localhost:8000/api/docs/"
    echo "   - Frontend: http://localhost:5173/"
    echo ""
    echo "To view logs: docker-compose logs -f"
    echo "To stop: docker-compose down"
else
    echo "❌ Docker Compose not found"
    echo "Please install Docker and Docker Compose, or follow manual setup in docs/SETUP.md"
    exit 1
fi
