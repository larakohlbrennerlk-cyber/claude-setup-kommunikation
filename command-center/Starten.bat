@echo off
cd /d "%~dp0"
where py >NUL 2>NUL && (set PY=py) || (set PY=python)
%PY% --version >NUL 2>NUL || (echo Python fehlt. Bitte von python.org installieren und "Add python.exe to PATH" ankreuzen. & pause & exit /b)
rem Server in eigenem Fenster starten. Das Fenster bleibt offen, damit Fehlermeldungen sichtbar sind.
start "Command Center Server" cmd /k "%PY% server.py"
timeout /t 3 /nobreak >NUL
set EDGE=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe
if not exist "%EDGE%" set EDGE=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe
set CHROME=%ProgramFiles%\Google\Chrome\Application\chrome.exe
if not exist "%CHROME%" set CHROME=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe
if exist "%EDGE%" ( start "" "%EDGE%" --app=http://127.0.0.1:8765 & exit /b )
if exist "%CHROME%" ( start "" "%CHROME%" --app=http://127.0.0.1:8765 & exit /b )
start "" http://127.0.0.1:8765
