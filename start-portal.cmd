@echo off
cd /d "%~dp0"
".venv-step2\Scripts\python.exe" -I -B -X utf8 portal\server.py
pause
