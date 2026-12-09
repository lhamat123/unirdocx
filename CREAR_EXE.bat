@echo off
:: ============================================================
::  CREAR_EXE.bat — Genera UnirDocx.exe portable
:: ============================================================

echo.
echo  =========================================
echo   UnirDocx - Generador de .exe portable
echo  =========================================
echo.

:: Instalar dependencias
echo [1/3] Instalando dependencias...
python -m pip install python-docx docxcompose pyinstaller
if errorlevel 1 (
    echo.
    echo  ERROR: Python no encontrado.
    echo  Instala Python desde https://python.org
    pause
    exit /b 1
)

echo.
echo [2/3] Compilando UnirDocx.exe...
python -m PyInstaller --onefile ^
                      --name UnirDocx ^
                      --console ^
                      unir_word.py

if errorlevel 1 (
    echo.
    echo  ERROR al compilar. Revisa los mensajes de arriba.
    pause
    exit /b 1
)

echo.
echo [3/3] Limpiando archivos temporales...
if exist build        rmdir /s /q build
if exist UnirDocx.spec del /q UnirDocx.spec

echo.
echo  =========================================
echo   LISTO: dist\UnirDocx.exe
echo  =========================================
echo.
echo  Ese .exe es completamente portable.
echo  Copialo a cualquier PC sin instalar nada.
echo.
echo  USO:
echo    UnirDocx.exe C:\ruta\carpeta
echo    UnirDocx.exe C:\ruta\carpeta -o resultado.docx
echo    UnirDocx.exe C:\ruta\carpeta -r
echo.
pause
