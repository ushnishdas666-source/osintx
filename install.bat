@echo off
title osintx Installer
echo =====================================
echo        osintx Windows Installer
echo =====================================
echo.

:: Installation directory
set INSTALL_DIR=%USERPROFILE%\osintx

:: Check if exe exists
if not exist "osintx.exe" (
    echo ERROR: osintx.exe not found in this folder.
    echo Please keep install.bat and osintx.exe in the SAME folder.
    echo.
    pause
    exit /b
)

echo Creating installation directory...
if not exist "%INSTALL_DIR%" (
    mkdir "%INSTALL_DIR%"
)

echo Copying osintx.exe...
copy /Y osintx.exe "%INSTALL_DIR%\osintx.exe" >nul

echo Adding osintx to PATH (user-level)...
setx PATH "%PATH%;%INSTALL_DIR%" >nul

echo.
echo =====================================
echo osintx installed successfully!
echo =====================================
echo.
echo IMPORTANT:
echo 1. CLOSE this window
echo 2. CLOSE all terminals
echo 3. Open a NEW terminal
echo.
echo Then run:
echo   osintx -u username --all
echo.
pause
