#!/usr/bin/env python3
"""
Script para verificar que el footer y dashboard estén correctamente configurados
"""

import os
import re

def verificar_footer_dashboard():
    """Verifica que el footer y dashboard tengan los estilos correctos"""
    
    css_path = "app/static/css/dotarap-material.css"
    
    if not os.path.exists(css_path):
        print("❌ Archivo CSS no encontrado")
        return False
    
    with open(css_path, 'r', encoding='utf-8') as f:
        css_content = f.read()
    
    # Verificar footer claro (no negro)
    footer_checks = [
        r'\.footer-dotar\s*{[^}]*background:[^}]*linear-gradient\([^}]*#f5f5f5',
        r'background:\s*white\s*!important',
        r'color:\s*#666666\s*!important'
    ]
    
    print("🔍 Verificando estilos del footer...")
    footer_ok = True
    for check in footer_checks:
        if not re.search(check, css_content, re.IGNORECASE):
            print(f"❌ Falta estilo del footer: {check}")
            footer_ok = False
    
    if footer_ok:
        print("✅ Footer configurado correctamente (colores claros)")
    
    # Verificar dashboard
    dashboard_checks = [
        r'\.dashboard-section\s*{[^}]*background:[^}]*#fff\s*!important',
        r'\.dashboard-section\s*{[^}]*display:[^}]*block\s*!important',
        r'\.info-box\s*{[^}]*background-color:\s*white'
    ]
    
    print("\n🔍 Verificando estilos del dashboard...")
    dashboard_ok = True
    for check in dashboard_checks:
        if not re.search(check, css_content, re.IGNORECASE):
            print(f"❌ Falta estilo del dashboard: {check}")
            dashboard_ok = False
    
    if dashboard_ok:
        print("✅ Dashboard configurado correctamente")
    
    # Verificar que no hay estilos negros
    print("\n🔍 Verificando que no hay estilos negros problemáticos...")
    black_patterns = [
        r'background[^}]*#000',
        r'background[^}]*black',
        r'color[^}]*#000(?!0)'  # Evita match con colores como #0000ff
    ]
    
    problemas_negros = []
    for pattern in black_patterns:
        matches = re.finditer(pattern, css_content, re.IGNORECASE)
        for match in matches:
            # Verificar si no está en un comentario
            start_pos = max(0, match.start() - 100)
            context = css_content[start_pos:match.end() + 100]
            if not '/*' in context[:100] or '*/' in context[:100]:
                problemas_negros.append((match.group(), match.start()))
    
    if problemas_negros:
        print("⚠️  Posibles estilos negros encontrados:")
        for problema, pos in problemas_negros[:3]:  # Solo mostrar primeros 3
            print(f"   - {problema}")
    else:
        print("✅ No se encontraron estilos negros problemáticos")
    
    # Verificar grid responsive
    print("\n🔍 Verificando grid responsive...")
    grid_patterns = [
        r'\.row\s*{[^}]*display:\s*flex\s*!important',
        r'\.col-lg-3\s*{[^}]*flex:\s*0\s*0\s*25%',
        r'@media[^}]*max-width:\s*768px'
    ]
    
    grid_ok = all(re.search(pattern, css_content, re.IGNORECASE) for pattern in grid_patterns)
    
    if grid_ok:
        print("✅ Grid responsive configurado correctamente")
    else:
        print("❌ Faltan estilos del grid responsive")
    
    print("\n" + "="*50)
    if footer_ok and dashboard_ok and grid_ok:
        print("🎉 VERIFICACIÓN EXITOSA: Footer y Dashboard configurados correctamente")
        print("   - Footer: Colores claros (no negro)")
        print("   - Dashboard: Visible y estilizado")
        print("   - Grid: Responsive y funcional")
        return True
    else:
        print("❌ VERIFICACIÓN FALLIDA: Hay problemas pendientes")
        return False

if __name__ == "__main__":
    verificar_footer_dashboard()
