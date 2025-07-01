"""
Script para validar la plantilla completa y crear documentación
"""
import pandas as pd

def validar_plantilla():
    """Validar que la plantilla contenga todos los campos necesarios"""
    
    # Campos requeridos del modelo Empleado
    campos_empleado = {
        'TipoDocumento': 'Tipo de documento (CC, TI, CE, PP)',
        'Identificacion': 'Número de identificación',
        'Nombre': 'Nombre completo del empleado',
        'Genero': 'Género (M, F)',
        'Email': 'Correo electrónico',
        'EstadoLaboral': 'Estado laboral (Activo, Inactivo, Vacaciones)',
        'FechaIngreso': 'Fecha de ingreso (YYYY-MM-DD)',
        'FechaEnganche': 'Fecha de enganche (YYYY-MM-DD)',
        'Sueldo': 'Sueldo del empleado',
        'CodigoEmpleado': 'Código único del empleado',
        'CodigoCentroCosto': 'Código del centro de costo',
        'CentroCosto': 'Nombre del centro de costo',
        'CodigoUnidad': 'Código de la unidad',
        'NombreUnidad': 'Nombre de la unidad',
        'CodigoZona': 'Código de la zona',
        'ZonaEconomica': 'Nombre de la zona económica',
        'LineaCosto': 'Línea de costo'
    }
    
    # Campos requeridos del modelo Dotacion
    campos_dotacion = {
        'DotacionCalzado': 'Tipo de calzado asignado',
        'DotacionCamisa': 'Tipo de camisa asignada',
        'DotacionGorra': 'Tipo de gorra asignada',
        'DotacionPantalon': 'Tipo de pantalón asignado',
        'DotacionProteccion': 'Elementos de protección',
        'UniformeDosPiezas': 'Uniforme de dos piezas',
        'TallaCalzado': 'Talla de calzado (35-43)',
        'TallaPantalon': 'Talla de pantalón (26-42)',
        'TallaCamisa': 'Talla de camisa (XS-XXXL)',
        'GeneroDotacion': 'Género para dotación (M, F)'
    }
    
    try:
        # Cargar la plantilla
        df = pd.read_excel('plantilla_completa_empleados.xlsx', sheet_name='Plantilla_Empleados')
        
        print("🔍 VALIDACIÓN DE PLANTILLA COMPLETA")
        print("=" * 50)
        
        # Verificar campos de empleado
        print("\n✅ CAMPOS DE EMPLEADO:")
        faltantes_empleado = []
        for campo, descripcion in campos_empleado.items():
            if campo in df.columns:
                print(f"  ✓ {campo}: {descripcion}")
            else:
                print(f"  ❌ {campo}: {descripcion} - FALTANTE")
                faltantes_empleado.append(campo)
        
        # Verificar campos de dotación
        print("\n✅ CAMPOS DE DOTACIÓN:")
        faltantes_dotacion = []
        for campo, descripcion in campos_dotacion.items():
            if campo in df.columns:
                print(f"  ✓ {campo}: {descripcion}")
            else:
                print(f"  ❌ {campo}: {descripcion} - FALTANTE")
                faltantes_dotacion.append(campo)
        
        # Resumen
        total_campos = len(campos_empleado) + len(campos_dotacion)
        campos_presentes = len(df.columns)
        faltantes_total = len(faltantes_empleado) + len(faltantes_dotacion)
        
        print(f"\n📊 RESUMEN:")
        print(f"  • Total campos esperados: {total_campos}")
        print(f"  • Campos en plantilla: {campos_presentes}")
        print(f"  • Campos faltantes: {faltantes_total}")
        print(f"  • Registros de ejemplo: {len(df)}")
        
        if faltantes_total == 0:
            print(f"\n🎉 ¡PLANTILLA COMPLETA Y VÁLIDA!")
        else:
            print(f"\n⚠️  Plantilla incompleta. Faltan {faltantes_total} campos.")
        
        # Mostrar columnas actuales
        print(f"\n📋 COLUMNAS EN LA PLANTILLA:")
        for i, col in enumerate(df.columns, 1):
            print(f"  {i:2d}. {col}")
        
        return faltantes_total == 0
        
    except FileNotFoundError:
        print("❌ Error: No se encontró el archivo 'plantilla_completa_empleados.xlsx'")
        return False
    except Exception as e:
        print(f"❌ Error al validar plantilla: {e}")
        return False

