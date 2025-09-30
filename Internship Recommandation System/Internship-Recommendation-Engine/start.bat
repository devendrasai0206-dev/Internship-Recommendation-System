@echo off
echo Starting Internship Recommendation Engine...
echo.

REM Check if virtual environment is activated
if "%VIRTUAL_ENV%"=="" (
    echo Warning: Virtual environment not detected.
    echo Please activate your virtual environment first:
    echo   venv\Scripts\activate
    echo.
)

REM Install/update dependencies
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting application...
echo Application will be available at: http://127.0.0.1:5000
echo Press Ctrl+C to stop the application
echo.

python run.py
