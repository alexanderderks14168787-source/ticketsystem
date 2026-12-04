@echo off
rem Startet das Ticketsystem per Doppelklick (Windows).
chcp 65001 >nul
cd /d "%~dp0"
python src\main.py
pause