def crear_documentacion_completa():
    """Crear documentación detallada de la plantilla"""
    
    documentacion = """
# 📋 PLANTILLA COMPLETA PARA CARGA MASIVA DE EMPLEADOS

## 🎯 Propósito
Esta plantilla permite cargar empleados de forma masiva al sistema, incluyendo tanto la información personal y laboral como los datos de dotación.

## 📁 Estructura del Archivo
El archivo Excel contiene 2 hojas:
- **Plantilla_Empleados**: Datos de ejemplo para llenar
- **Opciones_Validas**: Valores permitidos para campos con opciones

## 📊 CAMPOS DISPONIBLES (27 columnas)

### 🏷️ DATOS PERSONALES (5 campos)
| Campo | Tipo | Opciones | Requerido | Descripción |
|-------|------|----------|-----------|-------------|
| TipoDocumento | Texto | CC, TI, CE, PP | Sí | Tipo de documento de identidad |
| Identificacion | Texto | - | Sí | Número de identificación único |
| Nombre | Texto | - | Sí | Nombre completo del empleado |
| Genero | Texto | M, F | Sí | Género del empleado |
| Email | Texto | - | No | Correo electrónico corporativo |

### 💼 ESTADO LABORAL (3 campos)
| Campo | Tipo | Opciones | Requerido | Descripción |
|-------|------|----------|-----------|-------------|
| EstadoLaboral | Texto | Activo, Inactivo, Vacaciones | No | Estado actual del empleado |
| FechaIngreso | Fecha | YYYY-MM-DD | No | Fecha de ingreso a la empresa |
| FechaEnganche | Fecha | YYYY-MM-DD | No | Fecha de enganche inicial |

### 🏢 INFORMACIÓN LABORAL (2 campos)
| Campo | Tipo | Opciones | Requerido | Descripción |
|-------|------|----------|-----------|-------------|
| CodigoEmpleado | Texto | - | No | Código único interno del empleado |
| Sueldo | Número | - | No | Sueldo base del empleado |

### 🏛️ ORGANIZACIÓN (7 campos)
| Campo | Tipo | Opciones | Requerido | Descripción |
|-------|------|----------|-----------|-------------|
| CodigoCentroCosto | Texto | - | No | Código del centro de costo |
| CentroCosto | Texto | - | No | Nombre del centro de costo |
| CodigoUnidad | Texto | - | No | Código de la unidad organizacional |
| NombreUnidad | Texto | - | No | Nombre de la unidad organizacional |
| CodigoZona | Texto | - | No | Código de la zona geográfica |
| ZonaEconomica | Texto | - | No | Nombre de la zona económica |
| LineaCosto | Texto | - | No | Línea de costo asociada |

### 👔 DOTACIÓN - ELEMENTOS (6 campos)
| Campo | Tipo | Opciones | Requerido | Descripción |
|-------|------|----------|-----------|-------------|
| DotacionCalzado | Texto | Ver hoja "Opciones_Validas" | No | Tipo de calzado asignado |
| DotacionCamisa | Texto | Ver hoja "Opciones_Validas" | No | Tipo de camisa asignada |
| DotacionGorra | Texto | Ver hoja "Opciones_Validas" | No | Tipo de gorra asignada |
| DotacionPantalon | Texto | Ver hoja "Opciones_Validas" | No | Tipo de pantalón asignado |
| DotacionProteccion | Texto | TAPABOCAS EN TELA | No | Elementos de protección |
| UniformeDosPiezas | Texto | UNIFORMES CAFETERIA | No | Uniforme de dos piezas |

### 📏 DOTACIÓN - TALLAS (4 campos)
| Campo | Tipo | Opciones | Requerido | Descripción |
|-------|------|----------|-----------|-------------|
| TallaCalzado | Texto | 35, 36, 37, 38, 39, 40, 41, 42, 43 | No | Talla de calzado |
| TallaPantalon | Texto | 26, 28, 30, 32, 34, 36, 38, 40, 42 | No | Talla de pantalón |
| TallaCamisa | Texto | XS, S, M, L, XL, XXL, XXXL | No | Talla de camisa |
| GeneroDotacion | Texto | M, F | No | Género para dotación |

## 📝 INSTRUCCIONES DE USO

### 1. Preparación
1. Descargue la plantilla `plantilla_completa_empleados.xlsx`
2. Abra el archivo en Excel o Google Sheets
3. Revise la hoja "Opciones_Validas" para ver valores permitidos

### 2. Llenado de Datos
1. Use la hoja "Plantilla_Empleados"
2. Llene una fila por cada empleado
3. Use exactamente las opciones mostradas en los ejemplos
4. Deje en blanco los campos opcionales si no aplican
5. Use formato YYYY-MM-DD para fechas (ej: 2023-12-25)

### 3. Validación
- **TipoDocumento**: Solo CC, TI, CE, PP
- **Genero**: Solo M o F
- **EstadoLaboral**: Solo Activo, Inactivo, Vacaciones
- **Fechas**: Formato YYYY-MM-DD
- **Dotaciones**: Use exactamente los valores de la hoja "Opciones_Validas"

### 4. Carga
1. Guarde el archivo como .xlsx
2. Vaya al sistema web → "Carga Masiva"
3. Seleccione el archivo
4. Haga clic en "Cargar"

## ⚠️ IMPORTANTE
- La identificación debe ser única para cada empleado
- Los campos obligatorios no pueden estar vacíos
- Use exactamente las opciones mostradas (respete mayúsculas y espacios)
- Las fechas deben estar en formato YYYY-MM-DD
- Si hay errores, el sistema mostrará un mensaje detallado

## 🔧 Solución de Problemas
- **Error "Empleado ya existe"**: La identificación está duplicada
- **Error de formato de fecha**: Use YYYY-MM-DD
- **Error de dotación**: Verifique las opciones exactas en la hoja "Opciones_Validas"
- **Error de columnas**: Verifique que los nombres de columnas sean exactos
"""
    
    with open('DOCUMENTACION_PLANTILLA_COMPLETA.md', 'w', encoding='utf-8') as f:
        f.write(documentacion)
    
    print("📚 Documentación completa creada: DOCUMENTACION_PLANTILLA_COMPLETA.md")

if __name__ == "__main__":
    print("🔍 VALIDANDO PLANTILLA COMPLETA...")
    print("=" * 60)
    
    # Validar plantilla
    es_valida = validar_plantilla()
    
    if es_valida:
        print("\n📚 Creando documentación...")
        crear_documentacion_completa()
        print("\n✅ ¡PROCESO COMPLETADO!")
        print("📋 La plantilla está lista para usar")
        print("📁 Archivos generados:")
        print("  - plantilla_completa_empleados.xlsx")
        print("  - DOCUMENTACION_PLANTILLA_COMPLETA.md")
    else:
        print("\n❌ La plantilla necesita correcciones antes de usar")
