#!/bin/bash
# Run tests for Incident Commander

set -e

echo "Running tests..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run linter
echo "Running ruff..."
ruff check src/ tests/

# Run type checker
echo "Running mypy..."
mypy src/ --ignore-missing-imports

# Run tests with coverage
echo "Running pytest..."
pytest tests/ -v --cov=src --cov-report=term-missing

echo "All tests passed!"
