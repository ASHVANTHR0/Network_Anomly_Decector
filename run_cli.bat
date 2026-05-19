@echo off
echo Starting AI Network Anomaly Detection System...

echo [1/2] Starting backend (FastAPI on port 8000)...
start "Backend" cmd /k "cd /d %~dp0AI-Network-Anomaly-Detection\backend && py -m uvicorn app.main:app --reload --port 8000"

timeout /t 2 /nobreak >nul

echo [2/2] Starting frontend (Vite on port 3000)...
start "Frontend" cmd /k "cd /d %~dp0AI-Network-Anomaly-Detection\frontend && npm run dev"

echo.
echo Both servers are starting:
echo   Backend  -^> http://localhost:8000
echo   Frontend -^> http://localhost:3000
echo.
echo Close the opened terminal windows to stop the servers.
