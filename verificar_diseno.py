"""
Script de verificación para los cambios de diseño DotarAP
"""
import os
from pathlib import Path

def verificar_archivos():
    """Verificar que todos los archivos necesarios existen"""
    
    print("🔍 VERIFICANDO IMPLEMENTACIÓN DE DOTARAP")
    print("=" * 60)
    
    # Archivos que deben existir
    archivos_requeridos = [
        "app/templates/base.html",
        "app/templates/index.html", 
        "app/static/css/dotarap-material.css",
        "app/static/js/dotarap-material.js",
        "app/static/img/user.svg"
    ]
    
    print("\n📁 Verificando archivos:")
    todos_existen = True
    
    for archivo in archivos_requeridos:
        if os.path.exists(archivo):
            print(f"  ✅ {archivo}")
        else:
            print(f"  ❌ {archivo} - FALTANTE")
            todos_existen = False
    
    # Verificar contenido específico
    print("\n🔍 Verificando contenido:")
    
    # Verificar base.html
    try:
        with open("app/templates/base.html", "r", encoding="utf-8") as f:
            contenido_base = f.read()
            
        checks_base = [
            ("DotarAP en título", "DotarAP" in contenido_base),
            ("Eslogan presente", "Control y dotación con identidad AP" in contenido_base),
            ("Roboto font", "Roboto" in contenido_base),
            ("Material Icons", "Material+Icons" in contenido_base),
            ("CSS DotarAP", "dotarap-material.css" in contenido_base),
            ("JS DotarAP", "dotarap-material.js" in contenido_base),
            ("Sidebar presente", "leftsidebar" in contenido_base),
            ("User info", "user-info" in contenido_base)
        ]
        
        for check, resultado in checks_base:
            print(f"  {'✅' if resultado else '❌'} {check}")
            if not resultado:
                todos_existen = False
                
    except Exception as e:
        print(f"  ❌ Error leyendo base.html: {e}")
        todos_existen = False
    
    # Verificar CSS
    try:
        with open("app/static/css/dotarap-material.css", "r", encoding="utf-8") as f:
            contenido_css = f.read()
            
        checks_css = [
            ("Variables CSS", ":root" in contenido_css),
            ("Color primario rojo", "#f44336" in contenido_css),
            ("Font Roboto", "Roboto" in contenido_css),
            ("Material shadows", "shadow-" in contenido_css),
            ("Sidebar styles", ".sidebar" in contenido_css),
            ("Card styles", ".card" in contenido_css),
            ("Button styles", ".btn" in contenido_css),
            ("Responsive design", "@media" in contenido_css)
        ]
        
        for check, resultado in checks_css:
            print(f"  {'✅' if resultado else '❌'} {check}")
            if not resultado:
                todos_existen = False
                
    except Exception as e:
        print(f"  ❌ Error leyendo CSS: {e}")
        todos_existen = False
    
    # Verificar JavaScript
    try:
        with open("app/static/js/dotarap-material.js", "r", encoding="utf-8") as f:
            contenido_js = f.read()
            
        checks_js = [
            ("DOMContentLoaded", "DOMContentLoaded" in contenido_js),
            ("Sidebar init", "initSidebar" in contenido_js),
            ("Material effects", "initMaterialEffects" in contenido_js),
            ("Ripple effect", "createRipple" in contenido_js),
            ("Form validation", "initFormValidation" in contenido_js),
            ("Global utilities", "window.DotarAP" in contenido_js)
        ]
        
        for check, resultado in checks_js:
            print(f"  {'✅' if resultado else '❌'} {check}")
            if not resultado:
                todos_existen = False
                
    except Exception as e:
        print(f"  ❌ Error leyendo JavaScript: {e}")
        todos_existen = False
    
    # Verificar tamaño de archivos
    print("\n📊 Tamaños de archivos:")
    for archivo in archivos_requeridos:
        if os.path.exists(archivo):
            tamaño = os.path.getsize(archivo)
            print(f"  📄 {archivo}: {tamaño:,} bytes")
    
    # Resultado final
    print("\n" + "=" * 60)
    if todos_existen:
        print("🎉 ¡VERIFICACIÓN EXITOSA!")
        print("✅ Todos los archivos están presentes y contienen el contenido esperado")
        print("🚀 DotarAP está listo para usar con el nuevo diseño Material Design")
    else:
        print("❌ VERIFICACIÓN FALLIDA")
        print("⚠️  Algunos archivos o contenidos están faltantes")
        print("🔧 Revisar los elementos marcados con ❌")
    
    print("\n📋 RESUMEN DE IMPLEMENTACIÓN:")
    print("  🎨 Diseño: Material Design inspirado en AdminBSB")
    print("  🏷️  Branding: DotarAP con eslogan institucional") 
    print("  📱 Responsive: Mobile-first con sidebar adaptativo")
    print("  ⚡ Interactividad: Efectos Material y validaciones")
    print("  🎯 UX: Navegación intuitiva y acciones claras")
    
    return todos_existen

if __name__ == "__main__":
    verificar_archivos()
