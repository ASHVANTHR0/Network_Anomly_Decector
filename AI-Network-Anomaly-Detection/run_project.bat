@echo off
title AI Network Anomaly Detection - Launcher

echo ============================================
echo  AI Network Anomaly Detection System
echo ============================================
echo.

:: Get the directory of this batch file
set "PROJECT_DIR=%~dp0"
set "BACKEND_DIR=%PROJECT_DIR%backend"
set "FRONTEND_DIR=%PROJECT_DIR%frontend"

:: Start backend in a new window
echo [1/2] Starting Backend (FastAPI)...
start "Backend - FastAPI" cmd /k "cd /d "%BACKEND_DIR%" && py -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

:: Small delay to let backend start first
timeout /t 2 /nobreak >nul

:: Start frontend in a new window
echo [2/2] Starting Frontend (Vite)...
start "Frontend - Vite" cmd /k "cd /d "%FRONTEND_DIR%" && npm run dev"

echo.
echo ============================================
echo  Services starting in separate windows:
echo    Backend  : http://localhost:8000
echo    Frontend : http://localhost:3000
echo    API Docs : http://localhost:8000/docs
echo ============================================
echo.
echo Close the opened terminal windows to stop the services.
pause
