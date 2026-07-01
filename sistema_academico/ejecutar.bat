@echo off
REM Script para ejecutar el Sistema Académico

echo.
echo ===============================================
echo  Sistema Académico - Iniciando aplicación
echo ===============================================
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ERROR: Hubo un problema al ejecutar la aplicación
    echo Verifica que todas las dependencias estén instaladas
    echo Ejecuta: instalar.bat
    echo.
    pause
)
