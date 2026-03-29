#!/bin/bash

# YouTube Downloader - Startup Script

echo "YouTube Downloader Startup"
echo "========================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    exit 1
fi

# Check if FFmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "Warning: FFmpeg is not installed or not in PATH"
    echo "FFmpeg is required for audio conversion"
    echo "Install from: https://ffmpeg.org/download.html"
fi

echo "Starting YouTube Downloader..."
echo ""

# Navigate to backend directory
cd backend

# Check if requirements are installed
if ! python3 -c "import flask" 2>/dev/null; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
    echo ""
fi

# Start the Flask app
echo "Backend server starting on http://localhost:5000"
echo "Frontend available at frontend/index.html"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py
