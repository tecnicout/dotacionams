@echo off
chcp 65001 >nul
title 📊 Estado del Servidor - Sistema de Dotación

echo.
echo ========================================
echo    📊 ESTADO DEL SERVIDOR - DOTACION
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

REM Verificar estado del servidor
python servidor_control.py estado

echo.
echo 💡 Opciones rápidas:
echo    • Para iniciar: iniciar_servidor.bat
echo    • Para detener: detener_servidor.bat
echo    • Para reiniciar: reiniciar_servidor.bat

echo.
echo 💡 Presione cualquier tecla para cerrar...
pause >nul
