# 🚀 Control del Servidor - Sistema de Gestión de Dotación

## Scripts Disponibles

Se han creado varios scripts para facilitar el control del servidor Flask desde el escritorio sin necesidad de abrir VS Code:

### 1. Script Principal de Control
- **`servidor_control.py`** - Script principal que permite todas las operaciones

### 2. Interfaz Gráfica
- **`interfaz_servidor.py`** - Interfaz gráfica moderna con botones
- **`interfaz_grafica.bat`** - Launcher para la interfaz gráfica

### 3. Archivos Batch para Windows
- **`control_servidor.bat`** - Menú interactivo completo
- **`iniciar_servidor.bat`** - Solo inicia el servidor
- **`detener_servidor.bat`** - Solo detiene el servidor  
- **`reiniciar_servidor.bat`** - Solo reinicia el servidor

### 4. Scripts Legacy (compatibilidad)
- **`gestor_servidor.py`** - Gestor anterior con interfaz gráfica
- **`gestor_simple.py`** - Gestor anterior por línea de comandos

## Uso desde Línea de Comandos

```bash
# Ver ayuda
python servidor_control.py

# Iniciar el servidor
python servidor_control.py iniciar

# Detener el servidor
python servidor_control.py detener

# Reiniciar el servidor
python servidor_control.py reiniciar

# Ver estado del servidor
python servidor_control.py estado

# Abrir en navegador
python servidor_control.py web
```

## Uso de la Interfaz Gráfica

La interfaz gráfica proporciona una forma visual y fácil de controlar el servidor:

```bash
# Abrir interfaz gráfica
python interfaz_servidor.py

# O usar el archivo batch en Windows
interfaz_grafica.bat
```

### Características de la Interfaz Gráfica:
- 🖥️ Interfaz moderna con tema oscuro
- 🔄 Auto-actualización del estado cada 2 segundos
- 🎯 Botones grandes y fáciles de usar
- 📊 Indicador visual del estado del servidor
- 🌐 Botón directo para abrir en navegador
- ⚡ Operaciones asíncronas sin bloquear la interfaz

## Crear Accesos Directos en el Escritorio

### Windows:

1. **Acceso directo con interfaz gráfica moderna:**
   - Clic derecho en el escritorio → "Nuevo" → "Acceso directo"
   - Ruta: `"E:\000000000001\ANALISIS DOTACION\interfaz_grafica.bat"`
   - Nombre: "🚀 Control Servidor Dotación (GUI)"

2. **Acceso directo con menú completo:**
   - Clic derecho en el escritorio → "Nuevo" → "Acceso directo"
   - Ruta: `"E:\000000000001\ANALISIS DOTACION\control_servidor.bat"`
   - Nombre: "🚀 Control Servidor Dotación"

3. **Acceso directo para iniciar servidor:**
   - Clic derecho en el escritorio → "Nuevo" → "Acceso direcho"
   - Ruta: `"E:\000000000001\ANALISIS DOTACION\iniciar_servidor.bat"`
   - Nombre: "🚀 Iniciar Servidor Dotación"

4. **Acceso directo para detener servidor:**
   - Clic derecho en el escritorio → "Nuevo" → "Acceso directo"
   - Ruta: `"E:\000000000001\ANALISIS DOTACION\detener_servidor.bat"`
   - Nombre: "🛑 Detener Servidor Dotación"

### Linux/Mac:

1. **Script ejecutable (.sh):**
   ```bash
   #!/bin/bash
   cd "/ruta/completa/al/proyecto"
   python3 servidor_control.py iniciar
   ```

2. **Archivo .desktop (Linux):**
   ```desktop
   [Desktop Entry]
   Version=1.0
   Type=Application
   Name=Control Servidor Dotación
   Comment=Control del servidor de dotación
   Exec=python3 /ruta/completa/servidor_control.py iniciar
   Icon=utilities-terminal
   Path=/ruta/completa/al/proyecto
   Terminal=true
   ```

## Características del Sistema

### ✅ Funciones Disponibles:
- ✅ Iniciar servidor Flask
- ✅ Detener servidor Flask
- ✅ Reiniciar servidor Flask
- ✅ Verificar estado del servidor
- ✅ Abrir automáticamente en navegador
- ✅ Control de procesos por PID
- ✅ Interfaz amigable con emojis
- ✅ Interfaz gráfica moderna (tkinter)
- ✅ Menú interactivo en batch
- ✅ Compatibilidad Windows/Linux/Mac
- ✅ Auto-actualización de estado

### 🔧 Características Técnicas:
- Control de procesos mediante PID
- Detección automática de estado
- Limpieza automática de archivos temporales
- Manejo de errores robusto
- Compatibilidad multiplataforma
- Sin dependencias externas adicionales

## Información del Servidor

- **Puerto:** 5000
- **URL Local:** http://localhost:5000
- **Archivo PID:** servidor.pid
- **Directorio de Trabajo:** Directorio del proyecto

## Solución de Problemas

### El servidor no inicia:
1. Verificar que Python esté instalado
2. Verificar que todas las dependencias estén instaladas (`pip install -r requirements.txt`)
3. Verificar que el puerto 5000 no esté ocupado

### El servidor no se detiene:
1. Usar el comando detener: `python servidor_control.py detener`
2. Si persiste, reiniciar manualmente: `taskkill /f /im python.exe`

### Error de permisos:
1. Ejecutar como administrador en Windows
2. Verificar permisos de escritura en el directorio

## Notas Importantes

- Los archivos .bat solo funcionan en Windows
- Para Linux/Mac usar directamente el script Python
- El servidor se ejecuta en modo desarrollo (debug=True)
- Para producción, considerar usar un servidor WSGI como Gunicorn
- El servidor está configurado para ser accesible desde cualquier IP (0.0.0.0)

## Ejemplos de Uso Rápido

```bash
# Flujo típico
python servidor_control.py iniciar    # Inicia el servidor
python servidor_control.py web        # Abre en navegador
python servidor_control.py detener    # Detiene cuando termine
```

¡El sistema está listo para usar desde el escritorio! 🎉
