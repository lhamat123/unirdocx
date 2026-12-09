@echo off
:: ============================================================
::  unir_docx.bat — Lanzador para UnirWord
::  Repo: https://github.com/lhamat123/unirword
:: ============================================================
::  INSTRUCCIONES:
::  1. Edita CARPETA con la ruta donde tienes tus .docx
::  2. Edita SALIDA con el nombre del archivo final
::  3. Guarda y haz doble clic
:: ============================================================

set CARPETA=C:\tmp\word
set SALIDA=C:\tmp\resultado.docx

echo Instalando dependencias...
pip install python-docx docxcompose

echo.
echo Uniendo documentos...
cd /d %~dp0
python unir_word.py %CARPETA% -o %SALIDA%

echo.
pause
