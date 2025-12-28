@echo off
echo Starting NammaGuide - Chennai Local Guide AI
echo.

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Starting Flask backend on port 5000...
start "NammaGuide Backend" python app.py

echo.
echo To start the React frontend:
echo 1. Open a new terminal
echo 2. cd frontend
echo 3. npm install
echo 4. npm run dev
echo.
echo Backend will be running at: http://localhost:5000
echo Frontend will be running at: http://localhost:3000
echo.
pause