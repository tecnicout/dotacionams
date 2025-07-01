@echo off
chcp 65001 >nul
title 🚀 Control del Servidor - Sistema de Dotación

echo.
echo ==========================================
echo    🚀 CONTROL DEL SERVIDOR - DOTACION
echo ==========================================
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

REM Verificar si el archivo de control existe
if not exist "servidor_control.py" (
    echo ❌ Error: No se encontró servidor_control.py
    echo 📁 Verifique que esté en el directorio correcto
    pause
    exit /b 1
)

REM Mostrar menú de opciones
:menu
echo.
echo ¿Qué desea hacer?
echo.
echo 1. 🚀 Iniciar servidor
echo 2. 🛑 Detener servidor
echo 3. 🔄 Reiniciar servidor
echo 4. 📊 Ver estado del servidor
echo 5. 🌐 Abrir en navegador
echo 6. ❌ Salir
echo.
set /p opcion="Seleccione una opción (1-6): "

if "%opcion%"=="1" goto iniciar
if "%opcion%"=="2" goto detener
if "%opcion%"=="3" goto reiniciar
if "%opcion%"=="4" goto estado
if "%opcion%"=="5" goto navegador
if "%opcion%"=="6" goto salir

echo ❌ Opción inválida
goto menu

:iniciar
echo.
echo 🚀 Iniciando servidor...
python servidor_control.py iniciar
if %errorlevel% equ 0 (
    echo.
    echo ✅ Servidor iniciado correctamente
) else (
    echo.
    echo ❌ Error al iniciar el servidor
)
echo.
echo Presione cualquier tecla para volver al menú...
pause >nul
goto menu

:detener
echo.
echo 🛑 Deteniendo servidor...
python servidor_control.py detener
if %errorlevel% equ 0 (
    echo.
    echo ✅ Servidor detenido correctamente
) else (
    echo.
    echo ❌ Error al detener el servidor
)
echo.
echo Presione cualquier tecla para volver al menú...
pause >nul
goto menu

:reiniciar
echo.
echo 🔄 Reiniciando servidor...
python servidor_control.py reiniciar
if %errorlevel% equ 0 (
    echo.
    echo ✅ Servidor reiniciado correctamente
) else (
    echo.
    echo ❌ Error al reiniciar el servidor
)
echo.
echo Presione cualquier tecla para volver al menú...
pause >nul
goto menu

:estado
echo.
echo 📊 Verificando estado del servidor...
python servidor_control.py estado
echo.
echo Presione cualquier tecla para volver al menú...
pause >nul
goto menu

:navegador
echo.
echo 🌐 Abriendo navegador...
python servidor_control.py web
echo.
echo Presione cualquier tecla para volver al menú...
pause >nul
goto menu

:salir
echo.
echo 👋 ¡Hasta luego!
timeout /t 2 /nobreak >nul
exit /b 0
