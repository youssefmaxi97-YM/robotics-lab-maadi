@echo off
title Robotics Lab (Maadi) - Local Launcher
echo ================================================================
echo   ROBOTICS LAB (MAADI) - LOCAL FULL-STACK LAUNCHER (WINDOWS)
echo ================================================================

set "PY_EXE=python"
if exist "%LOCALAPPDATA%\Python\bin\python.exe" (
    set "PY_EXE=%LOCALAPPDATA%\Python\bin\python.exe"
)

echo [1/2] Launching Wagtail CMS Backend (http://127.0.0.1:8000)...
start "Robotics Lab Backend (Wagtail)" cmd /k "cd /d "%~dp0backend" && (if not exist .venv "%PY_EXE%" -m venv .venv) && call .venv\Scripts\activate && python -m pip install -r requirements-local.txt && set DJANGO_SETTINGS_MODULE=robotics_lab.settings.dev && python manage.py makemigrations home --no-input && python manage.py migrate --no-input && python manage.py seed_robotics_lab && python manage.py runserver 127.0.0.1:8000"

echo [2/2] Launching Astro SSR Frontend (http://localhost:4321)...
start "Robotics Lab Frontend (Astro SSR)" cmd /k "cd /d "%~dp0frontend" && (if not exist node_modules call npm install) && call npm run dev -- --port 4321"

timeout /t 5 /nobreak >nul
start "" "http://localhost:4321"
start "" "http://127.0.0.1:8000/admin/"
