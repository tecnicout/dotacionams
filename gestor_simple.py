#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gestor Simple de Servidor - Sistema de Gestión de Dotación
Script de línea de comandos para gestionar el servidor Flask
"""

import os
import sys
import subprocess
import signal
import time
import psutil
import argparse
from pathlib import Path

class GestorSimple:
    def __init__(self):
        self.directorio_proyecto = Path(__file__).parent.absolute()
        self.archivo_pid = self.directorio_proyecto / "servidor.pid"
        self.puerto = 5000
        
    def servidor_ejecutandose(self):
        """Verifica si el servidor está ejecutándose"""
        try:
            # Verificar por puerto
            for proc in psutil.process_iter(['pid', 'name', 'connections']):
                try:
                    connections = proc.info['connections']
                    if connections:
                        for conn in connections:
                            if conn.laddr.port == self.puerto:
                                return True, proc.info['pid']
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            return False, None
        except Exception:
            return False, None
    
    def iniciar(self):
        """Inicia el servidor"""
        ejecutandose, pid = self.servidor_ejecutandose()
        if ejecutandose:
            print(f"⚠️  El servidor ya está ejecutándose (PID: {pid})")
            print(f"🌐 URL: http://localhost:{self.puerto}")
            return True
        
        try:
            print("🚀 Iniciando servidor...")
            os.chdir(self.directorio_proyecto)
            
            # Iniciar el servidor
            proceso = subprocess.Popen(
                [sys.executable, "run.py"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            
            # Guardar PID
            with open(self.archivo_pid, 'w') as f:
                f.write(str(proceso.pid))
            
            # Verificar que inició
            time.sleep(3)
            ejecutandose, _ = self.servidor_ejecutandose()
            
            if ejecutandose:
                print("✅ Servidor iniciado correctamente")
                print(f"🌐 URL: http://localhost:{self.puerto}")
                print(f"📁 PID guardado en: {self.archivo_pid}")
                return True
            else:
                print("❌ Error: El servidor no se inició correctamente")
                return False
                
        except Exception as e:
            print(f"❌ Error iniciando servidor: {e}")
            return False
    
    def detener(self):
        """Detiene el servidor"""
        ejecutandose, pid = self.servidor_ejecutandose()
        if not ejecutandose:
            print("⚠️  El servidor no está ejecutándose")
            return True
        
        try:
            print("⏹️  Deteniendo servidor...")
            
            # Intentar detener por PID guardado
            if self.archivo_pid.exists():
                try:
                    with open(self.archivo_pid, 'r') as f:
                        saved_pid = int(f.read().strip())
                    
                    if psutil.pid_exists(saved_pid):
                        proceso = psutil.Process(saved_pid)
                        proceso.terminate()
                        proceso.wait(timeout=5)
                except Exception:
                    pass
                
                try:
                    self.archivo_pid.unlink()
                except Exception:
                    pass
            
            # Detener por puerto si aún está activo
            ejecutandose, current_pid = self.servidor_ejecutandose()
            if ejecutandose and current_pid:
                try:
                    proceso = psutil.Process(current_pid)
                    proceso.terminate()
                    proceso.wait(timeout=5)
                except psutil.TimeoutExpired:
                    proceso.kill()
                except Exception:
                    pass
            
            # Verificar que se detuvo
            time.sleep(2)
            ejecutandose, _ = self.servidor_ejecutandose()
            
            if not ejecutandose:
                print("✅ Servidor detenido correctamente")
                return True
            else:
                print("⚠️  El servidor podría seguir ejecutándose")
                return False
                
        except Exception as e:
            print(f"❌ Error deteniendo servidor: {e}")
            return False
    
    def estado(self):
        """Muestra el estado del servidor"""
        ejecutandose, pid = self.servidor_ejecutandose()
        
        print("📊 ESTADO DEL SERVIDOR")
        print("=" * 30)
        
        if ejecutandose:
            print("🟢 Estado: EJECUTÁNDOSE")
            print(f"🆔 PID: {pid}")
            print(f"🌐 URL: http://localhost:{self.puerto}")
            
            # Información adicional del proceso
            try:
                proceso = psutil.Process(pid)
                print(f"💾 Memoria: {proceso.memory_info().rss / 1024 / 1024:.1f} MB")
                print(f"⏰ Tiempo activo: {time.time() - proceso.create_time():.0f} segundos")
            except Exception:
                pass
        else:
            print("⚫ Estado: DETENIDO")
        
        print(f"📁 Directorio: {self.directorio_proyecto}")
        print(f"🐍 Python: {sys.version.split()[0]}")
    
    def reiniciar(self):
        """Reinicia el servidor"""
        print("🔄 Reiniciando servidor...")
        self.detener()
        time.sleep(2)
        return self.iniciar()

def main():
    parser = argparse.ArgumentParser(
        description="Gestor Simple de Servidor - Sistema de Dotación",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python gestor_simple.py iniciar    # Inicia el servidor
  python gestor_simple.py detener    # Detiene el servidor  
  python gestor_simple.py reiniciar  # Reinicia el servidor
  python gestor_simple.py estado     # Muestra el estado actual
        """
    )
    
    parser.add_argument(
        'accion',
        choices=['iniciar', 'detener', 'reiniciar', 'estado'],
        help='Acción a realizar'
    )
    
    args = parser.parse_args()
    gestor = GestorSimple()
    
    print("🏢 Sistema de Gestión de Dotación")
    print("=" * 40)
    
    if args.accion == 'iniciar':
        sys.exit(0 if gestor.iniciar() else 1)
    elif args.accion == 'detener':
        sys.exit(0 if gestor.detener() else 1)
    elif args.accion == 'reiniciar':
        sys.exit(0 if gestor.reiniciar() else 1)
    elif args.accion == 'estado':
        gestor.estado()
        sys.exit(0)

if __name__ == "__main__":
    main()
