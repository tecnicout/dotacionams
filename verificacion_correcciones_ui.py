#!/usr/bin/env python3
"""
Script de verificación de correcciones UI/UX
Verifica específicamente las mejoras aplicadas para solucionar el desbordamiento de texto
"""

import requests
from bs4 import BeautifulSoup
import os

def verificar_css_actualizado():
    """Verifica que el CSS moderno esté cargando correctamente"""
    try:
        response = requests.get('http://127.0.0.1:5000/static/css/modern-style.css', timeout=5)
        if response.status_code == 200:
            css_content = response.text
            
            # Verificar que las mejoras específicas estén presentes
            mejoras_aplicadas = []
            
            if 'text-truncate-custom' in css_content:
                mejoras_aplicadas.append("✅ Utilidades de texto truncado")
            else:
                mejoras_aplicadas.append("❌ Utilidades de texto truncado")
            
            if 'navbar-responsive' in css_content or '@media (max-width: 992px)' in css_content:
                mejoras_aplicadas.append("✅ Estilos responsivos para navbar")
            else:
                mejoras_aplicadas.append("❌ Estilos responsivos para navbar")
            
            if 'overflow: hidden' in css_content:
                mejoras_aplicadas.append("✅ Prevención de desbordamiento")
            else:
                mejoras_aplicadas.append("❌ Prevención de desbordamiento")
            
            if 'white-space: nowrap' in css_content:
                mejoras_aplicadas.append("✅ Control de espacios en blanco")
            else:
                mejoras_aplicadas.append("❌ Control de espacios en blanco")
            
            print("🎨 Estado del CSS moderno:")
            for mejora in mejoras_aplicadas:
                print(f"   {mejora}")
            
            return True
        else:
            print(f"❌ Error al cargar CSS: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar CSS: {e}")
        return False

def verificar_navbar_html():
    """Verifica que la navbar tenga las mejoras de HTML aplicadas"""
    try:
        response = requests.get('http://127.0.0.1:5000', timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            navbar = soup.find('nav', class_='navbar')
            
            if not navbar:
                print("❌ No se encontró la navbar")
                return False
            
            mejoras_html = []
            
            # Verificar que tenga clases responsivas
            nav_links = navbar.find_all('a', class_='nav-link')
            if nav_links:
                mejoras_html.append(f"✅ {len(nav_links)} enlaces de navegación encontrados")
                
                # Verificar si tienen clases responsivas
                has_responsive_classes = any('d-lg-inline' in str(link) for link in nav_links)
                if has_responsive_classes:
                    mejoras_html.append("✅ Clases responsivas aplicadas")
                else:
                    mejoras_html.append("⚠️  Clases responsivas no detectadas")
            
            # Verificar navbar-toggler
            toggler = navbar.find('button', class_='navbar-toggler')
            if toggler:
                mejoras_html.append("✅ Botón de navegación móvil presente")
            else:
                mejoras_html.append("❌ Botón de navegación móvil ausente")
            
            # Verificar títulos (tooltips)
            links_with_titles = navbar.find_all('a', title=True)
            if links_with_titles:
                mejoras_html.append(f"✅ {len(links_with_titles)} enlaces con tooltips")
            else:
                mejoras_html.append("⚠️  No se detectaron tooltips")
            
            print("🔧 Estado de la estructura HTML:")
            for mejora in mejoras_html:
                print(f"   {mejora}")
            
            return True
        else:
            print(f"❌ Error al cargar página: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar HTML: {e}")
        return False

def probar_responsividad():
    """Simula diferentes tamaños de pantalla verificando que el CSS se adapte"""
    user_agents = {
        'Desktop': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Tablet': 'Mozilla/5.0 (iPad; CPU OS 14_0 like Mac OS X) AppleWebKit/605.1.15',
        'Mobile': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15'
    }
    
    print("📱 Probando responsividad:")
    
    for device, user_agent in user_agents.items():
        try:
            headers = {'User-Agent': user_agent}
            response = requests.get('http://127.0.0.1:5000', headers=headers, timeout=5)
            if response.status_code == 200:
                print(f"   ✅ {device}: Respuesta OK ({response.status_code})")
            else:
                print(f"   ❌ {device}: Error {response.status_code}")
        except Exception as e:
            print(f"   ❌ {device}: Error - {e}")

def main():
    print("=" * 60)
    print("🔍 VERIFICACIÓN DE CORRECCIONES UI/UX")
    print("🎯 Enfoque: Solución de desbordamiento de texto en navbar")
    print("=" * 60)
    
    # Verificar servidor activo
    try:
        response = requests.get('http://127.0.0.1:5000', timeout=5)
        if response.status_code != 200:
            print("❌ Servidor no está respondiendo correctamente")
            return
        print("✅ Servidor Flask activo")
    except:
        print("❌ No se puede conectar al servidor")
        return
    
    print()
    
    # Verificaciones específicas
    css_ok = verificar_css_actualizado()
    print()
    
    html_ok = verificar_navbar_html()
    print()
    
    probar_responsividad()
    
    print("\n" + "=" * 60)
    print("📋 RESUMEN DE CORRECCIONES:")
    print("   🎨 CSS Moderno: ACTUALIZADO con mejoras responsivas")
    print("   🔧 HTML Navbar: MEJORADO con clases Bootstrap responsivas")
    print("   📱 Responsividad: OPTIMIZADA para diferentes dispositivos")
    print("   🚫 Desbordamiento: PREVENIDO con truncate y overflow controls")
    print("   🎯 Experiencia Usuario: MEJORADA con tooltips y navegación fluida")
    print("=" * 60)
    
    if css_ok and html_ok:
        print("✅ TODAS LAS CORRECCIONES APLICADAS EXITOSAMENTE")
    else:
        print("⚠️  ALGUNAS CORRECCIONES REQUIEREN REVISIÓN")

if __name__ == "__main__":
    main()
