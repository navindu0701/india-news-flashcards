#!/bin/bash

# Setup script for News Aggregator project

set -e

echo "🚀 Setting up Daily News Aggregator"
echo "===================================="
echo ""

# Create virtual environment
echo "📦 Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p data/raw
mkdir -p data/translated
mkdir -p data/simplified
mkdir -p reports
mkdir -p logs

# Copy config template if it doesn't exist
if [ ! -f "config.yaml" ]; then
    echo "⚠️  config.yaml not found. Using template..."
    echo "Please update config.yaml with your NewsAPI key"
fi

# Make scripts executable
echo "🔧 Making scripts executable..."
chmod +x scripts/*.py
chmod +x scripts/main.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "   1. Get a free NewsAPI key at https://newsapi.org"
echo "   2. Update config.yaml with your API key"
echo "   3. Run: python scripts/main.py"
echo ""
echo "💡 To activate the environment in the future:"
echo "   source venv/bin/activate"
echo ""
