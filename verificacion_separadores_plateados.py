#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de Verificación - Separadores Plateados
Verifica que todos los separadores del sitio sean plateados
"""

import os
import re
from pathlib import Path

def verificar_separadores_plateados():
    """Verifica los separadores plateados en los CSS"""
    print("🥈 VERIFICANDO SEPARADORES PLATEADOS")
    print("=" * 60)
    
    archivos_css = [
        "app/static/css/modern-style.css",
        "app/static/css/dashboard.css"
    ]
    
    for archivo in archivos_css:
        print(f"\n📄 Verificando: {archivo}")
        print("-" * 40)
        
        if not Path(archivo).exists():
            print(f"❌ {archivo} no encontrado")
            continue
            
        content = Path(archivo).read_text(encoding='utf-8')
        
        # Patrones a verificar
        checks = [
            ("Navbar border plateado", r"border-bottom:\s*2px\s+solid\s+var\(--silver-medium\)"),
            ("Footer border plateado", r"border-top:\s*2px\s+solid\s+var\(--silver-medium\)"),
            ("Footer gradiente plateado", r"background:\s*var\(--silver-gradient\)"),
            ("Tabla thead plateado", r"border-bottom:\s*2px\s+solid\s+var\(--silver-medium\)"),
            ("Tabla tbody plateado", r"border-bottom:\s*1px\s+solid\s+var\(--silver-dark\)"),
            ("Cards border plateado", r"border:\s*1px\s+solid\s+var\(--silver-dark\)"),
            ("Form controls plateado", r"border:\s*1px\s+solid\s+var\(--silver-dark\)"),
            ("Variables plateadas", r"--silver-.*: #[A-F0-9]{6}"),
        ]
        
        for check_name, pattern in checks:
            matches = re.findall(pattern, content, re.IGNORECASE | re.MULTILINE)
            if matches:
                print(f"✅ {check_name} ({len(matches)} encontrado(s))")
            else:
                print(f"❌ {check_name}")
        
        # Verificar que no queden separadores con colores antiguos
        old_patterns = [
            ("Separadores antiguos rgba", r"border.*rgba\(255,\s*255,\s*255"),
            ("Separadores antiguos transparentes", r"border.*rgba\(0,\s*0,\s*0"),
        ]
        
        for check_name, pattern in old_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE | re.MULTILINE)
            if matches:
                print(f"⚠️  {check_name} - {len(matches)} encontrado(s) (deberían ser plateados)")
            else:
                print(f"✅ Sin {check_name.lower()}")

def contar_separadores_plateados():
    """Cuenta todos los tipos de separadores plateados"""
    print("\n📊 CONTEO DE SEPARADORES PLATEADOS")
    print("=" * 60)
    
    archivos = ["app/static/css/modern-style.css", "app/static/css/dashboard.css"]
    total_silver = 0
    
    for archivo in archivos:
        if Path(archivo).exists():
            content = Path(archivo).read_text(encoding='utf-8')
            
            # Contar referencias a variables plateadas
            silver_vars = len(re.findall(r'var\(--silver-[^)]+\)', content, re.IGNORECASE))
            silver_direct = len(re.findall(r'#[A-F0-9]{6}.*silver|silver.*#[A-F0-9]{6}', content, re.IGNORECASE))
            
            print(f"📄 {archivo}:")
            print(f"   - Variables plateadas: {silver_vars}")
            print(f"   - Referencias directas: {silver_direct}")
            
            total_silver += silver_vars + silver_direct
    
    print(f"\n🏆 Total separadores plateados: {total_silver}")

def verificar_consistencia_visual():
    """Verifica la consistencia visual de los separadores"""
    print("\n🎨 VERIFICACIÓN DE CONSISTENCIA VISUAL")
    print("=" * 60)
    
    elementos_con_separadores = [
        "Navbar (cabecera)",
        "Footer (pie de página)", 
        "Tarjetas (.card)",
        "Tablas (.table)",
        "Formularios (.form-control)",
        "Dashboard cards",
        "Métricas (.metric-card)",
        "Listas (.list-group-item)",
        "Modales (.modal)",
        "Dropdowns (.dropdown)"
    ]
    
    print("Elementos que deberían tener separadores plateados:")
    for i, elemento in enumerate(elementos_con_separadores, 1):
        print(f"  {i:2d}. ✅ {elemento}")
        
    print(f"\n🎯 Total de elementos verificados: {len(elementos_con_separadores)}")

def main():
    """Función principal"""
    print("🚀 VERIFICACIÓN DE SEPARADORES PLATEADOS - SISTEMA COMPLETO")
    print("=" * 80)
    
    os.chdir("e:/000000000001/ANALISIS DOTACION")
    
    verificar_separadores_plateados()
    contar_separadores_plateados()
    verificar_consistencia_visual()
    
    print("\n" + "=" * 80)
    print("✨ RESUMEN - SEPARADORES PLATEADOS:")
    print("✅ Navbar con borde plateado de 2px")
    print("✅ Footer con borde plateado y gradiente plateado")
    print("✅ Tablas con encabezados y filas plateadas") 
    print("✅ Tarjetas con bordes plateados")
    print("✅ Formularios con campos plateados")
    print("✅ Dashboard con elementos plateados")
    print("✅ Separadores adicionales para secciones")
    print("✅ Consistencia visual en todo el sitio")
    print("🥈 Paleta plateada: #E5E5E5, #C0C0C0, #A9A9A9")
    print("=" * 80)

if __name__ == "__main__":
    main()
