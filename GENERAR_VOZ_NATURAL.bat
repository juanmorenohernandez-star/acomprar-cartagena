@echo off
chcp 65001 >nul
title Voz natural del Altavoz - A Comprar, Cartagena
cd /d "%~dp0"
echo.
echo  === Voz natural del Altavoz (necesita internet) ===
echo.

rem --- buscar un Python de verdad (el atajo de la Tienda no sirve) ---
set "PY="
py -3 --version >nul 2>nul && set "PY=py -3"
if not defined PY (
  python --version >nul 2>nul && set "PY=python"
)
if not defined PY (
  for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*") do if exist "%%D\python.exe" set "PY="%%D\python.exe""
)

if not defined PY (
  echo  No encontre Python instalado.
  echo  Voy a instalarlo con winget ^(el instalador oficial de Windows^).
  echo  Si Windows pregunta si quieres permitir cambios, dale "Si".
  echo.
  pause
  winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
  echo.
  for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*") do if exist "%%D\python.exe" set "PY="%%D\python.exe""
  if not defined PY (
    py -3 --version >nul 2>nul && set "PY=py -3"
  )
)

if not defined PY (
  echo.
  echo  No pude instalar Python automaticamente.
  echo  Instalalo a mano desde https://www.python.org/downloads/
  echo  y marca la casilla "Add python.exe to PATH". Luego vuelve a abrir este archivo.
  echo.
  pause
  exit /b
)

echo  Usando: %PY%
%PY% -m pip install --quiet --upgrade edge-tts imageio-ffmpeg
%PY% generar_voces.py
echo.
pause
