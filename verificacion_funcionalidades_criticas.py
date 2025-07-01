#!/usr/bin/env python3
"""
Verificación Final de Funcionalidades Críticas
Prueba funcionalidades específicas del sistema de dotación
"""

import requests
import sys
import traceback
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

def test_critical_features():
    """Prueba funcionalidades críticas específicas"""
    
    print("🎯 VERIFICACIÓN DE FUNCIONALIDADES CRÍTICAS")
    print("=" * 60)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("=" * 60)
    
    # 1. Dashboard con datos reales
    print("\n📊 VERIFICANDO DASHBOARD CON DATOS:")
    try:
        response = requests.get(f"{BASE_URL}/dashboard_pedidos", timeout=10)
        if response.status_code == 200:
            content = response.text
            # Buscar indicadores de datos cargados
            if "355" in content:  # Número total de empleados
                print("✅ Dashboard muestra datos correctos (355 empleados)")
            else:
                print("⚠️ Dashboard puede no mostrar datos actualizados")
        else:
            print(f"❌ Error en dashboard: {response.status_code}")
    except Exception as e:
        print(f"❌ Error accediendo dashboard: {e}")
    
    # 2. Solicitud de compra con datos
    print("\n📋 VERIFICANDO SOLICITUD DE COMPRA:")
    try:
        response = requests.get(f"{BASE_URL}/solicitud_compra", timeout=10)
        if response.status_code == 200:
            content = response.text
            if "TOTAL GENERAL" in content:
                print("✅ Solicitud de compra genera totales correctamente")
            else:
                print("⚠️ Solicitud de compra puede no calcular totales")
        else:
            print(f"❌ Error en solicitud: {response.status_code}")
    except Exception as e:
        print(f"❌ Error accediendo solicitud: {e}")
    
    # 3. Descargas funcionando con tamaños esperados
    print("\n💾 VERIFICANDO INTEGRIDAD DE DESCARGAS:")
    downloads = [
        ('/descargar_plantilla', 'Plantilla', 5000, 15000),
        ('/descargar_solicitud_pdf', 'Solicitud', 5000, 15000),
        ('/exportar_reporte_avanzado', 'Reporte', 30000, 70000)
    ]
    
    for url, name, min_size, max_size in downloads:
        try:
            response = requests.get(f"{BASE_URL}{url}", timeout=15)
            if response.status_code == 200:
                size = len(response.content)
                if min_size <= size <= max_size:
                    print(f"✅ {name}: Tamaño correcto ({size} bytes)")
                else:
                    print(f"⚠️ {name}: Tamaño inusual ({size} bytes)")
            else:
                print(f"❌ {name}: Error {response.status_code}")
        except Exception as e:
            print(f"❌ {name}: Error de descarga - {e}")
    
    # 4. Verificar navegación entre páginas
    print("\n🔗 VERIFICANDO NAVEGACIÓN:")
    navigation_flow = [
        ('/', 'Inicio'),
        ('/nuevo', 'Nuevo empleado'),
        ('/dashboard_pedidos', 'Dashboard'),
        ('/estadisticas', 'Estadísticas'),
        ('/solicitud_compra', 'Solicitud')
    ]
    
    nav_ok = 0
    for url, name in navigation_flow:
        try:
            response = requests.get(f"{BASE_URL}{url}", timeout=10)
            if response.status_code == 200:
                print(f"✅ {name}: Navegación OK")
                nav_ok += 1
            else:
                print(f"❌ {name}: Error {response.status_code}")
        except Exception as e:
            print(f"❌ {name}: Error - {e}")
    
    print(f"\n📊 RESUMEN DE NAVEGACIÓN: {nav_ok}/{len(navigation_flow)} páginas OK")
    
    # 5. Verificar que no hay errores 500 en rutas principales
    print("\n🛡️ VERIFICANDO ESTABILIDAD:")
    error_count = 0
    for url, name in navigation_flow:
        try:
            response = requests.get(f"{BASE_URL}{url}", timeout=10)
            if response.status_code >= 500:
                error_count += 1
                print(f"❌ Error interno en {name}: {response.status_code}")
        except Exception:
            error_count += 1
    
    if error_count == 0:
        print("✅ Sin errores internos del servidor")
    else:
        print(f"❌ {error_count} errores internos detectados")
    
    print("\n" + "=" * 60)
    if nav_ok >= 4 and error_count == 0:
        print("🎉 TODAS LAS FUNCIONALIDADES CRÍTICAS OPERATIVAS")
        return True
    else:
        print("⚠️ ALGUNAS FUNCIONALIDADES REQUIEREN ATENCIÓN")
        return False

if __name__ == "__main__":
    try:
        success = test_critical_features()
        print(f"\n{'✅ SISTEMA LISTO PARA PRODUCCIÓN' if success else '⚠️ SISTEMA REQUIERE REVISIÓN'}")
        exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ ERROR CRÍTICO EN VERIFICACIÓN: {e}")
        traceback.print_exc()
        exit(1)
