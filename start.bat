@echo off
REM Simple startup script for SQL Chatbot API

echo ================================
echo SQL Chatbot API - Startup Script
echo ================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.8+
    pause
    exit /b 1
)

REM Check .env file
if not exist .env (
    echo [WARNING] .env file not found
    echo Please copy .env.example to .env and configure it
    pause
    exit /b 1
)

echo [Step 1/1] Starting API Server...
echo.
python api_server.py

pause



