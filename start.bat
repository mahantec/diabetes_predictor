@echo off
setlocal
cd /d "%~dp0"
if not exist "diabetes_predictor.py" (
    echo diabetes_predictor.py was not found in this folder.
    pause
    exit /b 1
)
if not exist "diabetes_model.joblib" (
    echo diabetes_model.joblib was not found in this folder.
    pause
    exit /b 1
)
if not exist "requirements.txt" (
    echo requirements.txt was not found in this folder.
    pause
    exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
    where py >nul 2>nul
    if not errorlevel 1 (
        py -3 -m venv .venv
    ) else (
        where python >nul 2>nul
        if errorlevel 1 (
            echo Python 3 was not found. Install Python 3.10 or newer and try again.
            pause
            exit /b 1
        )
        python -m venv .venv
    )
    if errorlevel 1 (
        echo Could not create the Python environment.
        pause
        exit /b 1
    )
)
".venv\Scripts\python.exe" -c "import numpy, pandas, sklearn, joblib; assert sklearn.__version__ == '1.9.1'" >nul 2>nul
if errorlevel 1 (
    echo Installing required libraries. This may take a few minutes the first time.
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 (
        echo Library installation failed. Check your internet connection and try again.
        pause
        exit /b 1
    )
)
if exist ".venv\Scripts\pythonw.exe" (
    start "" ".venv\Scripts\pythonw.exe" "diabetes_predictor.py"
) else (
    ".venv\Scripts\python.exe" "diabetes_predictor.py"
)
endlocal
