@echo off
setlocal
if not exist .venv\Scripts\python.exe (
    echo Creating virtual environment...
    python -m venv .venv
)
echo Installing requirements...
.venv\Scripts\python.exe -m pip install -r requirements.txt
echo Building all CV versions...
.venv\Scripts\python.exe build.py --lang all --theme all
echo.
echo Done. Check the output folder.
pause
