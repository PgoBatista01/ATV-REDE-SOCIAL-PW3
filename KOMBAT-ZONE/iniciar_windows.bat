@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python nao encontrado. Instale Python 3.11 ou superior em https://www.python.org/downloads/
  pause
  exit /b 1
)
if not exist .venv (
  py -m venv .venv
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist .env if exist .env.example copy .env.example .env >nul
echo.
echo Kombat Zone sera iniciado em http://127.0.0.1:3000
start "Kombat Zone" http://127.0.0.1:3000
python app.py
pause
