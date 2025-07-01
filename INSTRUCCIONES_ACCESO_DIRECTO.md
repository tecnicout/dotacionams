# Instrucciones para crear acceso directo en el escritorio

## Para Windows:

1. **Acceso directo con interfaz gráfica:**
   - Clic derecho en el escritorio → "Nuevo" → "Acceso directo"
   - Ruta: `"C:\ruta\completa\a\iniciar_gestor.bat"`
   - Nombre: "🚀 Gestor Servidor Dotación"
   - Clic derecho en el acceso direcho → "Propiedades"
   - En "Iniciar en": poner la ruta del proyecto
   - Opcional: Cambiar icono

2. **Acceso directo con línea de comandos:**
   - Crear archivo `servidor_dotacion.bat` en el escritorio con:
   ```batch
   @echo off
   cd /d "E:\000000000001\ANALISIS DOTACION"
   python gestor_simple.py iniciar
   pause
   ```

3. **Acceso directo Python directo:**
   - Crear archivo `iniciar_servidor.bat` en el escritorio:
   ```batch
   @echo off
   cd /d "E:\000000000001\ANALISIS DOTACION"
   python gestor_servidor.py
   ```

## Para Linux/Mac:

1. **Script ejecutable (.sh):**
   ```bash
   #!/bin/bash
   cd "/ruta/completa/al/proyecto/ANALISIS DOTACION"
   python3 gestor_servidor.py
   ```
   
2. **Archivo .desktop (Linux):**
   ```desktop
   [Desktop Entry]
   Version=1.0
   Type=Application
   Name=Gestor Servidor Dotación
   Comment=Gestor de servidor para sistema de dotación
   Exec=python3 /ruta/completa/gestor_servidor.py
   Icon=utilities-terminal
   Path=/ruta/completa/al/proyecto
   Terminal=false
   StartupNotify=true
   ```

## Uso de los gestores:

### Gestor con Interfaz Gráfica (gestor_servidor.py):
- ✅ Interfaz visual moderna
- ✅ Botones para iniciar/detener/reiniciar
- ✅ Log en tiempo real
- ✅ Estado visual del servidor
- ✅ Abrir navegador automáticamente

### Gestor Simple (gestor_simple.py):
```bash
# Iniciar servidor
python gestor_simple.py iniciar

# Detener servidor  
python gestor_simple.py detener

# Reiniciar servidor
python gestor_simple.py reiniciar

# Ver estado
python gestor_simple.py estado
```

### Archivo Batch (iniciar_gestor.bat):
- ✅ Doble clic para ejecutar
- ✅ Verificación de Python
- ✅ Instalación automática de dependencias
- ✅ Manejo de errores

## Funcionalidades incluidas:

🔧 **Gestión completa del servidor:**
- Iniciar servidor Flask
- Detener servidor (por PID y puerto)
- Reiniciar servidor
- Verificar estado en tiempo real

🖥️ **Interfaz usuario amigable:**
- Ventana gráfica moderna
- Botones intuitivos
- Log de actividad
- Información del sistema

🛡️ **Control de procesos:**
- Gestión de PID
- Verificación de puertos
- Limpieza de procesos zombi
- Manejo de errores

🌐 **Integración con navegador:**
- Abrir aplicación automáticamente
- Verificación de disponibilidad
- URL configurada

📊 **Monitoreo:**
- Estado del servidor
- Información de memoria
- Tiempo de actividad
- Logs en tiempo real
