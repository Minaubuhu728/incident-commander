#!/bin/bash
# Setup script for Incident Commander

set -e

echo "Setting up Incident Commander..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
pip install -e ".[dev]"

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp config/production.yaml.example .env
    echo "Please edit .env with your configuration"
fi

echo "Setup complete!"
echo ""
echo "To start the application:"
echo "  source venv/bin/activate"
echo "  uvicorn src.main:app --reload"
