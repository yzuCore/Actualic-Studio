@echo off
setlocal
title Actualic Studio
cd /d "%~dp0"
py -3.14 -B "%~dp0actualic_studio.py" %*
if errorlevel 1 pause
