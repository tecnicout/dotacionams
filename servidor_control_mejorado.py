#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Control del Servidor - Sistema de Gestión de Dotación
Script simple para iniciar, detener y reiniciar el servidor Flask desde el escritorio
Incluye soporte para IP local automática
"""

import os
import sys
import subprocess
import time
import signal
import socket
from pathlib import Path
import argparse

class ControlServidor:
    def __init__(self):
        self.directorio_proyecto = Path(__file__).parent.absolute()
        self.archivo_pid = self.directorio_proyecto / "servidor.pid"
        self.puerto = 5000
        self.proceso = None
        self.ips_locales = self.obtener_ips_locales()
        
    def obtener_ips_locales(self):
        """Obtiene todas las IPs locales disponibles"""
        ips = []
        try:
            # Localhost siempre disponible
            ips.append(("Localhost", "127.0.0.1"))
            
            # Obtener IP local principal
            try:
                # Conectar a un servidor externo para obtener la IP local
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                ip_local = s.getsockname()[0]
                s.close()
                if ip_local != "127.0.0.1":
                    ips.append(("Red Local", ip_local))
            except:
                pass
            
            # Obtener hostname y todas sus IPs
            try:
                hostname = socket.gethostname()
                ip_addresses = socket.getaddrinfo(hostname, None, socket.AF_INET)
                for ip_info in ip_addresses:
                    ip = ip_info[4][0]
                    # Evitar duplicados y localhost
                    if ip not in [ip_data[1] for ip_data in ips] and not ip.startswith("127."):
                        ips.append(("Hostname", ip))
            except:
                pass
                
        except Exception:
            pass
        
        return ips if ips else [("Localhost", "127.0.0.1")]
    
    def mostrar_urls_disponibles(self):
        """Muestra todas las URLs disponibles"""
        urls = []
        for nombre, ip in self.ips_locales:
            urls.append(f"🌐 {nombre}: http://{ip}:{self.puerto}")
        return urls
        
    def servidor_ejecutandose(self):
        """Verifica si el servidor está ejecutándose revisando el archivo PID"""
        if not self.archivo_pid.exists():
            return False, None
            
        try:
            with open(self.archivo_pid, 'r') as f:
                pid = int(f.read().strip())
            
            # Verificar si el proceso existe
            try:
                os.kill(pid, 0)  # No mata el proceso, solo verifica si existe
                return True, pid
            except OSError:
                # El proceso no existe, limpiar el archivo PID
                self.archivo_pid.unlink(missing_ok=True)
                return False, None
                
        except (ValueError, FileNotFoundError):
            self.archivo_pid.unlink(missing_ok=True)
            return False, None
    
    def iniciar(self):
        """Inicia el servidor Flask"""
        print("🏢 Sistema de Gestión de Dotación")
        print("=" * 40)
        
        ejecutandose, pid = self.servidor_ejecutandose()
        if ejecutandose:
            print(f"⚠️  El servidor ya está ejecutándose (PID: {pid})")
            print("📍 URLs disponibles:")
            for url in self.mostrar_urls_disponibles():
                print(f"   {url}")
            return True
        
        try:
            print("🚀 Iniciando servidor...")
            print("🌐 Configurando acceso desde red local...")
            
            # Cambiar al directorio del proyecto
            os.chdir(self.directorio_proyecto)
            
            # Iniciar el servidor en segundo plano
            if os.name == 'nt':  # Windows
                # Usar CREATE_NEW_PROCESS_GROUP para poder detenerlo después
                self.proceso = subprocess.Popen(
                    [sys.executable, "run.py"],
                    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            else:  # Linux/Mac
                self.proceso = subprocess.Popen(
                    [sys.executable, "run.py"],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            
            # Guardar el PID
            with open(self.archivo_pid, 'w') as f:
                f.write(str(self.proceso.pid))
            
            # Esperar un momento para que el servidor se inicie
            time.sleep(3)
            
            # Verificar que se inició correctamente
            if self.proceso.poll() is None:  # El proceso sigue ejecutándose
                print("✅ Servidor iniciado correctamente")
                print("📍 URLs disponibles:")
                for url in self.mostrar_urls_disponibles():
                    print(f"   {url}")
                print(f"📋 PID: {self.proceso.pid}")
                print("📱 Accesible desde cualquier dispositivo en la red local")
                print("\n💡 Para detener el servidor, ejecute:")
                print(f"   python {Path(__file__).name} detener")
                return True
            else:
                print("❌ Error: El servidor no se pudo iniciar")
                self.archivo_pid.unlink(missing_ok=True)
                return False
                
        except Exception as e:
            print(f"❌ Error al iniciar el servidor: {e}")
            self.archivo_pid.unlink(missing_ok=True)
            return False
    
    def detener(self):
        """Detiene el servidor Flask"""
        print("🏢 Sistema de Gestión de Dotación")
        print("=" * 40)
        
        ejecutandose, pid = self.servidor_ejecutandose()
        if not ejecutandose:
            print("⚠️  El servidor no está ejecutándose")
            return True
        
        try:
            print(f"🛑 Deteniendo servidor (PID: {pid})...")
            
            if os.name == 'nt':  # Windows
                # Usar taskkill para Windows
                subprocess.run(['taskkill', '/F', '/PID', str(pid)], 
                             capture_output=True)
            else:  # Linux/Mac
                os.kill(pid, signal.SIGTERM)
                time.sleep(2)
                try:
                    os.kill(pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            
            # Limpiar archivo PID
            self.archivo_pid.unlink(missing_ok=True)
            
            print("✅ Servidor detenido correctamente")
            return True
            
        except Exception as e:
            print(f"❌ Error al detener el servidor: {e}")
            print("💡 Intente cerrar manualmente el proceso o reiniciar el sistema")
            return False
    
    def reiniciar(self):
        """Reinicia el servidor Flask"""
        print("🏢 Sistema de Gestión de Dotación")
        print("=" * 40)
        print("🔄 Reiniciando servidor...")
        
        # Detener el servidor
        self.detener()
        time.sleep(2)
        
        # Iniciar el servidor
        return self.iniciar()
    
    def estado(self):
        """Muestra el estado del servidor"""
        print("🏢 Sistema de Gestión de Dotación")
        print("=" * 40)
        print("📊 ESTADO DEL SERVIDOR")
        print("=" * 30)
        
        ejecutandose, pid = self.servidor_ejecutandose()
        
        if ejecutandose:
            print("🟢 Estado: EJECUTÁNDOSE")
            print(f"📋 PID: {pid}")
            print("📍 URLs disponibles:")
            for url in self.mostrar_urls_disponibles():
                print(f"   {url}")
        else:
            print("⚫ Estado: DETENIDO")
        
        print(f"📁 Directorio: {self.directorio_proyecto}")
        print(f"🐍 Python: {sys.version.split()[0]}")
        print(f"🌐 IPs detectadas: {len(self.ips_locales)}")
        
        return ejecutandose
    
    def abrir_navegador(self):
        """Abre el navegador web"""
        ejecutandose, _ = self.servidor_ejecutandose()
        if not ejecutandose:
            print("❌ El servidor no está ejecutándose")
            return False
        
        try:
            import webbrowser
            # Usar la primera IP disponible (localhost por defecto)
            ip = self.ips_locales[0][1]
            url = f"http://{ip}:{self.puerto}"
            print(f"🌐 Abriendo navegador en: {url}")
            webbrowser.open(url)
            return True
        except Exception as e:
            print(f"❌ Error al abrir el navegador: {e}")
            return False

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(
        description="Control del Servidor - Sistema de Gestión de Dotación",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python servidor_control.py iniciar    # Inicia el servidor
  python servidor_control.py detener    # Detiene el servidor
  python servidor_control.py reiniciar  # Reinicia el servidor
  python servidor_control.py estado     # Muestra el estado
  python servidor_control.py web        # Abre en el navegador
        """
    )
    
    parser.add_argument(
        'accion', 
        choices=['iniciar', 'detener', 'reiniciar', 'estado', 'web'],
        help='Acción a realizar',
        nargs='?'
    )
    
    # Si no hay argumentos, mostrar ayuda
    if len(sys.argv) == 1:
        print("🏢 Sistema de Gestión de Dotación - Control del Servidor")
        print("=" * 55)
        print()
        print("Uso: python servidor_control.py [acción]")
        print()
        print("Acciones disponibles:")
        print("  iniciar    - Inicia el servidor Flask")
        print("  detener    - Detiene el servidor Flask")
        print("  reiniciar  - Reinicia el servidor Flask")
        print("  estado     - Muestra el estado del servidor")
        print("  web        - Abre el navegador web")
        print()
        print("Ejemplo:")
        print("  python servidor_control.py iniciar")
        print()
        # Mostrar IPs disponibles
        control = ControlServidor()
        print("🌐 IPs detectadas para acceso:")
        for nombre, ip in control.ips_locales:
            print(f"   {nombre}: {ip}")
        return
    
    args = parser.parse_args()
    control = ControlServidor()
    
    # Ejecutar la acción correspondiente
    if args.accion == 'iniciar':
        control.iniciar()
    elif args.accion == 'detener':
        control.detener()
    elif args.accion == 'reiniciar':
        control.reiniciar()
    elif args.accion == 'estado':
        control.estado()
    elif args.accion == 'web':
        control.abrir_navegador()

if __name__ == "__main__":
    main()
