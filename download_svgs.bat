@echo off
REM SVG Repo Parser - Windows Batch Script
REM Usage: download_svgs.bat "collection_url" [output_directory] [delay]

echo 🎨 SVG Repo Parser for Windows
echo ================================

if "%1"=="" (
    echo Usage: download_svgs.bat "collection_url" [output_directory] [delay]
    echo.
    echo Examples:
    echo   download_svgs.bat "https://www.svgrepo.com/collection/butterflies-3/"
    echo   download_svgs.bat "https://www.svgrepo.com/collection/butterflies-3/" "my_svgs"
    echo   download_svgs.bat "https://www.svgrepo.com/collection/butterflies-3/" "my_svgs" 2.0
    echo.
    pause
    exit /b 1
)

set COLLECTION_URL=%1
set OUTPUT_DIR=%2
set DELAY=%3

if "%OUTPUT_DIR%"=="" set OUTPUT_DIR=downloaded_svgs
if "%DELAY%"=="" set DELAY=1.0

echo 📁 Collection URL: %COLLECTION_URL%
echo 📂 Output Directory: %OUTPUT_DIR%
echo ⏱️  Delay: %DELAY% seconds
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.11+ and try again
    pause
    exit /b 1
)

REM Check if required files exist
if not exist "main.py" (
    echo ❌ main.py not found in current directory
    echo Please run this script from the project directory
    pause
    exit /b 1
)

if not exist "svg_downloader.py" (
    echo ❌ svg_downloader.py not found in current directory
    echo Please run this script from the project directory
    pause
    exit /b 1
)

echo 🚀 Starting SVG download...
echo.

REM Run the Python script
python main.py "%COLLECTION_URL%" --output "%OUTPUT_DIR%" --delay %DELAY%

if errorlevel 1 (
    echo.
    echo ❌ Download failed with error code %errorlevel%
) else (
    echo.
    echo ✅ Download completed successfully!
)

echo.
echo 📁 Check the "%OUTPUT_DIR%" folder for downloaded SVGs
echo.
pause
