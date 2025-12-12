#!/bin/bash

echo "AI Workflow Engine - Setup & Start"
echo "===================================="
echo ""

# Check if Python is installed
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed!"
    echo ""
    echo "Please install Python 3.9+ from:"
    echo "https://www.python.org/downloads/"
    exit 1
fi

echo "Python found:"
python3 --version

# Install dependencies
echo ""
echo "Installing dependencies..."
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "Failed to install dependencies!"
    exit 1
fi

echo ""
echo "Dependencies installed successfully!"

# Start the application
echo ""
echo "Starting AI Workflow Engine..."
echo "Access the application at: http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo ""

python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
