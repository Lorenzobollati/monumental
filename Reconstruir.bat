@echo off
cd /d "%~dp0"
python scripts/setup.py && python scripts/runner.py build && python audio/score.py
if errorlevel 1 pause
