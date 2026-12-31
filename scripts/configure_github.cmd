@echo off
setlocal
cd /d "%~dp0.."
py -3 scripts\configure_github.py %*
if errorlevel 1 exit /b 1
