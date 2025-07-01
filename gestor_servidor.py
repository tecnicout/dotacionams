#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gestor de Servidor - Sistema de Gestión de Dotación
Permite iniciar, detener y reiniciar el servidor Flask desde el escritorio
Autor: Sistema de Gestión de Dotación
Fecha: 2025-06-25
"""

import os
import sys
import subprocess
import signal
import time
import psutil
import webbrowser
import socket
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk
import threading
import json

class GestorServidor:
    def __init__(self):
        self.proceso_servidor = None
        self.directorio_proyecto = Path(__file__).parent.absolute()
        self.archivo_pid = self.directorio_proyecto / "servidor.pid"
        self.puerto = 5000
        self.host = "localhost"
        self.url_servidor = f"http://{self.host}:{self.puerto}"
        self.ips_locales = self.obtener_ips_locales()
        
        # Configuración de la interfaz
        self.ventana = None
        self.estado_label = None
        self.log_text = None
        self.inicializar_interfaz()
        
    def obtener_ips_locales(self):
        """Obtiene todas las IPs locales disponibles"""
        ips = []
        try:
            # Localhost siempre disponible
            ips.append(("Localhost", "127.0.0.1"))
            
            # Obtener IP local principal
            try:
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
            urls.append(f"{nombre}: http://{ip}:{self.puerto}")
        return urls
        
    def inicializar_interfaz(self):
        """Inicializa la interfaz gráfica"""
        self.ventana = tk.Tk()
        self.ventana.title("🚀 Gestor de Servidor - Sistema de Dotación")
        self.ventana.geometry("600x500")
        self.ventana.configure(bg='#0a0a0a')
        self.ventana.resizable(True, True)
        
        # Estilo moderno
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame principal
        main_frame = tk.Frame(self.ventana, bg='#0a0a0a', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Título
        titulo = tk.Label(
            main_frame, 
            text="🏢 Sistema de Gestión de Dotación",
            font=('Arial', 16, 'bold'),
            fg='#F5DEB3',
            bg='#0a0a0a'
        )
        titulo.pack(pady=(0, 10))
        
        # Estado del servidor
        estado_frame = tk.Frame(main_frame, bg='#0a0a0a')
        estado_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(
            estado_frame,
            text="Estado del Servidor:",
            font=('Arial', 12, 'bold'),
            fg='#DEB887',
            bg='#0a0a0a'
        ).pack(side='left')
        
        self.estado_label = tk.Label(
            estado_frame,
            text="⚫ Detenido",
            font=('Arial', 12, 'bold'),
            fg='#FF6B6B',
            bg='#0a0a0a'
        )
        self.estado_label.pack(side='left', padx=(10, 0))
        
        # Botones de control
        botones_frame = tk.Frame(main_frame, bg='#0a0a0a')
        botones_frame.pack(fill='x', pady=(0, 20))
        
        # Botón Iniciar
        self.btn_iniciar = tk.Button(
            botones_frame,
            text="🚀 Iniciar Servidor",
            command=self.iniciar_servidor,
            font=('Arial', 11, 'bold'),
            bg='#4CAF50',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2'
        )
        self.btn_iniciar.pack(side='left', padx=(0, 10))
        
        # Botón Detener
        self.btn_detener = tk.Button(
            botones_frame,
            text="⏹️ Detener Servidor",
            command=self.detener_servidor,
            font=('Arial', 11, 'bold'),
            bg='#FF5722',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            state='disabled'
        )
        self.btn_detener.pack(side='left', padx=(0, 10))
        
        # Botón Reiniciar
        self.btn_reiniciar = tk.Button(
            botones_frame,
            text="🔄 Reiniciar Servidor",
            command=self.reiniciar_servidor,
            font=('Arial', 11, 'bold'),
            bg='#FF9800',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            state='disabled'
        )
        self.btn_reiniciar.pack(side='left', padx=(0, 10))
        
        # Botón Abrir Navegador
        self.btn_navegador = tk.Button(
            botones_frame,
            text="🌐 Abrir en Navegador",
            command=self.abrir_navegador,
            font=('Arial', 11, 'bold'),
            bg='#2196F3',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            state='disabled'
        )
        self.btn_navegador.pack(side='left')
        
        # Información del servidor
        info_frame = tk.LabelFrame(
            main_frame,
            text="📊 Información del Servidor",
            font=('Arial', 10, 'bold'),
            fg='#DEB887',
            bg='#0a0a0a',
            bd=2,
            relief='groove'
        )
        info_frame.pack(fill='x', pady=(0, 20))
        
        info_text = f"""
🔗 URLs disponibles:
{chr(10).join(['   ' + url for url in self.mostrar_urls_disponibles()])}

