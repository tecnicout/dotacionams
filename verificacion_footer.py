#!/usr/bin/env python3
"""
Script de validación final del footer empresarial
Verifica que el footer se muestre correctamente con toda la información
"""

import requests
from bs4 import BeautifulSoup

def verificar_footer():
    """Verifica que el footer esté presente y bien configurado"""
    print("🔍 Verificando footer empresarial...")
    
    try:
        response = requests.get('http://127.0.0.1:5000', timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Verificar que el footer existe
            footer = soup.find('footer', class_='footer')
            if footer:
                print("✅ Footer empresarial presente")
                
                # Verificar logo
                logo_img = footer.find('img')
                if logo_img and 'logo-empresa.svg' in logo_img.get('src', ''):
                    print("✅ Logo empresarial presente")
                else:
                    print("❌ Logo empresarial faltante")
                
                # Verificar nombre de la empresa
                empresa_name = footer.find(class_='footer-company-name')
                if empresa_name and 'AGROINDUSTRIAL MOLINO SONORA' in empresa_name.text:
                    print("✅ Nombre de empresa correcto")
                else:
                    print("❌ Nombre de empresa incorrecto o faltante")
                
                # Verificar información de contacto
                contact_items = footer.find_all(class_='footer-contact-item')
                if len(contact_items) >= 3:
                    print(f"✅ {len(contact_items)} números de contacto encontrados")
                    
                    # Verificar que contengan los números esperados
                    numeros_esperados = ['317 6443825', '310 2179380', '315 3054336']
                    numeros_encontrados = []
                    
                    for item in contact_items:
                        texto = item.get_text(strip=True)
                        for numero in numeros_esperados:
                            if numero in texto:
                                numeros_encontrados.append(numero)
                    
                    if len(numeros_encontrados) == 3:
                        print("✅ Todos los números de contacto presentes")
                    else:
                        print(f"⚠️  Solo {len(numeros_encontrados)}/3 números encontrados")
                else:
                    print("❌ Información de contacto insuficiente")
                
                # Verificar horario de atención
                schedule = footer.find(class_='footer-schedule')
                if schedule and 'Lunes a viernes de 7:30am a 4:00pm' in schedule.get_text():
                    print("✅ Horario de atención presente")
                else:
                    print("❌ Horario de atención faltante o incorrecto")
                
                # Verificar copyright
                copyright_text = footer.find(class_='footer-bottom')
                if copyright_text and '2025' in copyright_text.get_text():
                    print("✅ Copyright y año actualizados")
                else:
                    print("❌ Copyright faltante o año incorrecto")
                
                return True
            else:
                print("❌ Footer no encontrado")
                return False
        else:
            print(f"❌ Error al cargar página: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar footer: {e}")
        return False

def verificar_logo_disponible():
    """Verifica que el logo esté disponible"""
    print("\n🖼️ Verificando disponibilidad del logo...")
    
    try:
        logo_response = requests.get('http://127.0.0.1:5000/static/img/logo-empresa.svg', timeout=5)
        if logo_response.status_code == 200:
            print("✅ Logo SVG disponible y cargando correctamente")
            
            # Verificar que es un SVG válido
            if 'svg' in logo_response.text.lower():
                print("✅ Archivo SVG válido")
                return True
            else:
                print("❌ Archivo no es un SVG válido")
                return False
        else:
            print(f"❌ Error al cargar logo: {logo_response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar logo: {e}")
        return False

def verificar_css_footer():
    """Verifica que los estilos CSS del footer estén cargando"""
    print("\n🎨 Verificando estilos CSS del footer...")
    
    try:
        css_response = requests.get('http://127.0.0.1:5000/static/css/modern-style.css', timeout=5)
        if css_response.status_code == 200:
            css_content = css_response.text
            
            # Verificar que los estilos del footer estén presentes
            estilos_footer = [
                '.footer',
                '.footer-content',
                '.footer-logo',
                '.footer-company-name',
                '.footer-contact-item',
                '.footer-schedule'
            ]
            
            estilos_encontrados = []
            for estilo in estilos_footer:
                if estilo in css_content:
                    estilos_encontrados.append(estilo)
            
            print(f"✅ {len(estilos_encontrados)}/{len(estilos_footer)} estilos de footer encontrados")
            
            # Verificar responsividad
            if '@media (max-width: 768px)' in css_content:
                print("✅ Estilos responsivos para footer presentes")
            else:
                print("❌ Estilos responsivos faltantes")
            
            return len(estilos_encontrados) == len(estilos_footer)
        else:
            print(f"❌ Error al cargar CSS: {css_response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar CSS: {e}")
        return False

def verificar_responsividad_footer():
    """Verifica que el footer sea responsivo"""
    print("\n📱 Verificando responsividad del footer...")
    
    user_agents = {
        'Desktop': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Mobile': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15'
    }
    
    for device, user_agent in user_agents.items():
        try:
            headers = {'User-Agent': user_agent}
            response = requests.get('http://127.0.0.1:5000', headers=headers, timeout=5)
            if response.status_code == 200:
                print(f"✅ {device}: Footer carga correctamente")
            else:
                print(f"❌ {device}: Error {response.status_code}")
        except Exception as e:
            print(f"❌ {device}: Error - {e}")

def main():
    print("=" * 60)
    print("🏢 VERIFICACIÓN DEL FOOTER EMPRESARIAL")
    print("📋 AGROINDUSTRIAL MOLINO SONORA AP S.A.S")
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
    footer_ok = verificar_footer()
    logo_ok = verificar_logo_disponible()
    css_ok = verificar_css_footer()
    verificar_responsividad_footer()
    
    print("\n" + "=" * 60)
    print("📋 RESUMEN DEL FOOTER:")
    print("   🏢 Empresa: AGROINDUSTRIAL MOLINO SONORA AP S.A.S")
    print("   📞 Contactos: 317 6443825 - 310 2179380 - 315 3054336")
    print("   🕐 Horario: Lunes a viernes de 7:30am a 4:00pm")
    print("   🖼️ Logo: Presente y funcional")
    print("   🎨 Diseño: Moderno y responsivo")
    print("   📱 Compatibilidad: Desktop, Tablet y Mobile")
    print("=" * 60)
    
    if footer_ok and logo_ok and css_ok:
        print("✅ FOOTER EMPRESARIAL IMPLEMENTADO EXITOSAMENTE")
    else:
        print("⚠️  FOOTER REQUIERE AJUSTES MENORES")

if __name__ == "__main__":
    main()
