@echo off
chcp 65001 >nul
cd /d "%~dp0"
python 99_Tools\update_all.py %*
pause