📁 Directorio: {self.directorio_proyecto}
🐍 Python: {sys.version.split()[0]}
📱 Accesible desde red local
        """.strip()
        
        tk.Label(
            info_frame,
            text=info_text,
            font=('Courier', 9),
            fg='#F5DEB3',
            bg='#0a0a0a',
            justify='left'
        ).pack(padx=10, pady=10)
        
        # Log del servidor
        log_frame = tk.LabelFrame(
            main_frame,
            text="📝 Log del Servidor",
            font=('Arial', 10, 'bold'),
            fg='#DEB887',
            bg='#0a0a0a',
            bd=2,
            relief='groove'
        )
        log_frame.pack(fill='both', expand=True)
        
        # Área de texto para logs
        self.log_text = tk.Text(
            log_frame,
            height=12,
            font=('Courier', 9),
            bg='#1a1a1a',
            fg='#F5DEB3',
            insertbackground='#F5DEB3',
            selectbackground='#333333',
            wrap='word'
        )
        
        # Scrollbar para el log
        scrollbar = tk.Scrollbar(log_frame, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')
        
        # Verificar estado inicial
        self.verificar_estado_inicial()
        
        # Log inicial
        self.agregar_log("🎯 Gestor de Servidor iniciado correctamente")
        self.agregar_log(f"📁 Directorio del proyecto: {self.directorio_proyecto}")
        
    def agregar_log(self, mensaje):
        """Agrega un mensaje al log con timestamp"""
        timestamp = time.strftime("%H:%M:%S")
        mensaje_completo = f"[{timestamp}] {mensaje}\n"
        
        if self.log_text:
            self.log_text.insert('end', mensaje_completo)
            self.log_text.see('end')
            self.ventana.update_idletasks()
    
    def verificar_estado_inicial(self):
        """Verifica si hay un servidor ya ejecutándose"""
        if self.servidor_ejecutandose():
            self.actualizar_estado_interfaz(True)
            self.agregar_log("✅ Servidor detectado en ejecución")
        else:
            self.actualizar_estado_interfaz(False)
            self.agregar_log("⚫ Servidor detenido")
    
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
                                return True
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            # Verificar archivo PID
            if self.archivo_pid.exists():
                try:
                    with open(self.archivo_pid, 'r') as f:
                        pid = int(f.read().strip())
                    if psutil.pid_exists(pid):
                        return True
                    else:
                        self.archivo_pid.unlink()  # Eliminar PID obsoleto
                except:
                    pass
            
            return False
        except Exception as e:
            self.agregar_log(f"❌ Error verificando estado: {e}")
            return False
    
    def actualizar_estado_interfaz(self, ejecutandose):
        """Actualiza la interfaz según el estado del servidor"""
        if ejecutandose:
            self.estado_label.config(text="🟢 Ejecutándose", fg='#4CAF50')
            self.btn_iniciar.config(state='disabled')
            self.btn_detener.config(state='normal')
            self.btn_reiniciar.config(state='normal')
            self.btn_navegador.config(state='normal')
        else:
            self.estado_label.config(text="⚫ Detenido", fg='#FF6B6B')
            self.btn_iniciar.config(state='normal')
            self.btn_detener.config(state='disabled')
            self.btn_reiniciar.config(state='disabled')
            self.btn_navegador.config(state='disabled')
    
    def iniciar_servidor(self):
        """Inicia el servidor Flask"""
        try:
            if self.servidor_ejecutandose():
                messagebox.showwarning("Advertencia", "El servidor ya está ejecutándose")
                return
            
            self.agregar_log("🚀 Iniciando servidor...")
            
            # Cambiar al directorio del proyecto
            os.chdir(self.directorio_proyecto)
            
            # Comando para iniciar el servidor
            if os.name == 'nt':  # Windows
                comando = [sys.executable, "run.py"]
            else:  # Linux/Mac
                comando = [sys.executable, "run.py"]
            
            # Iniciar el proceso en segundo plano
            self.proceso_servidor = subprocess.Popen(
                comando,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            # Guardar PID
            with open(self.archivo_pid, 'w') as f:
                f.write(str(self.proceso_servidor.pid))
            
            # Esperar un momento para verificar que inició correctamente
            time.sleep(2)
            
            if self.servidor_ejecutandose():
                self.actualizar_estado_interfaz(True)
                self.agregar_log("✅ Servidor iniciado correctamente")
                self.agregar_log("🌐 URLs disponibles:")
                for url in self.mostrar_urls_disponibles():
                    self.agregar_log(f"   {url}")
                
                # Hilo para capturar la salida del servidor
                threading.Thread(target=self.leer_salida_servidor, daemon=True).start()
                
                urls_texto = "\n".join(self.mostrar_urls_disponibles())
                messagebox.showinfo("Éxito", f"Servidor iniciado correctamente\n\nURLs disponibles:\n{urls_texto}")
            else:
                self.agregar_log("❌ Error: El servidor no se inició correctamente")
                messagebox.showerror("Error", "No se pudo iniciar el servidor")
                
        except Exception as e:
            self.agregar_log(f"❌ Error iniciando servidor: {e}")
            messagebox.showerror("Error", f"Error al iniciar el servidor:\n{e}")
    
    def leer_salida_servidor(self):
        """Lee la salida del servidor en tiempo real"""
        if self.proceso_servidor:
            try:
                for line in iter(self.proceso_servidor.stdout.readline, ''):
                    if line:
                        self.agregar_log(f"📊 {line.strip()}")
                    if self.proceso_servidor.poll() is not None:
                        break
            except Exception as e:
                self.agregar_log(f"❌ Error leyendo salida: {e}")
    
    def detener_servidor(self):
        """Detiene el servidor Flask"""
        try:
            self.agregar_log("⏹️ Deteniendo servidor...")
            
            servidor_detenido = False
            
            # Intentar detener por PID guardado
            if self.archivo_pid.exists():
                try:
                    with open(self.archivo_pid, 'r') as f:
                        pid = int(f.read().strip())
                    
                    if psutil.pid_exists(pid):
                        proceso = psutil.Process(pid)
                        proceso.terminate()
                        
                        # Esperar a que termine
                        try:
                            proceso.wait(timeout=5)
                        except psutil.TimeoutExpired:
                            proceso.kill()
                        
                        servidor_detenido = True
                    
                    self.archivo_pid.unlink()
                except Exception as e:
                    self.agregar_log(f"⚠️ Error con PID: {e}")
            
            # Detener proceso si existe
            if self.proceso_servidor:
                try:
                    self.proceso_servidor.terminate()
                    self.proceso_servidor.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    self.proceso_servidor.kill()
                except Exception as e:
                    self.agregar_log(f"⚠️ Error terminando proceso: {e}")
                
                self.proceso_servidor = None
                servidor_detenido = True
            
            # Verificar puertos ocupados
            for proc in psutil.process_iter(['pid', 'name', 'connections']):
                try:
                    connections = proc.info['connections']
                    if connections:
                        for conn in connections:
                            if conn.laddr.port == self.puerto:
                                psutil.Process(proc.info['pid']).terminate()
                                servidor_detenido = True
                                break
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            # Actualizar interfaz
            time.sleep(1)
            self.actualizar_estado_interfaz(False)
            
            if servidor_detenido:
                self.agregar_log("✅ Servidor detenido correctamente")
                messagebox.showinfo("Éxito", "Servidor detenido correctamente")
            else:
                self.agregar_log("⚠️ No se encontró servidor ejecutándose")
                messagebox.showwarning("Advertencia", "No se encontró servidor ejecutándose")
                
        except Exception as e:
            self.agregar_log(f"❌ Error deteniendo servidor: {e}")
            messagebox.showerror("Error", f"Error al detener el servidor:\n{e}")
    
    def reiniciar_servidor(self):
        """Reinicia el servidor Flask"""
        self.agregar_log("🔄 Reiniciando servidor...")
        self.detener_servidor()
        time.sleep(2)
        self.iniciar_servidor()
    
    def abrir_navegador(self):
        """Abre el navegador web con la aplicación"""
        try:
            if self.servidor_ejecutandose():
                # Usar la primera IP disponible
                ip = self.ips_locales[0][1] if self.ips_locales else "localhost"
                url = f"http://{ip}:{self.puerto}"
                webbrowser.open(url)
                self.agregar_log(f"🌐 Navegador abierto en: {url}")
            else:
                messagebox.showwarning("Advertencia", "El servidor no está ejecutándose")
        except Exception as e:
            messagebox.showerror("Error", f"Error al abrir el navegador:\n{e}")
    
    def al_cerrar(self):
        """Maneja el cierre de la aplicación"""
        try:
            if messagebox.askquestion("Confirmar", "¿Desea cerrar el gestor de servidor?") == 'yes':
                if self.servidor_ejecutandose():
                    if messagebox.askquestion("Servidor Activo", "¿Desea detener el servidor antes de cerrar?") == 'yes':
                        self.detener_servidor()
                self.ventana.destroy()
        except Exception as e:
            print(f"Error al cerrar: {e}")
            self.ventana.destroy()
    
    def ejecutar(self):
        """Ejecuta la interfaz gráfica"""
        self.ventana.protocol("WM_DELETE_WINDOW", self.al_cerrar)
        
        # Centrar ventana
        self.ventana.update_idletasks()
        x = (self.ventana.winfo_screenwidth() // 2) - (self.ventana.winfo_width() // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (self.ventana.winfo_height() // 2)
        self.ventana.geometry(f"+{x}+{y}")
        
        self.ventana.mainloop()

def main():
    """Función principal"""
    try:
        # Verificar si tkinter está disponible
        import tkinter
        
        # Crear y ejecutar el gestor
        gestor = GestorServidor()
        gestor.ejecutar()
        
    except ImportError:
        print("❌ Error: tkinter no está disponible")
        print("📦 Instale tkinter para usar la interfaz gráfica")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error fatal: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
