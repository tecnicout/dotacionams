# Sistema de Dotación de Personal

## 🎯 Descripción
Sistema web para gestión de dotación de personal desarrollado con Flask, Bootstrap y SQLite. Permite capturar información de empleados, asignar dotaciones (calzado, uniforme, tallas) y realizar carga masiva desde Excel.

## 🚀 Características
- ✅ **Formulario de captura** individual de empleados
- ✅ **Carga masiva** desde archivos Excel (.xlsx)
- ✅ **Gestión de dotaciones** (calzado, camisas, pantalones, tallas, etc.)
- ✅ **Interfaz moderna** con Bootstrap y gradientes
- ✅ **Base de datos SQLite** (fácil de usar)
- ✅ **Responsive design** (móvil y desktop)
- ✅ **Segmentación** por centro de costo, unidad, zona, etc.

## 📁 Estructura del Proyecto
```
ANALISIS DOTACION/
├── app/
│   ├── __init__.py          # Configuración Flask
│   ├── models.py            # Modelos SQLAlchemy
│   ├── routes.py            # Rutas y lógica
│   ├── forms.py             # Formularios WTF
│   └── templates/           # Plantillas HTML
│       ├── base.html
│       ├── index.html
│       ├── nuevo_empleado.html
│       ├── carga_masiva.html
│       └── empleado.html
├── .env                     # Variables de entorno
├── requirements.txt         # Dependencias Python
├── run.py                   # Punto de entrada
├── dotacion.db              # Base de datos SQLite
├── ejemplo_empleados.xlsx   # Archivo de prueba
└── README.md               # Este archivo
```

## 🛠️ Instalación y Configuración

### 1. Requisitos
- Python 3.8 o superior
- pip (gestor de paquetes Python)

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Crear las tablas de la base de datos
```bash
python create_tables.py
```

### 4. Agregar datos de ejemplo (opcional)
```bash
python add_sample_data.py
```

### 5. Ejecutar la aplicación
```bash
python run.py
```

La aplicación estará disponible en: `http://127.0.0.1:5000`

## 📊 Uso del Sistema

### Pantalla Principal
- Lista todos los empleados registrados
- Botones para agregar nuevo empleado y carga masiva
- Información resumida de cada empleado

### Agregar Empleado
- Formulario completo con datos personales y laborales
- Asignación de dotaciones y tallas
- Validación de campos obligatorios

### Carga Masiva
- Subir archivo Excel (.xlsx)
- Procesa múltiples empleados de una vez
- Formato de Excel requerido con columnas específicas

### Ver Empleado
- Detalles completos del empleado
- Información de dotaciones asignadas
- Datos organizados en tarjetas

## 📋 Formato de Excel para Carga Masiva

El archivo Excel debe contener las siguientes columnas:
- `TipoDocumento` (CC, TI, CE, PP)
- `Identificacion` (número único)
- `Nombre` (nombre completo)
- `Genero` (M/F)
- `Email` (correo electrónico)
- `EstadoLaboral` (Activo, Inactivo, Vacaciones)
- `Codigo Empleado`
- `CodigoCentroCosto`
- `CentroCosto`
- `CodigoUnidad`
- `NombreUnidad`
- `CodigoZona`
- `ZonaEconomica`
- `LineaCosto`
- `Sueldo` (valor numérico)

### Ejemplo de datos:
| TipoDocumento | Identificacion | Nombre | Genero | Email | EstadoLaboral |
|---------------|----------------|---------|---------|-------|---------------|
| CC | 12345678 | Juan Pérez | M | juan@empresa.com | Activo |

## 🎨 Características del Diseño
- **Gradientes modernos** (azul-púrpura)
- **Cards con efecto cristal**
- **Animaciones hover**
- **Iconos Bootstrap Icons**
- **Navegación intuitiva**
- **Mensajes de confirmación**

## 🔧 Configuración Avanzada

### Cambiar a MySQL
1. Instalar MySQL y crear la base de datos
2. Modificar `app/__init__.py`:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://usuario:password@localhost/dotacion_db'
   ```
3. Ejecutar `python setup_db.py`

### Variables de Entorno
Crear archivo `.env`:
```
FLASK_APP=run.py
FLASK_ENV=development
DATABASE_URL=sqlite:///dotacion.db
SECRET_KEY=tu-clave-secreta
```

## 📈 Funcionalidades Adicionales Posibles
- [ ] Reportes de dotación por área
- [ ] Exportar listados a PDF/Excel
- [ ] Filtros avanzados de búsqueda
- [ ] Historial de cambios
- [ ] Notificaciones por email
- [ ] Dashboard con gráficos
- [ ] Gestión de inventario de dotaciones

## 🐛 Solución de Problemas

### Error "no such table"
```bash
python create_tables.py
```

### Error de dependencias
```bash
pip install -r requirements.txt
```

### Puerto ocupado
Cambiar puerto en `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 👥 Contribuir
1. Fork del proyecto
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## 📄 Licencia
Este proyecto es de uso libre para fines educativos y empresariales.

## 📞 Soporte
Para dudas o problemas, crear un issue en el repositorio del proyecto.

---
**Desarrollado con ❤️ usando Flask, Bootstrap y SQLAlchemy**
