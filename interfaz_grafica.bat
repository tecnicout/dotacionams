@echo off
chcp 65001 >nul
title 🚀 Interfaz Gráfica - Control del Servidor

echo.
echo ============================================
echo    🚀 ABRIENDO INTERFAZ GRÁFICA
echo ============================================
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

REM Iniciar la interfaz gráfica
echo 🖥️  Iniciando interfaz gráfica...
python interfaz_servidor.py

REM Si llega aquí, la interfaz se cerró
echo.
echo 👋 Interfaz cerrada
timeout /t 2 /nobreak >nul
