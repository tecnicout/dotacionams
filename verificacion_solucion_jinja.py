#!/usr/bin/env python3
"""
Script de verificación para confirmar que la solución del error de sintaxis Jinja2 
ha sido exitosa y que el diseño DotarAP Material Design funciona correctamente.
"""

import os
import re
import subprocess
import time
import requests
from pathlib import Path

def print_section(title):
    """Imprime una sección con formato"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def print_status(check, status, details=""):
    """Imprime el estado de una verificación"""
    symbol = "✅" if status else "❌"
    print(f"{symbol} {check}")
    if details:
        print(f"   {details}")

def verificar_sintaxis_jinja():
    """Verifica que no hay errores de sintaxis en los templates"""
    print_section("VERIFICACIÓN DE SINTAXIS JINJA2")
    
    template_path = Path("app/templates/index.html")
    
    if not template_path.exists():
        print_status("Template index.html existe", False, "Archivo no encontrado")
        return False
    
    # Leer contenido del template
    with open(template_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Verificar que no hay bloques {% endif %} duplicados o mal balanceados
    if_count = content.count('{% if')
    endif_count = content.count('{% endif %}')
    
    print_status("Template index.html existe", True, f"Archivo encontrado: {len(content)} caracteres")
    print_status("Bloques {% if %} balanceados", if_count == endif_count, 
                f"if: {if_count}, endif: {endif_count}")
    
    # Verificar que no hay contenido duplicado
    has_duplicates = "<!-- Dashboard Cards -->" in content and content.count("<!-- Dashboard Cards -->") > 1
    print_status("Sin contenido duplicado", not has_duplicates, 
                "No se encontraron secciones duplicadas" if not has_duplicates else "Se encontró contenido duplicado")
    
    # Verificar estructura básica
    required_sections = [
        "Dashboard Cards",
        "Acciones Principales",
        "Lista de Empleados",
        "Estado vacío"
    ]
    
    all_sections_present = True
    for section in required_sections:
        if section not in content:
            all_sections_present = False
            print_status(f"Sección '{section}' presente", False)
        else:
            print_status(f"Sección '{section}' presente", True)
    
    return if_count == endif_count and not has_duplicates and all_sections_present

def verificar_servidor_funcionando():
    """Verifica que el servidor Flask esté funcionando"""
    print_section("VERIFICACIÓN DEL SERVIDOR")
    
    try:
        response = requests.get("http://127.0.0.1:5000", timeout=5)
        if response.status_code == 200:
            print_status("Servidor responde correctamente", True, f"Código: {response.status_code}")
            
            # Verificar que la respuesta contiene elementos del diseño
            content = response.text
            design_elements = [
                "DotarAP",
                "material-icons",
                "info-box",
                "bg-red",
                "Total Empleados"
            ]
            
            elements_found = 0
            for element in design_elements:
                if element in content:
                    elements_found += 1
                    print_status(f"Elemento '{element}' presente", True)
                else:
                    print_status(f"Elemento '{element}' presente", False)
            
            return elements_found >= 4
        else:
            print_status("Servidor responde correctamente", False, f"Código: {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        print_status("Servidor responde correctamente", False, f"Error: {str(e)}")
        return False

def verificar_archivos_diseno():
    """Verifica que todos los archivos de diseño están presentes"""
    print_section("VERIFICACIÓN DE ARCHIVOS DE DISEÑO")
    
    required_files = {
        "app/static/css/dotarap-material.css": "CSS Material Design",
        "app/static/js/dotarap-material.js": "JavaScript Material Design",
        "app/static/img/user.svg": "Avatar SVG",
        "app/templates/base.html": "Template base"
    }
    
    all_files_present = True
    for file_path, description in required_files.items():
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            print_status(f"{description}", True, f"Tamaño: {file_size} bytes")
        else:
            print_status(f"{description}", False, "Archivo no encontrado")
            all_files_present = False
    
    return all_files_present

def main():
    """Función principal de verificación"""
    print_section("VERIFICACIÓN COMPLETA DE LA SOLUCIÓN")
    print("Verificando que el error de sintaxis Jinja2 ha sido corregido")
    print("y que el diseño DotarAP Material Design funciona correctamente.")
    
    # Cambiar al directorio del proyecto
    os.chdir(os.path.dirname(__file__))
    
    # Realizar verificaciones
    sintaxis_ok = verificar_sintaxis_jinja()
    archivos_ok = verificar_archivos_diseno()
    servidor_ok = verificar_servidor_funcionando()
    
    # Resumen final
    print_section("RESUMEN DE VERIFICACIÓN")
    
    checks_passed = 0
    total_checks = 3
    
    if sintaxis_ok:
        checks_passed += 1
        print("✅ Sintaxis Jinja2: CORREGIDA")
    else:
        print("❌ Sintaxis Jinja2: CON ERRORES")
    
    if archivos_ok:
        checks_passed += 1
        print("✅ Archivos de diseño: PRESENTES")
    else:
        print("❌ Archivos de diseño: FALTANTES")
    
    if servidor_ok:
        checks_passed += 1
        print("✅ Servidor y diseño: FUNCIONANDO")
    else:
        print("❌ Servidor y diseño: CON PROBLEMAS")
    
    print(f"\nResultado final: {checks_passed}/{total_checks} verificaciones exitosas")
    
    if checks_passed == total_checks:
        print("\n🎉 ¡SOLUCIÓN EXITOSA!")
        print("   - Error de sintaxis Jinja2 corregido")
        print("   - Diseño DotarAP Material Design funcionando")
        print("   - Todos los archivos presentes")
        print("   - Servidor respondiendo correctamente")
        print("\n📱 Accede a la aplicación en: http://127.0.0.1:5000")
    else:
        print("\n⚠️  Solución parcial - Revisar elementos faltantes")
    
    return checks_passed == total_checks

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
