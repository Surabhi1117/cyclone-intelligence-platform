@echo off
echo ========================================================
echo   Starting Tropical Cyclone AI Platform (Live Edition)
echo   Mode: LIVE CURRENT CYCLONES ONLY
echo ========================================================

set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

echo [1/2] Launching Backend Gateway (FastAPI + Live Ingestion Daemon)...
start "CycloneAI-Backend" cmd /k "cd /d %SCRIPT_DIR%backend && python api\main.py"

echo [2/2] Launching Frontend Dashboard (Vite + React)...
start "CycloneAI-Frontend" cmd /k "cd /d %SCRIPT_DIR%frontend && npm run dev"

timeout /t 3 >nul
echo.
echo ========================================================
echo   Platform online!
echo   - Local Dashboard:  http://localhost:5173
echo   - Backend REST API: http://localhost:8000/docs
echo   - Active Storms:    Only live currently happening systems
echo   - Historical:       Past cyclones available in History Replay tab
echo ========================================================
pause
