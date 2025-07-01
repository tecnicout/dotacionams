@echo off
chcp 65001 >nul
title 🚀 Iniciar Servidor - Sistema de Dotación

echo.
echo ========================================
echo    🚀 INICIANDO SERVIDOR - DOTACION
echo ========================================
echo.

REM Cambiar al directorio del script
cd /d "%~dp0"

REM Verificar si Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Error: Python no está instalado o no está en el PATH
    echo 📦 Instale Python desde https://python.org
    echo.
    echo 💡 Presione cualquier tecla para cerrar...
    pause >nul
    exit /b 1
)

REM Verificar si el archivo de control existe
if not exist "servidor_control.py" (
    echo ❌ Error: No se encontró servidor_control.py
    echo 📁 Verifique que esté en el directorio correcto
    echo.
    echo 💡 Presione cualquier tecla para cerrar...
    pause >nul
    exit /b 1
)

echo 🔄 Verificando estado del servidor...
echo.

REM Iniciar el servidor
python servidor_control.py iniciar

REM Verificar el resultado
if %errorlevel% equ 0 (
    echo.
    echo ✅ ¡Servidor iniciado correctamente!
    echo 🌐 El servidor está ahora accesible desde:
    echo    • Localhost: http://127.0.0.1:5000
    echo    • Red Local: Desde otros dispositivos en la misma WiFi
    echo.
    echo 💡 Para detener el servidor, use: detener_servidor.bat
    echo    O ejecute: python servidor_control.py detener
) else (
    echo.
    echo ❌ Error al iniciar el servidor
    echo 💡 Revise los mensajes anteriores para más detalles
)

echo.
echo 💡 Presione cualquier tecla para cerrar...
pause >nul
