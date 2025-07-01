#!/usr/bin/env python3
"""
Script de verificación del sistema de dotación
Verifica que todas las rutas principales funcionen correctamente
"""

import requests
import sys
from datetime import datetime

# URL base del sistema
BASE_URL = "http://127.0.0.1:5000"

# Rutas a verificar
RUTAS_VERIFICACION = [
    "/",
    "/dashboard_pedidos", 
    "/solicitud_compra",
    "/estadisticas",
    "/nuevo",
    "/carga_masiva",
    "/exportar_reporte_avanzado"
]

def verificar_ruta(ruta):
    """Verificar que una ruta responda correctamente"""
    try:
        url = BASE_URL + ruta
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ {ruta} - OK ({response.status_code})")
            return True
        else:
            print(f"❌ {ruta} - Error {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ {ruta} - Error de conexión: {str(e)}")
        return False

def main():
    """Función principal de verificación"""
    print("🔍 VERIFICACIÓN DEL SISTEMA DE DOTACIÓN")
    print("=" * 50)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"URL Base: {BASE_URL}")
    print("=" * 50)
    
    rutas_ok = 0
    total_rutas = len(RUTAS_VERIFICACION)
    
    for ruta in RUTAS_VERIFICACION:
        if verificar_ruta(ruta):
            rutas_ok += 1
    
    print("=" * 50)
    print(f"RESULTADO: {rutas_ok}/{total_rutas} rutas funcionando correctamente")
    
    if rutas_ok == total_rutas:
        print("🎉 SISTEMA FUNCIONANDO PERFECTAMENTE")
        return 0
    else:
        print("⚠️  SISTEMA CON PROBLEMAS")
        return 1

if __name__ == "__main__":
    sys.exit(main())
