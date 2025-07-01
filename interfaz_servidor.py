#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Interfaz Gráfica de Control del Servidor - Sistema de Gestión de Dotación
Una interfaz simple y moderna para controlar el servidor Flask
"""

import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import threading
import time
import os
import sys
import socket
import webbrowser
from pathlib import Path

class InterfazControlServidor:
    def __init__(self):
        self.directorio_proyecto = Path(__file__).parent.absolute()
        self.archivo_pid = self.directorio_proyecto / "servidor.pid"
        self.puerto = 5000
        self.ventana = None
        self.estado_label = None
        self.proceso_servidor = None
        self.ips_locales = self.obtener_ips_locales()
        
        self.crear_interfaz()
        self.actualizar_estado()
        
    def obtener_ips_locales(self):
        """Obtener todas las IPs locales disponibles"""
        ips = []
        try:
            ips.append(("Localhost", "127.0.0.1"))
            
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                ip_local = s.getsockname()[0]
                s.close()
                if ip_local != "127.0.0.1":
                    ips.append(("Red Local", ip_local))
            except:
                pass
            
            try:
                hostname = socket.gethostname()
                ip_addresses = socket.getaddrinfo(hostname, None, socket.AF_INET)
                for ip_info in ip_addresses:
                    ip = ip_info[4][0]
                    if ip not in [ip_data[1] for ip_data in ips] and not ip.startswith("127."):
                        ips.append(("Hostname", ip))
            except:
                pass
                
        except Exception:
            pass
        
        return ips if ips else [("Localhost", "127.0.0.1")]
        
    def crear_interfaz(self):
        """Crear la interfaz gráfica"""
        self.ventana = tk.Tk()
        self.ventana.title("🚀 Control del Servidor - Sistema de Dotación")
        self.ventana.geometry("500x400")
        self.ventana.configure(bg='#2b2b2b')
        self.ventana.resizable(False, False)
        
        # Configurar el estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores personalizados
        style.configure('Title.TLabel', 
                       background='#2b2b2b', 
                       foreground='#f0f0f0',
                       font=('Arial', 16, 'bold'))
        
        style.configure('Status.TLabel',
                       background='#2b2b2b',
                       foreground='#4CAF50',
                       font=('Arial', 12, 'bold'))
        
        style.configure('Modern.TButton',
                       padding=(10, 8),
                       font=('Arial', 10, 'bold'))
        
        # Título
        titulo = ttk.Label(self.ventana, 
                          text="🚀 Sistema de Gestión de Dotación",
                          style='Title.TLabel')
        titulo.pack(pady=20)
        
        # Subtítulo
        subtitulo = ttk.Label(self.ventana,
                             text="Control del Servidor Flask",
                             style='Title.TLabel')
        subtitulo.pack(pady=(0, 30))
        
        # Frame para el estado
        frame_estado = tk.Frame(self.ventana, bg='#2b2b2b')
        frame_estado.pack(pady=10)
        
        tk.Label(frame_estado, 
                text="Estado del Servidor:",
                bg='#2b2b2b',
                fg='#f0f0f0',
                font=('Arial', 12)).pack()
        
        self.estado_label = tk.Label(frame_estado,
                                    text="⚫ DETENIDO",
                                    bg='#2b2b2b',
                                    fg='#f44336',
                                    font=('Arial', 14, 'bold'))
        self.estado_label.pack(pady=5)
        
        # Frame para botones
        frame_botones = tk.Frame(self.ventana, bg='#2b2b2b')
        frame_botones.pack(pady=30)
        
        # Botones principales
        self.btn_iniciar = tk.Button(frame_botones,
                                    text="🚀 Iniciar Servidor",
                                    command=self.iniciar_servidor_async,
                                    bg='#4CAF50',
                                    fg='white',
                                    font=('Arial', 11, 'bold'),
                                    padx=20,
                                    pady=10,
                                    cursor='hand2')
        self.btn_iniciar.pack(pady=5, fill='x')
        
        self.btn_detener = tk.Button(frame_botones,
                                    text="🛑 Detener Servidor",
                                    command=self.detener_servidor_async,
                                    bg='#f44336',
                                    fg='white',
                                    font=('Arial', 11, 'bold'),
                                    padx=20,
                                    pady=10,
                                    cursor='hand2')
        self.btn_detener.pack(pady=5, fill='x')
        
        self.btn_reiniciar = tk.Button(frame_botones,
                                     text="🔄 Reiniciar Servidor",
                                     command=self.reiniciar_servidor_async,
                                     bg='#FF9800',
                                     fg='white',
                                     font=('Arial', 11, 'bold'),
                                     padx=20,
                                     pady=10,
                                     cursor='hand2')
        self.btn_reiniciar.pack(pady=5, fill='x')
        
        self.btn_navegador = tk.Button(frame_botones,
                                      text="🌐 Abrir en Navegador",
                                      command=self.abrir_navegador,
                                      bg='#2196F3',
                                      fg='white',
                                      font=('Arial', 11, 'bold'),
                                      padx=20,
                                      pady=10,
                                      cursor='hand2')
        self.btn_navegador.pack(pady=5, fill='x')
        
        # Información
        frame_info = tk.Frame(self.ventana, bg='#2b2b2b')
        frame_info.pack(pady=20)
        
        info_urls = []
        for nombre, ip in self.ips_locales:
            info_urls.append(f"{nombre}: http://{ip}:{self.puerto}")
        
        info_text = f"📍 URLs: {' | '.join(info_urls[:2])}"  # Mostrar solo las 2 primeras
        
        tk.Label(frame_info,
                text=info_text,
                bg='#2b2b2b',
                fg='#888888',
                font=('Arial', 9)).pack()
        
        # Auto-actualizar estado cada 2 segundos
        self.actualizar_estado_automatico()
        
    def servidor_ejecutandose(self):
        """Verificar si el servidor está ejecutándose"""
        if not self.archivo_pid.exists():
            return False
            
        try:
            with open(self.archivo_pid, 'r') as f:
                pid = int(f.read().strip())
            
            # Verificar si el proceso existe
            try:
                os.kill(pid, 0)
                return True
            except OSError:
                self.archivo_pid.unlink(missing_ok=True)
                return False
                
        except (ValueError, FileNotFoundError):
            self.archivo_pid.unlink(missing_ok=True)
            return False
    
    def actualizar_estado(self):
        """Actualizar el estado visual"""
        if self.servidor_ejecutandose():
            self.estado_label.config(text="🟢 EJECUTÁNDOSE", fg='#4CAF50')
            self.btn_iniciar.config(state='disabled')
            self.btn_detener.config(state='normal')
            self.btn_reiniciar.config(state='normal')
            self.btn_navegador.config(state='normal')
        else:
            self.estado_label.config(text="⚫ DETENIDO", fg='#f44336')
            self.btn_iniciar.config(state='normal')
            self.btn_detener.config(state='disabled')
            self.btn_reiniciar.config(state='disabled')
            self.btn_navegador.config(state='disabled')
    
    def actualizar_estado_automatico(self):
        """Actualizar estado automáticamente cada 2 segundos"""
        self.actualizar_estado()
        self.ventana.after(2000, self.actualizar_estado_automatico)
    
    def ejecutar_comando(self, comando):
        """Ejecutar comando de control del servidor"""
        try:
            resultado = subprocess.run(
                [sys.executable, "servidor_control.py", comando],
                cwd=self.directorio_proyecto,
                capture_output=True,
                text=True
            )
            return resultado.returncode == 0, resultado.stdout
        except Exception as e:
            return False, str(e)
    
    def iniciar_servidor_async(self):
        """Iniciar servidor en hilo separado"""
        def iniciar():
            exito, salida = self.ejecutar_comando("iniciar")
            if exito:
                urls_info = "\n".join([f"{nombre}: http://{ip}:{self.puerto}" for nombre, ip in self.ips_locales])
                messagebox.showinfo("Éxito", f"Servidor iniciado correctamente\n\nURLs disponibles:\n{urls_info}")
            else:
                messagebox.showerror("Error", f"Error al iniciar servidor:\n{salida}")
            self.actualizar_estado()
        
        threading.Thread(target=iniciar, daemon=True).start()
    
    def detener_servidor_async(self):
        """Detener servidor en hilo separado"""
        def detener():
            exito, salida = self.ejecutar_comando("detener")
            if exito:
                messagebox.showinfo("Éxito", "Servidor detenido correctamente")
            else:
                messagebox.showerror("Error", f"Error al detener servidor:\n{salida}")
            self.actualizar_estado()
        
        threading.Thread(target=detener, daemon=True).start()
    
    def reiniciar_servidor_async(self):
        """Reiniciar servidor en hilo separado"""
        def reiniciar():
            exito, salida = self.ejecutar_comando("reiniciar")
            if exito:
                messagebox.showinfo("Éxito", "Servidor reiniciado correctamente")
            else:
                messagebox.showerror("Error", f"Error al reiniciar servidor:\n{salida}")
            self.actualizar_estado()
        
        threading.Thread(target=reiniciar, daemon=True).start()
    
    def abrir_navegador(self):
        """Abrir navegador web"""
        if self.servidor_ejecutandose():
            # Usar la primera IP disponible
            ip = self.ips_locales[0][1] if self.ips_locales else "localhost"
            url = f"http://{ip}:{self.puerto}"
            webbrowser.open(url)
        else:
            messagebox.showwarning("Advertencia", "El servidor no está ejecutándose")
    
    def ejecutar(self):
        """Ejecutar la interfaz"""
        self.ventana.mainloop()

def main():
    """Función principal"""
    app = InterfazControlServidor()
    app.ejecutar()

if __name__ == "__main__":
    main()
