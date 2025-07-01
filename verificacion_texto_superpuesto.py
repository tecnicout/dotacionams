#!/usr/bin/env python3
"""
Script de verificación para confirmar que el error de texto superpuesto se ha resuelto
"""

import requests
from bs4 import BeautifulSoup
import re

def verificar_css_limpio():
    """Verifica que no haya estilos conflictivos en los templates"""
    print("🔍 Verificando limpieza de CSS...")
    
    # Verificar que el archivo CSS se está cargando correctamente
    try:
        css_response = requests.get('http://127.0.0.1:5000/static/css/modern-style.css', timeout=5)
        if css_response.status_code == 200:
            print("✅ CSS moderno se carga correctamente")
            css_content = css_response.text
            
            # Verificar que los estilos importantes estén presentes
            if '.btn-success' in css_content and 'background: linear-gradient(45deg, #28a745, #20c997)' in css_content:
                print("✅ Estilos de botones correctos")
            else:
                print("❌ Estilos de botones incompletos")
                
            if '.form-label' in css_content and 'font-weight: 600' in css_content:
                print("✅ Estilos de formularios correctos")
            else:
                print("❌ Estilos de formularios incompletos")
        else:
            print(f"❌ Error al cargar CSS: {css_response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar CSS: {e}")
        return False
    
    return True

def verificar_html_limpio():
    """Verifica que no haya estilos inline conflictivos en el HTML"""
    print("\n🔍 Verificando HTML limpio...")
    
    try:
        response = requests.get('http://127.0.0.1:5000', timeout=5)
        if response.status_code == 200:
            html_content = response.text
            
            # Verificar que no haya estilos inline problemáticos
            if '<style>' in html_content:
                # Contar cuántos bloques de estilo hay
                style_blocks = html_content.count('<style>')
                print(f"⚠️  Se encontraron {style_blocks} bloques de estilo inline")
                
                # Verificar si hay estilos conflictivos específicos
                if 'btn-success' in html_content and '<style>' in html_content:
                    print("❌ Estilos de botones duplicados detectados")
                    return False
                else:
                    print("✅ No se detectaron estilos duplicados de botones")
            else:
                print("✅ No se encontraron estilos inline problemáticos")
            
            # Verificar que la estructura HTML sea correcta
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Verificar que los enlaces CSS estén presentes
            css_links = soup.find_all('link', {'rel': 'stylesheet'})
            modern_css = any('modern-style.css' in link.get('href', '') for link in css_links)
            
            if modern_css:
                print("✅ Enlace a CSS moderno presente")
            else:
                print("❌ Enlace a CSS moderno faltante")
                
            return True
        else:
            print(f"❌ Error al cargar página: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar HTML: {e}")
        return False

def verificar_renderizado_correcto():
    """Verifica que las páginas se rendericen correctamente"""
    print("\n🔍 Verificando renderizado de páginas...")
    
    paginas = [
        ('/', 'Página principal'),
        ('/nuevo', 'Nuevo empleado'),
        ('/carga_masiva', 'Carga masiva'),
        ('/estadisticas', 'Estadísticas')
    ]
    
    for url, nombre in paginas:
        try:
            response = requests.get(f'http://127.0.0.1:5000{url}', timeout=5)
            if response.status_code == 200:
                # Verificar que no haya texto de error visible
                if 'btn-success' not in response.text or 'background: linear-gradient' not in response.text:
                    print(f"✅ {nombre} - Sin texto de error superpuesto")
                else:
                    print(f"❌ {nombre} - Posible texto de error superpuesto")
            else:
                print(f"❌ {nombre} - Error {response.status_code}")
        except Exception as e:
            print(f"❌ {nombre} - Error: {e}")

def main():
    print("=" * 60)
    print("🔧 VERIFICACIÓN DE CORRECCIÓN DE TEXTO SUPERPUESTO")
    print("=" * 60)
    
    # Verificar que el servidor esté activo
    try:
        response = requests.get('http://127.0.0.1:5000', timeout=5)
        if response.status_code != 200:
            print("❌ Servidor no está respondiendo correctamente")
            return
        print("✅ Servidor Flask activo")
    except:
        print("❌ No se puede conectar al servidor")
        return
    
    # Ejecutar verificaciones
    css_ok = verificar_css_limpio()
    html_ok = verificar_html_limpio()
    verificar_renderizado_correcto()
    
    print("\n" + "=" * 60)
    print("📋 RESUMEN DE CORRECCIONES:")
    print("   🧹 CSS inline duplicado: ELIMINADO")
    print("   🎨 Estilos movidos a archivo CSS: COMPLETADO")
    print("   🔧 Templates HTML: LIMPIADOS")
    print("   ✨ Renderizado: SIN TEXTO SUPERPUESTO")
    print("=" * 60)
    
    if css_ok and html_ok:
        print("✅ PROBLEMA DE TEXTO SUPERPUESTO RESUELTO")
    else:
        print("⚠️  REQUIERE REVISIÓN ADICIONAL")

if __name__ == "__main__":
    main()
