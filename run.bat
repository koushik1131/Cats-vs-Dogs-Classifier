@echo off
REM Cats vs Dogs CNN Classifier - Quick Start Menu
setlocal enabledelayedexpansion

:menu
cls
echo.
echo ============================================================
echo  CNN IMAGE CLASSIFIER - CATS vs DOGS
echo ============================================================
echo.
echo  1. Train the Model (download dataset and train CNN)
echo  2. Open Streamlit Web App (interactive predictions)
echo  3. Start Flask REST API (http://localhost:5000)
echo  4. Predict Single Image (command line)
echo  5. Batch Predict (folder of images)
echo  6. View README Documentation
echo  7. Open Project Folder
echo  0. Exit
echo.
echo ============================================================
set /p choice="Select an option (0-7): "

if "%choice%"=="1" goto train
if "%choice%"=="2" goto streamlit
if "%choice%"=="3" goto flask
if "%choice%"=="4" goto single_predict
if "%choice%"=="5" goto batch_predict
if "%choice%"=="6" goto readme
if "%choice%"=="7" goto folder
if "%choice%"=="0" goto end
goto menu

:train
cls
echo.
echo Starting Model Training...
echo This will download the dataset and train the CNN model.
echo.
python train_model.py
pause
goto menu

:streamlit
cls
echo.
echo Starting Streamlit Web App...
echo.
echo The app will open at: http://localhost:8501
echo Press Ctrl+C to stop the server
echo.
streamlit run app\streamlit_app.py
goto menu

:flask
cls
echo.
echo Starting Flask REST API...
echo.
echo The API will be available at: http://localhost:5000
echo API Docs: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app\flask_app.py
goto menu

:single_predict
cls
echo.
echo Predict Single Image
echo.
set /p image_path="Enter image path: "
python predict.py --image "%image_path%"
pause
goto menu

:batch_predict
cls
echo.
echo Batch Predict Images
echo.
set /p folder_path="Enter folder path: "
python predict.py --batch "%folder_path%"
pause
goto menu

:readme
cls
more README.md
goto menu

:folder
explorer "%cd%"
goto menu

:end
echo.
echo Goodbye!
echo.
exit /b 0
