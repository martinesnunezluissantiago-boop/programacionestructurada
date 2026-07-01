@echo off
REM Script de verificación del Sistema Académico

echo.
echo ===============================================
echo  Sistema Académico - Verificación de Instalación
echo ===============================================
echo.

echo Verificando estructura del proyecto...
echo.

REM Verificar carpetas
if exist modules (
    echo [OK] Carpeta 'modules' encontrada
) else (
    echo [ERROR] Carpeta 'modules' NO encontrada
)

if exist assets (
    echo [OK] Carpeta 'assets' encontrada
) else (
    echo [AVISO] Carpeta 'assets' no encontrada (opcional)
)

echo.
echo Verificando archivos principales...
echo.

REM Verificar archivos Python
if exist main.py (
    echo [OK] main.py
) else (
    echo [ERROR] main.py NO encontrado
)

if exist modules\database.py (
    echo [OK] modules\database.py
) else (
    echo [ERROR] modules\database.py NO encontrado
)

if exist modules\styles.py (
    echo [OK] modules\styles.py
) else (
    echo [ERROR] modules\styles.py NO encontrado
)

if exist modules\utils.py (
    echo [OK] modules\utils.py
) else (
    echo [ERROR] modules\utils.py NO encontrado
)

if exist modules\login.py (
    echo [OK] modules\login.py
) else (
    echo [ERROR] modules\login.py NO encontrado
)

if exist modules\dashboard.py (
    echo [OK] modules\dashboard.py
) else (
    echo [ERROR] modules\dashboard.py NO encontrado
)

if exist modules\estudiantes.py (
    echo [OK] modules\estudiantes.py
) else (
    echo [ERROR] modules\estudiantes.py NO encontrado
)

if exist modules\docentes.py (
    echo [OK] modules\docentes.py
) else (
    echo [ERROR] modules\docentes.py NO encontrado
)

if exist modules\cursos.py (
    echo [OK] modules\cursos.py
) else (
    echo [ERROR] modules\cursos.py NO encontrado
)

if exist modules\matriculas.py (
    echo [OK] modules\matriculas.py
) else (
    echo [ERROR] modules\matriculas.py NO encontrado
)

if exist modules\notas.py (
    echo [OK] modules\notas.py
) else (
    echo [ERROR] modules\notas.py NO encontrado
)

if exist modules\reportes.py (
    echo [OK] modules\reportes.py
) else (
    echo [ERROR] modules\reportes.py NO encontrado
)

if exist modules\documentos.py (
    echo [OK] modules\documentos.py
) else (
    echo [ERROR] modules\documentos.py NO encontrado
)

if exist modules\configuracion.py (
    echo [OK] modules\configuracion.py
) else (
    echo [ERROR] modules\configuracion.py NO encontrado
)

echo.
echo Verificando archivos de configuración...
echo.

if exist requirements.txt (
    echo [OK] requirements.txt
) else (
    echo [ERROR] requirements.txt NO encontrado
)

if exist config.json (
    echo [OK] config.json
) else (
    echo [ERROR] config.json NO encontrado
)

echo.
echo Verificando documentación...
echo.

if exist README.md (
    echo [OK] README.md
) else (
    echo [ERROR] README.md NO encontrado
)

if exist GUIA_RAPIDA.md (
    echo [OK] GUIA_RAPIDA.md
) else (
    echo [ERROR] GUIA_RAPIDA.md NO encontrado
)

if exist ESTRUCTURA.md (
    echo [OK] ESTRUCTURA.md
) else (
    echo [ERROR] ESTRUCTURA.md NO encontrado
)

echo.
echo Verificando scripts de ejecución...
echo.

if exist instalar.bat (
    echo [OK] instalar.bat
) else (
    echo [ERROR] instalar.bat NO encontrado
)

if exist ejecutar.bat (
    echo [OK] ejecutar.bat
) else (
    echo [ERROR] ejecutar.bat NO encontrado
)

echo.
echo ===============================================
echo Verificación completada!
echo.
echo Para ejecutar la aplicación:
echo   1. Primer tiempo: ejecuta instalar.bat
echo   2. Luego: ejecuta ejecutar.bat
echo   3. O simplemente: python main.py
echo.
echo Credenciales:
echo   Usuario: admin
echo   Contraseña: 1234
echo ===============================================
echo.
pause
