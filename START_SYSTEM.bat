@echo off
REM ═════════════════════════════════════════════════════════════════
REM   Archaeological Image Processing System - Automatic Launcher
REM ═════════════════════════════════════════════════════════════════

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                                                            ║
echo ║     ARCHAEOLOGICAL IMAGE PROCESSING SYSTEM                 ║
echo ║                   Starting Services...                      ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Set project directory
set "PROJECT_DIR=C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning"

REM Change to project directory
cd /d "%PROJECT_DIR%"

if errorlevel 1 (
    echo ❌ ERROR: Could not change to project directory
    echo.
    echo Project path: %PROJECT_DIR%
    echo Please verify the path exists
    pause
    exit /b 1
)

echo ✅ Project directory: %PROJECT_DIR%
echo.

REM Kill any existing Python processes (gracefully first)
echo 🛑 Stopping any existing servers...
taskkill /F /IM python.exe /T 2>nul
timeout /t 2 /nobreak >nul

echo ✅ Cleared old processes
echo.

REM Verify Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python not found in PATH
    echo Please install Python 3.10+ or add it to your PATH
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Display what's about to start
echo ╔════════════════════════════════════════════════════════════╗
echo ║                  Starting Services...                      ║
echo ╠════════════════════════════════════════════════════════════╣
echo ║                                                            ║
echo ║  🔷 Backend Server:  port 8000                             ║
echo ║  🔷 Frontend Server: port 8080                             ║
echo ║                                                            ║
echo ║  The browser will open automatically                       ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Start Backend Server in new window
echo Starting Backend Server (port 8000)...
start "Archaeological Image Processing - Backend" cmd /k ^
  "title Archaeological Image Processing - Backend (Port 8000) && ^
  cd /d "%PROJECT_DIR%" && ^
  echo. && ^
  echo Starting Backend... && ^
  python -m uvicorn main:app --host 127.0.0.1 --port 8000"

REM Wait for backend to initialize
timeout /t 4 /nobreak >nul

REM Start Frontend Server in new window
echo Starting Frontend Server (port 8080)...
start "Archaeological Image Processing - Frontend" cmd /k ^
  "title Archaeological Image Processing - Frontend (Port 8080) && ^
  cd /d "%PROJECT_DIR%" && ^
  echo. && ^
  echo Starting Frontend... && ^
  python serve_frontend.py"

echo.
echo ✅ Both servers are starting...
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                                                            ║
echo ║              🌐 WEB INTERFACE                              ║
echo ║                                                            ║
echo ║         http://127.0.0.1:8080                              ║
echo ║                                                            ║
echo ║  If browser doesn't open automatically:                    ║
echo ║  1. Open your web browser                                 ║
echo ║  2. Go to: http://127.0.0.1:8080                          ║
echo ║                                                            ║
echo ║              📊 API DOCUMENTATION                           ║
echo ║                                                            ║
echo ║         http://127.0.0.1:8000/docs                         ║
echo ║                                                            ║
echo ║  Keep both terminal windows open while using              ║
echo ║  Close them when you're done                              ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
pause
