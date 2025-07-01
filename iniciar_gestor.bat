@echo off
echo.
echo ========================================
echo    🚀 GESTOR DE SERVIDOR - DOTACION
echo ========================================
echo.

REM Cambiar al directorio del script
cd /d "%~dp0"

REM Verificar si Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Error: Python no está instalado o no está en el PATH
    echo 📦 Instale Python desde https://python.org
    pause
    exit /b 1
)

REM Verificar si el archivo existe
if not exist "gestor_servidor.py" (
    echo ❌ Error: No se encuentra gestor_servidor.py
    echo 📁 Asegúrese de estar en el directorio correcto
    pause
    exit /b 1
)

REM Instalar dependencias si es necesario
echo 📦 Verificando dependencias...
pip install psutil tkinter >nul 2>&1

REM Ejecutar el gestor de servidor
echo 🚀 Iniciando Gestor de Servidor...
echo.
python gestor_servidor.py

REM Si hay error, mostrar mensaje
if %errorlevel% neq 0 (
    echo.
    echo ❌ Error al ejecutar el gestor de servidor
    echo 📝 Revise los logs para más información
    pause
)

echo.
echo 👋 Gestor de Servidor cerrado
pause
