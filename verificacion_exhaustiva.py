#!/usr/bin/env python3
"""
Script de verificación exhaustiva del sistema de dotación
Verifica rutas, funcionalidades específicas y detecta errores
"""

import requests
import sys
from datetime import datetime

# URL base del sistema
BASE_URL = "http://127.0.0.1:5000"

# Rutas principales a verificar
RUTAS_PRINCIPALES = [
    ("/", "Página principal"),
    ("/dashboard_pedidos", "Dashboard de pedidos"),
    ("/solicitud_compra", "Solicitud de compra"),
    ("/estadisticas", "Estadísticas"),
    ("/nuevo", "Nuevo empleado"),
    ("/carga_masiva", "Carga masiva")
]

# Rutas de descarga a verificar
RUTAS_DESCARGA = [
    ("/descargar_plantilla", "Plantilla Excel"),
    ("/descargar_solicitud_pdf", "Solicitud Excel"),
    ("/exportar_reporte_avanzado", "Reporte avanzado")
]

def verificar_ruta(ruta, descripcion):
    """Verificar que una ruta responda correctamente"""
    try:
        url = BASE_URL + ruta
        response = requests.get(url, timeout=15)
        
        if response.status_code == 200:
            # Verificar que no sea una página de error
            content = response.text.lower()
            if 'error' in content and ('traceback' in content or 'exception' in content):
                print(f"❌ {ruta} - {descripcion}: Página con error detectado")
                print(f"   Contenido: {content[:200]}...")
                return False
            else:
                print(f"✅ {ruta} - {descripcion}: OK ({response.status_code})")
                return True
        else:
            print(f"❌ {ruta} - {descripcion}: Error {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ {ruta} - {descripcion}: Error de conexión: {str(e)}")
        return False

def verificar_descargas(ruta, descripcion):
    """Verificar rutas de descarga"""
    try:
        url = BASE_URL + ruta
        response = requests.get(url, timeout=20)
        
        if response.status_code == 200:
            content_type = response.headers.get('content-type', '')
            if 'excel' in content_type or 'spreadsheet' in content_type or 'octet-stream' in content_type:
                print(f"✅ {ruta} - {descripcion}: Descarga OK ({len(response.content)} bytes)")
                return True
            else:
                print(f"⚠️  {ruta} - {descripcion}: Respuesta OK pero tipo de contenido inesperado: {content_type}")
                return True
        else:
            print(f"❌ {ruta} - {descripcion}: Error {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ {ruta} - {descripcion}: Error: {str(e)}")
        return False

def verificar_navegacion():
    """Verificar navegación específica en páginas"""
    try:
        # Verificar que el dashboard tenga los elementos esperados
        url = BASE_URL + "/dashboard_pedidos"
        response = requests.get(url, timeout=15)
        
        if response.status_code == 200:
            content = response.text
            elementos_esperados = [
                'Dashboard de Pedidos',
                'Ver Solicitud Compra',
                'Descargar Solicitud',
                'Reporte Avanzado'
            ]
            
            elementos_faltantes = []
            for elemento in elementos_esperados:
                if elemento not in content:
                    elementos_faltantes.append(elemento)
            
            if elementos_faltantes:
                print(f"⚠️  Dashboard: Elementos faltantes: {elementos_faltantes}")
                return False
            else:
                print("✅ Dashboard: Todos los elementos principales presentes")
                return True
        else:
            print(f"❌ No se pudo verificar navegación: Error {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error verificando navegación: {str(e)}")
        return False

def main():
    """Función principal de verificación exhaustiva"""
    print("🔍 VERIFICACIÓN EXHAUSTIVA DEL SISTEMA DE DOTACIÓN")
    print("=" * 60)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"URL Base: {BASE_URL}")
    print("=" * 60)
    
    # Contadores
    rutas_ok = 0
    total_rutas = 0
    
    # Verificar rutas principales
    print("\n📄 VERIFICANDO RUTAS PRINCIPALES:")
    print("-" * 40)
    for ruta, descripcion in RUTAS_PRINCIPALES:
        if verificar_ruta(ruta, descripcion):
            rutas_ok += 1
        total_rutas += 1
    
    # Verificar rutas de descarga
    print("\n📥 VERIFICANDO RUTAS DE DESCARGA:")
    print("-" * 40)
    for ruta, descripcion in RUTAS_DESCARGA:
        if verificar_descargas(ruta, descripcion):
            rutas_ok += 1
        total_rutas += 1
    
    # Verificar navegación específica
    print("\n🧭 VERIFICANDO NAVEGACIÓN:")
    print("-" * 40)
    if verificar_navegacion():
        rutas_ok += 1
    total_rutas += 1
    
    # Resultados finales
    print("\n" + "=" * 60)
    print(f"RESULTADO FINAL: {rutas_ok}/{total_rutas} verificaciones exitosas")
    porcentaje = (rutas_ok / total_rutas) * 100
    print(f"Porcentaje de éxito: {porcentaje:.1f}%")
    
    if rutas_ok == total_rutas:
        print("🎉 SISTEMA FUNCIONANDO PERFECTAMENTE")
        return 0
    elif porcentaje >= 80:
        print("⚠️  SISTEMA FUNCIONANDO CON ALGUNOS PROBLEMAS MENORES")
        return 1
    else:
        print("❌ SISTEMA CON PROBLEMAS SIGNIFICATIVOS")
        return 2

if __name__ == "__main__":
    sys.exit(main())
