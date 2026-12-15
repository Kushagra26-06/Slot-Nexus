@echo off
cd /d "%~dp0backend"
start "SlotWise Server" cmd /k "uvicorn app.main:app --reload --port 8001"
timeout /t 3 /nobreak >nul
start "" http://127.0.0.1:8001
