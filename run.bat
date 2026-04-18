@echo off
REM RAG Agent Assistant Launcher for Windows

echo.
echo ========================================
echo   RAG Agent Assistant Launcher
echo ========================================
echo.
echo Choose an option:
echo 1. Run Streamlit Web Interface (Recommended)
echo 2. Run CLI Interface
echo 3. Install/Update Dependencies
echo 4. Exit
echo.

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    echo.
    echo Starting Streamlit app at http://localhost:8501
    echo Press Ctrl+C to stop.
    echo.
    streamlit run streamlit_app.py
) else if "%choice%"=="2" (
    echo.
    echo Starting CLI interface...
    echo.
    python app.py
) else if "%choice%"=="3" (
    echo.
    echo Installing dependencies...
    pip install -r requirements.txt
    echo Done!
    pause
) else if "%choice%"=="4" (
    exit /b 0
) else (
    echo Invalid choice. Please run the script again.
    pause
)
