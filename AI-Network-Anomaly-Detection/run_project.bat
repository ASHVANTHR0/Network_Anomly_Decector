@echo off
TITLE NetworkGuard AI - Launcher
SETLOCAL EnableDelayedExpansion

echo.
echo  ##########################################################
echo  #                                                        #
echo  #          NetworkGuard AI - Anomaly Detection           #
echo  #                                                        #
echo  ##########################################################
echo.

:: Check for Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    py --version >nul 2>&1
    if !errorlevel! neq 0 (
        echo [ERROR] Python not found. Please install Python.
        pause
        exit /b
    ) else (
        set PY_CMD=py
    )
) else (
    set PY_CMD=python
)

:: Check for Node.js
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js not found. Please install Node.js.
    pause
    exit /b
)

echo [1/3] Checking Backend Dependencies...
cd backend
%PY_CMD% -m pip install -r requirements.txt >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Failed to install some backend dependencies. Continuing...
)
cd ..

echo [2/3] Checking Frontend Dependencies...
cd frontend
if not exist node_modules (
    echo [INFO] node_modules not found, running npm install...
    call npm install
)
cd ..

echo [3/3] Starting System (FastAPI + Frontend)...

:: Start Backend on port 8000
start "NetworkGuard AI - Backend" cmd /k "cd backend && %PY_CMD% -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload"

:: Start Frontend on port 3000
start "NetworkGuard AI - Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ----------------------------------------------------------
echo  Backend URL:   http://localhost:8000
echo  Frontend URL:  http://localhost:3000
echo  API Docs:      http://localhost:8000/docs
echo ----------------------------------------------------------
echo.
echo System is launching in separate windows!
echo Press any key to close this launcher.
pause >nul
