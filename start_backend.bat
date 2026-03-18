@echo off
echo Starting Backend Server...
cd /d "%~dp0backend"
.\venv\Scripts\python.exe app.py
pause
