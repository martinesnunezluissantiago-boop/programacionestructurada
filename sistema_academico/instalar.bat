@echo off
REM Script de instalación de dependencias para Sistema Académico

echo.
echo ===============================================
echo  Sistema Académico - Instalación de Dependencias
echo ===============================================
echo.

echo Verificando Python...
python --version
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    pause
    exit /b 1
)

echo.
echo Instalando dependencias necesarias...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Hubo un problema al instalar las dependencias
    pause
    exit /b 1
)

echo.
echo ===============================================
echo Instalación completada exitosamente!
echo Ejecuta: python main.py
echo ===============================================
echo.
pause
