#!/bin/bash
# Simple startup script for SQL Chatbot API

echo "================================"
echo "SQL Chatbot API - Startup Script"
echo "================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python not found. Please install Python 3.8+"
    exit 1
fi

# Check .env file
if [ ! -f .env ]; then
    echo "[WARNING] .env file not found"
    echo "Please copy .env.example to .env and configure it"
    exit 1
fi

echo "[Step 1/1] Starting API Server..."
echo ""
python3 api_server.py



