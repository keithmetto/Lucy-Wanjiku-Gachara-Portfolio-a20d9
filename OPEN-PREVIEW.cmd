@echo off
cd /d "%~dp0"
py -3 preview_server.py
if errorlevel 1 python preview_server.py
pause
