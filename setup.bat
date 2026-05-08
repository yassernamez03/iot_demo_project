@echo off
echo === Smart Health IoT - Automated Setup ===

echo [1/4] Installing Python dependencies...
pip install -r requirements.txt

echo [2/4] Installing Node-RED...
call npm install -g --unsafe-perm node-red

echo [3/4] Installing Node-RED dashboard plugin...
if not exist "%USERPROFILE%\.node-red" mkdir "%USERPROFILE%\.node-red"
cd /d "%USERPROFILE%\.node-red"
call npm install node-red-dashboard
cd /d %~dp0

echo [4/4] Copying flows.json...
copy /Y flows.json "%USERPROFILE%\.node-red\flows.json"

echo.
echo Setup complete.
echo.
echo TO RUN:
echo   Terminal 1: node-red
echo   Terminal 2: python simulator.py
echo   Browser:    http://127.0.0.1:1880/ui
pause
