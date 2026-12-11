@echo off
cd /d "%~dp0"
where py >NUL 2>NUL && (set PY=py) || (set PY=python)
%PY% --version >NUL 2>NUL || (echo Python fehlt. Bitte von python.org installieren und "Add python.exe to PATH" ankreuzen. & pause & exit /b)
start "" http://127.0.0.1:8765
%PY% server.py
pause
