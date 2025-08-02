#!/bin/bash

echo "🧠 NewsSense - AI News Intelligence Agent"
echo "==============================================="
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "Please install Python 3.8+ and try again"
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ app.py not found"
    echo "Please run this script from the NewsSense project directory"
    exit 1
fi

# Install requirements if needed
echo "📦 Checking dependencies..."
python3 -c "import streamlit" &> /dev/null
if [ $? -ne 0 ]; then
    echo "Installing requirements..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install requirements"
        exit 1
    fi
fi

# Create data directory
mkdir -p data/vector_db

echo
echo "🚀 Starting NewsSense..."
echo "📱 The app will open in your default browser"
echo "🌐 URL: http://localhost:8501"
echo "⏹️  Press Ctrl+C to stop the application"
echo "==============================================="
echo

# Start the application
python3 -m streamlit run app.py

echo
echo "👋 NewsSense stopped. Goodbye!"
