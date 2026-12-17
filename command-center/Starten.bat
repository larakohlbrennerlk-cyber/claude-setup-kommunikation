@echo off
cd /d "%~dp0"
where py >NUL 2>NUL && (set PY=py) || (set PY=python)
%PY% --version >NUL 2>NUL || (echo Python fehlt. Bitte von python.org installieren und "Add python.exe to PATH" ankreuzen. & pause & exit /b)
rem Server im Hintergrund starten, danach als eigenes App-Fenster oeffnen (Edge ist auf Windows immer da, sonst Chrome, sonst normaler Browser)
start "Command Center Server" /min %PY% server.py
timeout /t 2 /nobreak >NUL
where msedge >NUL 2>NUL && (start "" msedge --app=http://127.0.0.1:8765 & exit /b)
where chrome >NUL 2>NUL && (start "" chrome --app=http://127.0.0.1:8765 & exit /b)
start "" http://127.0.0.1:8765
