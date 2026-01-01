#!/bin/bash

echo "🚀 Setting up Django Backend..."
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "✨ Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create .env if not exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your configuration"
fi

# Run migrations
echo "🔨 Running migrations..."
python manage.py makemigrations
python manage.py migrate

# Create superuser
echo ""
echo "👤 Create admin user (superuser):"
python manage.py createsuperuser

# Setup initial data
echo ""
echo "📊 Setting up initial data..."
python setup_initial_data.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the server, run:"
echo "  source venv/bin/activate  # Activate virtual environment"
echo "  python manage.py runserver"
echo ""
echo "Then open: http://localhost:8000/admin"
