@echo off
setlocal
call "%~dp0\.venv\Scripts\activate.bat"
cd /d "%~dp0Automatic-Number-plate-detection-for-Indian-vehicles"
python Program.py
