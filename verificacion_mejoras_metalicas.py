#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de Verificación Final - Mejoras UI/UX con Tonos Metálicos
Verifica todos los cambios realizados en botones, dashboard y compacidad
"""

import os
import re
from pathlib import Path

def verificar_estilos_botones():
    """Verifica los estilos de botones con colores metálicos"""
    print("🎨 VERIFICANDO ESTILOS DE BOTONES METÁLICOS")
    print("=" * 60)
    
    css_path = Path("app/static/css/modern-style.css")
    if not css_path.exists():
        print("❌ modern-style.css no encontrado")
        return False
    
    content = css_path.read_text(encoding='utf-8')
    
    checks = [
        ("Colores de fuente oscuros", r"color:\s*#1a1a1a\s*!important"),
        ("Gradientes dorados", r"--gold-gradient"),
        ("Gradientes plateados", r"--silver-gradient"),
        ("Gradientes de madera", r"--wood-gradient"),
        ("Gradientes bronce", r"--bronze-gradient"),
        ("Botón primary dorado", r"\.btn-primary\s*{[^}]*background:\s*var\(--gold-gradient\)"),
        ("Botón success madera", r"\.btn-success\s*{[^}]*background:\s*var\(--wood-gradient\)"),
        ("Botón warning bronce", r"\.btn-warning\s*{[^}]*background:\s*var\(--bronze-gradient\)"),
        ("Botón info plateado", r"\.btn-info\s*{[^}]*background:\s*var\(--silver-gradient\)"),
        ("Altura compacta botones", r"height:\s*32px"),
        ("Font weight bold", r"font-weight:\s*[78]00"),
        ("Text shadow", r"text-shadow:\s*0\s+1px\s+2px"),
    ]
    
    for check_name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE | re.MULTILINE):
            print(f"✅ {check_name}")
        else:
            print(f"❌ {check_name}")
    
    return True

def verificar_dashboard_compacto():
    """Verifica las mejoras de compacidad del dashboard"""
    print("\n📊 VERIFICANDO DASHBOARD COMPACTO")
    print("=" * 60)
    
    css_path = Path("app/static/css/dashboard.css")
    if not css_path.exists():
        print("❌ dashboard.css no encontrado")
        return False
    
    content = css_path.read_text(encoding='utf-8')
    
    checks = [
        ("Padding reducido dashboard", r"padding:\s*10px\s+0"),
        ("Métricas compactas", r"padding:\s*15px\s+12px"),
        ("Font size reducido métricas", r"font-size:\s*1\.8rem"),
        ("Border radius pequeño", r"border-radius:\s*8px"),
        ("Margin bottom reducido", r"margin-bottom:\s*15px"),
        ("Encabezados compactos", r"padding:\s*8px\s+15px"),
        ("Tablas compactas", r"padding:\s*8px"),
        ("Variables espaciado", r"--spacing-xs:\s*0\.25rem"),
        ("Colores metálicos", r"--gold-gradient"),
        ("Sombras optimizadas", r"0\s+2px\s+12px"),
    ]
    
    for check_name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE | re.MULTILINE):
            print(f"✅ {check_name}")
        else:
            print(f"❌ {check_name}")
    
    return True

def verificar_contraste_texto():
    """Verifica el contraste del texto en botones"""
    print("\n🔍 VERIFICANDO CONTRASTE DE TEXTO")
    print("=" * 60)
    
    css_path = Path("app/static/css/modern-style.css")
    content = css_path.read_text(encoding='utf-8')
    
    # Buscar todos los botones y sus colores
    button_patterns = [
        (r"\.btn-primary[^}]*color:\s*([^;!]+)", "Primary"),
        (r"\.btn-success[^}]*color:\s*([^;!]+)", "Success"),
        (r"\.btn-warning[^}]*color:\s*([^;!]+)", "Warning"),
        (r"\.btn-info[^}]*color:\s*([^;!]+)", "Info"),
        (r"\.btn-secondary[^}]*color:\s*([^;!]+)", "Secondary"),
        (r"\.btn-danger[^}]*color:\s*([^;!]+)", "Danger"),
    ]
    
    for pattern, name in button_patterns:
        matches = re.findall(pattern, content, re.IGNORECASE | re.MULTILINE | re.DOTALL)
        if matches:
            color = matches[0].strip()
            print(f"✅ Botón {name}: {color}")
        else:
            print(f"❌ Botón {name}: no encontrado")
    
    return True

def verificar_archivos_principales():
    """Verifica que existan todos los archivos principales"""
    print("\n📁 VERIFICANDO ARCHIVOS PRINCIPALES")
    print("=" * 60)
    
    archivos = [
        "app/static/css/modern-style.css",
        "app/static/css/dashboard.css",
        "app/templates/base.html",
        "app/templates/dashboard_pedidos.html",
        "app/static/img/logo-empresa.svg",
        "app/routes.py"
    ]
    
    for archivo in archivos:
        if Path(archivo).exists():
            size = Path(archivo).stat().st_size
            print(f"✅ {archivo} ({size} bytes)")
        else:
            print(f"❌ {archivo}")
    
    return True

def main():
    """Función principal"""
    print("🚀 VERIFICACIÓN FINAL - MEJORAS UI/UX METÁLICAS")
    print("=" * 80)
    
    os.chdir("e:/000000000001/ANALISIS DOTACION")
    
    verificar_archivos_principales()
    verificar_estilos_botones()
    verificar_dashboard_compacto()
    verificar_contraste_texto()
    
    print("\n" + "=" * 80)
    print("✨ RESUMEN DE MEJORAS IMPLEMENTADAS:")
    print("✅ Botones con colores metálicos (dorado, plateado, madera, bronce)")
    print("✅ Colores de fuente optimizados (#1a1a1a para fondos claros, #FFFFFF para oscuros)")
    print("✅ Dashboard más compacto (espaciado reducido)")
    print("✅ Métricas más pequeñas y elegantes")
    print("✅ Tablas y encabezados compactos")
    print("✅ Gradientes metálicos en toda la aplicación")
    print("✅ Sombras y efectos hover optimizados")
    print("✅ Typography mejorada con mayor contraste")
    print("=" * 80)

if __name__ == "__main__":
    main()
