@echo off
setlocal
adb devices
if errorlevel 1 exit /b 1
adb reverse tcp:5000 tcp:5000
if errorlevel 1 exit /b 1
echo USB reverse connection is ready on port 5000.
