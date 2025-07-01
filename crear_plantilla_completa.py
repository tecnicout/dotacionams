"""
Script para crear plantilla Excel completa para carga masiva de empleados
Incluye TODOS los campos disponibles en el sistema
"""
import pandas as pd
from datetime import date, timedelta

# Datos de ejemplo completos con todos los campos
data = {
    # DATOS PERSONALES
    'TipoDocumento': ['CC', 'CC', 'TI', 'CC', 'CE'],
    'Identificacion': ['12345678', '87654321', '11223344', '55667788', '99887766'],
    'Nombre': ['Juan Pérez López', 'María García Rodríguez', 'Carlos Martínez Silva', 'Ana Fernández Torres', 'Luis González Ruiz'],
    'Genero': ['M', 'F', 'M', 'F', 'M'],
    'Email': ['juan.perez@empresa.com', 'maria.garcia@empresa.com', 'carlos.martinez@empresa.com', 'ana.fernandez@empresa.com', 'luis.gonzalez@empresa.com'],
    
    # ESTADO LABORAL Y FECHAS
    'EstadoLaboral': ['Activo', 'Activo', 'Activo', 'Vacaciones', 'Activo'],
    'FechaIngreso': ['2023-01-15', '2023-02-20', '2023-03-10', '2023-04-05', '2023-05-12'],
    'FechaEnganche': ['2023-01-01', '2023-02-01', '2023-03-01', '2023-04-01', '2023-05-01'],
    
    # INFORMACIÓN LABORAL
    'CodigoEmpleado': ['EMP001', 'EMP002', 'EMP003', 'EMP004', 'EMP005'],
    'Sueldo': [2500000, 1800000, 2200000, 2800000, 2300000],
    
    # CENTRO DE COSTO Y ORGANIZACIÓN
    'CodigoCentroCosto': ['CC001', 'CC002', 'CC001', 'CC003', 'CC001'],
    'CentroCosto': ['Administración', 'Producción', 'Administración', 'Ventas', 'Administración'],
    'CodigoUnidad': ['UN001', 'UN002', 'UN001', 'UN003', 'UN001'],
    'NombreUnidad': ['Oficina Central', 'Planta Norte', 'Oficina Central', 'Sucursal Sur', 'Oficina Central'],
    'CodigoZona': ['ZN001', 'ZN002', 'ZN001', 'ZN003', 'ZN001'],
    'ZonaEconomica': ['Zona Urbana', 'Zona Industrial', 'Zona Urbana', 'Zona Comercial', 'Zona Urbana'],
    'LineaCosto': ['Administrativos', 'Operarios', 'Administrativos', 'Comerciales', 'Administrativos'],
    
    # DOTACIÓN - ELEMENTOS
    'DotacionCalzado': ['ZAPATO ADMIN HOMBRE', 'BOTA SEGURIDAD DAKAR', 'ZAPATO ADMIN HOMBRE', 'ZAPATO DAMA STEFFI NEGRO', 'BOTA URBAN SEGURIDAD CAFE'],
    'DotacionCamisa': ['CAMISA MANGA LARGA ADMINISTRATIVA', 'CAMISA JEANS MANGA LARGA 6 ONZAS', 'CAMISA MANGA CORTA ADMINISTRATIVA', 'CAMISA DAMA ADMIN LOGO SONORA/INSUMOS', 'BUSO TIPO POLO ROJA'],
    'DotacionGorra': ['', 'CAPUCHON CAQUI', '', 'COFIA EN MALLA', 'GORRA VIGILANTE'],
    'DotacionPantalon': ['PANTALON DRIL CAQUI CON LOGO', 'PANTALON JEANS HOMBRE', 'PANTALON DRIL CAQUI CON LOGO', 'PANTALON JEANS DAMA', 'PANTALON DRILL VIGILANCIA'],
    'DotacionProteccion': ['TAPABOCAS EN TELA', 'TAPABOCAS EN TELA', 'TAPABOCAS EN TELA', 'TAPABOCAS EN TELA', 'TAPABOCAS EN TELA'],
    'UniformeDosPiezas': ['', '', '', 'UNIFORMES CAFETERIA', ''],
    
    # DOTACIÓN - TALLAS
    'TallaCalzado': ['42', '41', '40', '37', '43'],
    'TallaPantalon': ['32', '34', '30', '28', '36'],
    'TallaCamisa': ['L', 'XL', 'M', 'S', 'L'],
    'GeneroDotacion': ['M', 'M', 'M', 'F', 'M']
}

