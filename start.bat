@echo off
title MGH AI Production Builder

echo =====================================
echo   MGH AI Production Studio Builder
echo =====================================

echo Installing Python packages...
pip install PyQt5 pillow google-generativeai pyinstaller

echo Building EXE...
pyinstaller --onefile --noconsole --add-data "presets.json;." main.py

echo.
echo =====================================
echo DONE!
echo Your EXE is here:
echo dist\main.exe
echo =====================================
pause