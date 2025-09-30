#!/bin/bash

echo "Starting Internship Recommendation Engine..."
echo

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "Warning: Virtual environment not detected."
    echo "Please activate your virtual environment first:"
    echo "  source venv/bin/activate"
    echo
fi

# Install/update dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo
echo "Starting application..."
echo "Application will be available at: http://127.0.0.1:5000"
echo "Press Ctrl+C to stop the application"
echo

python -m src.main
