#!/usr/bin/env python3
"""
Script para debuggear y verificar el estado del dashboard y logo en tiempo real
"""

import requests
import os
from pathlib import Path

def verificar_dashboard_y_logo():
    print("🔍 DEBUGGING DASHBOARD Y LOGO")
    print("="*50)
    
    # 1. Verificar archivo index.html
    print("\n1. VERIFICANDO index.html:")
    index_path = Path("app/templates/index.html")
    if index_path.exists():
        with open(index_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        dashboard_sections = content.count('dashboard-section')
        section_titles = content.count('section-title')
        
        print(f"   ✅ Archivo existe: {len(content)} caracteres")
        print(f"   📊 dashboard-section encontradas: {dashboard_sections}")
        print(f"   🏷️  section-title encontradas: {section_titles}")
        
        if dashboard_sections > 0:
            print("   ✅ HTML del dashboard está correcto")
        else:
            print("   ❌ HTML del dashboard tiene problemas")
    else:
        print("   ❌ Archivo index.html no existe")
    
    # 2. Verificar CSS
    print("\n2. VERIFICANDO CSS:")
    css_path = Path("app/static/css/dotarap-material.css")
    if css_path.exists():
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()
        
        dashboard_css = '.dashboard-section' in css_content
        logo_css = '.brand-logo' in css_content
        btn_lg_css = '.btn-lg' in css_content
        
        print(f"   ✅ Archivo CSS existe: {len(css_content)} caracteres")
        print(f"   📊 .dashboard-section en CSS: {'✅' if dashboard_css else '❌'}")
        print(f"   🖼️  .brand-logo en CSS: {'✅' if logo_css else '❌'}")
        print(f"   🔘 .btn-lg en CSS: {'✅' if btn_lg_css else '❌'}")
    else:
        print("   ❌ Archivo CSS no existe")
    
    # 3. Verificar logo PNG
    print("\n3. VERIFICANDO LOGO PNG:")
    logo_path = Path("app/static/img/dotarap-logo.png")
    if logo_path.exists():
        size = os.path.getsize(logo_path)
        print(f"   ✅ Logo PNG existe: {size} bytes")
    else:
        print("   ❌ Logo PNG no existe")
    
    # 4. Verificar servidor
    print("\n4. VERIFICANDO SERVIDOR:")
    try:
        response = requests.get("http://127.0.0.1:5000", timeout=5)
        if response.status_code == 200:
            html = response.text
            
            checks = {
                'dashboard-section': 'dashboard-section' in html,
                'section-title': 'section-title' in html,
                'dotarap-logo.png': 'dotarap-logo.png' in html,
                'brand-logo': 'brand-logo' in html,
                'Panel de Control': 'Panel de Control' in html,
                'Acciones Principales': 'Acciones Principales' in html
            }
            
            print(f"   ✅ Servidor responde: HTTP {response.status_code}")
            for check, result in checks.items():
                print(f"   {'✅' if result else '❌'} {check}: {'Presente' if result else 'FALTA'}")
            
            # Buscar fragmentos específicos
            if 'dashboard-section' not in html:
                print("\n   🚨 PROBLEMA: dashboard-section no está en el HTML renderizado")
                print("   📋 Posibles causas:")
                print("      - Template index.html no se está cargando")
                print("      - Hay error en el template que impide renderizado")
                print("      - Cache del navegador")
            
        else:
            print(f"   ❌ Servidor error: HTTP {response.status_code}")
    
    except Exception as e:
        print(f"   ❌ Error conectando al servidor: {e}")
    
    print("\n" + "="*50)
    print("🔧 RECOMENDACIONES:")
    print("1. Forzar recarga del navegador (Ctrl+F5)")
    print("2. Verificar que no hay errores en la consola del navegador")
    print("3. Revisar logs del servidor Flask")

if __name__ == "__main__":
    # Cambiar al directorio correcto
    os.chdir(os.path.dirname(__file__) if os.path.dirname(__file__) else ".")
    verificar_dashboard_y_logo()
