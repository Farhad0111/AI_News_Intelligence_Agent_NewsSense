@echo off
echo 🧠 NewsSense - AI News Intelligence Agent
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Check if we're in the right directory
if not exist "app.py" (
    echo ❌ app.py not found
    echo Please run this script from the NewsSense project directory
    pause
    exit /b 1
)

REM Install requirements if needed
echo 📦 Checking dependencies...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing requirements...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install requirements
        pause
        exit /b 1
    )
)

REM Create data directory
if not exist "data\vector_db" mkdir "data\vector_db"

echo.
echo 🚀 Starting NewsSense...
echo 📱 The app will open in your default browser
echo 🌐 URL: http://localhost:8501
echo ⏹️  Press Ctrl+C to stop the application
echo ===============================================
echo.

REM Start the application
python -m streamlit run app.py

echo.
echo 👋 NewsSense stopped. Goodbye!
pause
