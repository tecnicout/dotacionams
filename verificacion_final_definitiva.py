#!/usr/bin/env python3
"""
VERIFICACIÓN FINAL DEFINITIVA DEL SISTEMA
"""

import requests
import time
from datetime import datetime

def main():
    print("🔍 VERIFICACIÓN FINAL DEFINITIVA")
    print("=" * 50)
    print(f"Hora: {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 50)
    
    base_url = "http://127.0.0.1:5000"
    
    # Verificaciones básicas
    tests = [
        ('/', 'Página principal'),
        ('/dashboard_pedidos', 'Dashboard'),
        ('/solicitud_compra', 'Solicitud'),
        ('/estadisticas', 'Estadísticas'),
        ('/nuevo', 'Nuevo empleado'),
        ('/carga_masiva', 'Carga masiva')
    ]
    
    print("📄 PÁGINAS:")
    ok_count = 0
    for url, name in tests:
        try:
            r = requests.get(f"{base_url}{url}", timeout=5)
            status = "✅ OK" if r.status_code == 200 else f"❌ {r.status_code}"
            print(f"  {name}: {status}")
            if r.status_code == 200:
                ok_count += 1
        except Exception as e:
            print(f"  {name}: ❌ Error")
    
    print(f"\n📊 RESULTADO: {ok_count}/{len(tests)} páginas funcionando")
    
    # Descargas
    print("\n📥 DESCARGAS:")
    downloads = [
        ('/descargar_plantilla', 'Plantilla'),
        ('/descargar_solicitud_pdf', 'Solicitud Excel'),
        ('/exportar_reporte_avanzado', 'Reporte')
    ]
    
    dl_ok = 0
    for url, name in downloads:
        try:
            r = requests.get(f"{base_url}{url}", timeout=10)
            if r.status_code == 200 and len(r.content) > 1000:
                print(f"  {name}: ✅ OK ({len(r.content)} bytes)")
                dl_ok += 1
            else:
                print(f"  {name}: ❌ Error")
        except Exception:
            print(f"  {name}: ❌ Error")
    
    print(f"\n📊 RESULTADO: {dl_ok}/{len(downloads)} descargas funcionando")
    
    # Estado final
    total_ok = ok_count + dl_ok
    total_tests = len(tests) + len(downloads)
    percentage = (total_ok / total_tests) * 100
    
    print("\n" + "=" * 50)
    print(f"RESUMEN FINAL: {total_ok}/{total_tests} verificaciones OK")
    print(f"PORCENTAJE: {percentage:.1f}%")
    
    if percentage >= 95:
        print("🎉 SISTEMA COMPLETAMENTE FUNCIONAL")
        result = "EXCELENTE"
    elif percentage >= 80:
        print("⚠️ SISTEMA FUNCIONAL CON ADVERTENCIAS MENORES")
        result = "BUENO"
    else:
        print("❌ SISTEMA CON PROBLEMAS")
        result = "PROBLEMÁTICO"
    
    print(f"ESTADO: {result}")
    print("=" * 50)
    
    return percentage >= 80

if __name__ == "__main__":
    main()
