@echo off
:: ============================================================
::  USAR_EXE.bat — Lanzador para UnirDocx.exe
::  Edita CARPETA y SALIDA y haz doble clic
:: ============================================================

set CARPETA=C:\tmp\word
set SALIDA=C:\tmp\resultado.docx

echo Uniendo documentos...
UnirDocx.exe %CARPETA% -o %SALIDA%

echo.
pause
