@echo off
REM Quick test script for Windows
echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Running Python test suite...
python test_omega.py

echo.
echo Press any key to exit...
pause > nul

