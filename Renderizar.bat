@echo off
cd /d "%~dp0"
python scripts/setup.py || exit /b 1
if not exist blender\Monumental.blend python scripts/runner.py build || exit /b 1
if not exist audio\Ventana.wav python audio/score.py || exit /b 1
python scripts/render.py master
if errorlevel 1 pause
