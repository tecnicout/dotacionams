#!/usr/bin/env python3
"""
Prueba Final Completa del Sistema de Dotación
Verifica todas las funcionalidades críticas end-to-end
"""

import requests
import time
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

def test_complete_functionality():
    """Prueba completa de todas las funcionalidades del sistema"""
    
    print("🔍 PRUEBA FINAL COMPLETA DEL SISTEMA")
    print("=" * 60)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"URL Base: {BASE_URL}")
    print("=" * 60)
    
    tests_passed = 0
    total_tests = 0
    
    # 1. Páginas principales
    print("\n📄 VERIFICACIÓN DE PÁGINAS PRINCIPALES:")
    print("-" * 40)
    
    pages = [
        ('/', 'Página principal'),
        ('/dashboard_pedidos', 'Dashboard de pedidos'),
        ('/solicitud_compra', 'Solicitud de compra'),
        ('/estadisticas', 'Estadísticas'),
        ('/nuevo', 'Nuevo empleado'),
        ('/carga_masiva', 'Carga masiva')
    ]
    
    for url, name in pages:
        try:
            response = requests.get(f"{BASE_URL}{url}", timeout=10)
            total_tests += 1
            if response.status_code == 200:
                print(f"✅ {name}: OK ({response.status_code})")
                tests_passed += 1
            else:
                print(f"❌ {name}: Error {response.status_code}")
        except Exception as e:
            print(f"❌ {name}: Error de conexión - {str(e)}")
            total_tests += 1
    
    # 2. Descargas
    print("\n📥 VERIFICACIÓN DE DESCARGAS:")
    print("-" * 40)
    
    downloads = [
        ('/descargar_plantilla', 'Plantilla Excel'),
        ('/descargar_solicitud_pdf', 'Solicitud de compra Excel'),
        ('/exportar_reporte_avanzado', 'Reporte avanzado Excel')
    ]
    
    for url, name in downloads:
        try:
            response = requests.get(f"{BASE_URL}{url}", timeout=15)
            total_tests += 1
            if response.status_code == 200 and len(response.content) > 1000:
                print(f"✅ {name}: OK ({len(response.content)} bytes)")
                tests_passed += 1
            else:
                print(f"❌ {name}: Error - {response.status_code} ({len(response.content)} bytes)")
        except Exception as e:
            print(f"❌ {name}: Error de descarga - {str(e)}")
            total_tests += 1
    
    # 3. Navegación y elementos clave
    print("\n🧭 VERIFICACIÓN DE NAVEGACIÓN:")
    print("-" * 40)
    
    try:
        # Dashboard
        response = requests.get(f"{BASE_URL}/dashboard_pedidos", timeout=10)
        total_tests += 1
        if response.status_code == 200:
            content = response.text
            key_elements = [
                'Dashboard de Pedidos',
                'Total de Empleados',
                'Centro de Costo',
                'Talla'
            ]
            elements_found = sum(1 for element in key_elements if element in content)
            if elements_found >= 3:
                print(f"✅ Dashboard: Elementos clave presentes ({elements_found}/4)")
                tests_passed += 1
            else:
                print(f"❌ Dashboard: Elementos faltantes ({elements_found}/4)")
        else:
            print(f"❌ Dashboard: Error {response.status_code}")
    except Exception as e:
        print(f"❌ Dashboard: Error - {str(e)}")
        total_tests += 1
    
    # 4. Formularios (sin envío)
    print("\n📝 VERIFICACIÓN DE FORMULARIOS:")
    print("-" * 40)
    
    try:
        response = requests.get(f"{BASE_URL}/nuevo", timeout=10)
        total_tests += 1
        if response.status_code == 200:
            content = response.text
            form_elements = ['nombre', 'identificacion', 'cargo', 'centro_costo']
            elements_found = sum(1 for element in form_elements if element in content)
            if elements_found >= 3:
                print(f"✅ Formulario nuevo empleado: OK ({elements_found}/4 campos)")
                tests_passed += 1
            else:
                print(f"❌ Formulario nuevo empleado: Campos faltantes ({elements_found}/4)")
        else:
            print(f"❌ Formulario nuevo empleado: Error {response.status_code}")
    except Exception as e:
        print(f"❌ Formulario nuevo empleado: Error - {str(e)}")
        total_tests += 1
    
    # Resultado final
    print("\n" + "=" * 60)
    success_rate = (tests_passed / total_tests) * 100 if total_tests > 0 else 0
    print(f"RESULTADO FINAL: {tests_passed}/{total_tests} pruebas exitosas")
    print(f"Porcentaje de éxito: {success_rate:.1f}%")
    
    if success_rate >= 95:
        print("🎉 SISTEMA FUNCIONANDO PERFECTAMENTE")
        return True
    elif success_rate >= 80:
        print("⚠️ SISTEMA FUNCIONANDO CON ADVERTENCIAS")
        return False
    else:
        print("❌ SISTEMA CON PROBLEMAS CRÍTICOS")
        return False

if __name__ == "__main__":
    success = test_complete_functionality()
    exit(0 if success else 1)