# Crear DataFrame
df = pd.DataFrame(data)

# Guardar como Excel
filename = 'plantilla_completa_empleados.xlsx'
df.to_excel(filename, index=False)

print(f"✅ Plantilla completa creada: {filename}")
print(f"📊 Registros de ejemplo: {len(df)}")
print(f"📋 Total columnas: {len(df.columns)}")
print("\n📝 COLUMNAS INCLUIDAS:")

print("\n🏷️  DATOS PERSONALES:")
print("  - TipoDocumento (CC, TI, CE, PP)")
print("  - Identificacion")
print("  - Nombre")
print("  - Genero (M, F)")
print("  - Email")

print("\n💼 ESTADO LABORAL:")
print("  - EstadoLaboral (Activo, Inactivo, Vacaciones)")
print("  - FechaIngreso (YYYY-MM-DD)")
print("  - FechaEnganche (YYYY-MM-DD)")

print("\n🏢 INFORMACIÓN LABORAL:")
print("  - CodigoEmpleado")
print("  - Sueldo")

print("\n🏛️  ORGANIZACIÓN:")
print("  - CodigoCentroCosto")
print("  - CentroCosto")
print("  - CodigoUnidad")
print("  - NombreUnidad") 
print("  - CodigoZona")
print("  - ZonaEconomica")
print("  - LineaCosto")

print("\n👔 DOTACIÓN - ELEMENTOS:")
print("  - DotacionCalzado")
print("  - DotacionCamisa")
print("  - DotacionGorra")
print("  - DotacionPantalon")
print("  - DotacionProteccion")
print("  - UniformeDosPiezas")

print("\n📏 DOTACIÓN - TALLAS:")
print("  - TallaCalzado (35-43)")
print("  - TallaPantalon (26-42)")
print("  - TallaCamisa (XS-XXXL)")
print("  - GeneroDotacion (M, F)")

print("\n💡 INSTRUCCIONES:")
print("1. Llene cada fila con los datos de un empleado")
print("2. Use las opciones exactas mostradas en los ejemplos")
print("3. Las fechas deben estar en formato YYYY-MM-DD")
print("4. Los campos vacíos pueden dejarse en blanco")
print("5. Guarde el archivo como .xlsx antes de cargar")

# Crear también una hoja con las opciones válidas
opciones_data = {
    'TipoDocumento_Opciones': ['CC', 'TI', 'CE', 'PP', '', ''],
    'Genero_Opciones': ['M', 'F', '', '', '', ''],
    'EstadoLaboral_Opciones': ['Activo', 'Inactivo', 'Vacaciones', '', '', ''],
    'DotacionCalzado_Opciones': [
        'BALETA ADMIN. DAMA',
        'BATA BLANCA MANGA LARGA',
        'BATA DESECHABLE',
        'BOTA BLANCA CUERO SAFETY',
        'BOTA DAMA SEGURIDAD CAFE',
        'BOTA MONZA SEGURIDAD NEGRA'
    ],
    'DotacionCamisa_Opciones': [
        'CAMISA DAMA ADMIN LOGO SONORA/INSUMOS',
        'CAMISA JEANS MANGA LARGA 6 ONZAS',
        'CAMISA MANGA CORTA ADMINISTRATIVA',
        'CAMISA MANGA LARGA CUELLO EN V DRIL CAQUI',
        'CAMISA MANGA LARGA CUELLO V BLANCA',
        'CAMISA MANGA LARGA ADMINISTRATIVA'
    ],
    'TallaCamisa_Opciones': ['XS', 'S', 'M', 'L', 'XL', 'XXL']
}

# Completar las listas para que tengan la misma longitud
max_len = max(len(v) for v in opciones_data.values())
for key in opciones_data:
    while len(opciones_data[key]) < max_len:
        opciones_data[key].append('')

df_opciones = pd.DataFrame(opciones_data)

# Crear archivo Excel con múltiples hojas
with pd.ExcelWriter(filename, engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Plantilla_Empleados', index=False)
    df_opciones.to_excel(writer, sheet_name='Opciones_Validas', index=False)

print(f"\n📊 Archivo creado con 2 hojas:")
print("  - Plantilla_Empleados: Datos de ejemplo")
print("  - Opciones_Validas: Valores permitidos")
