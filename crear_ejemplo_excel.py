"""
Script para crear archivo Excel de ejemplo para carga masiva
"""
import pandas as pd

# Datos de ejemplo
data = {
    'TipoDocumento': ['CC', 'CC', 'TI', 'CC', 'CE'],
    'Identificacion': ['12345678', '87654321', '11223344', '55667788', '99887766'],
    'Nombre': ['Juan Pérez López', 'María García Rodríguez', 'Carlos Martínez Silva', 'Ana Fernández Torres', 'Luis González Ruiz'],
    'Genero': ['M', 'F', 'M', 'F', 'M'],
    'Email': ['juan.perez@empresa.com', 'maria.garcia@empresa.com', 'carlos.martinez@empresa.com', 'ana.fernandez@empresa.com', 'luis.gonzalez@empresa.com'],
    'EstadoLaboral': ['Activo', 'Activo', 'Activo', 'Vacaciones', 'Activo'],
    'Codigo Empleado': ['EMP001', 'EMP002', 'EMP003', 'EMP004', 'EMP005'],
    'CodigoCentroCosto': ['CC001', 'CC002', 'CC001', 'CC003', 'CC001'],
    'CentroCosto': ['Administración', 'Producción', 'Administración', 'Ventas', 'Administración'],
    'CodigoUnidad': ['UN001', 'UN002', 'UN001', 'UN003', 'UN001'],
    'NombreUnidad': ['Oficina Central', 'Planta Norte', 'Oficina Central', 'Sucursal Sur', 'Oficina Central'],
    'CodigoZona': ['ZN001', 'ZN002', 'ZN001', 'ZN003', 'ZN001'],
    'ZonaEconomica': ['Zona Urbana', 'Zona Industrial', 'Zona Urbana', 'Zona Comercial', 'Zona Urbana'],
    'LineaCosto': ['Administrativos', 'Operarios', 'Administrativos', 'Comerciales', 'Administrativos'],
    'Sueldo': [2500000, 1800000, 2200000, 2800000, 2300000]
}

# Crear DataFrame
df = pd.DataFrame(data)

# Guardar como Excel
filename = 'ejemplo_empleados.xlsx'
df.to_excel(filename, index=False)
print(f"✓ Archivo de ejemplo creado: {filename}")
print(f"Registros: {len(df)}")
print("\nColumnas incluidas:")
for col in df.columns:
    print(f"  - {col}")
