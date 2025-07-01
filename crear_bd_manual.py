#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para forzar recreación de la tabla empleados
"""

import os
import sqlite3

# Eliminar base de datos existente
if os.path.exists('dotacion.db'):
    os.remove('dotacion.db')
    print("✅ Base de datos eliminada")

# Crear la tabla manualmente con todas las columnas
conn = sqlite3.connect('dotacion.db')
cursor = conn.cursor()

# Crear tabla empleados con todas las columnas
create_empleados_sql = """
CREATE TABLE empleados (
    id INTEGER PRIMARY KEY,
    tipo_documento VARCHAR(20),
    identificacion VARCHAR(30) UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    genero VARCHAR(20),
    email VARCHAR(100),
    estado_laboral VARCHAR(30),
    fecha_ingreso DATE,
    fecha_enganche DATE,
    sueldo DECIMAL(12,2),
    codigo_empleado VARCHAR(30),
    tipo_contrato VARCHAR(50),
    cargo VARCHAR(100),
    area_trabajo VARCHAR(100),
    codigo_centro_costo VARCHAR(30),
    centro_costo VARCHAR(100),
    codigo_unidad VARCHAR(30),
    nombre_unidad VARCHAR(100),
    codigo_zona VARCHAR(30),
    zona_economica VARCHAR(100),
    linea_costo VARCHAR(100),
    dotacion_calzado VARCHAR(10),
    dotacion_camisa VARCHAR(10),
    dotacion_gorra VARCHAR(10),
    dotacion_pantalon VARCHAR(10),
    dotacion_proteccion VARCHAR(10),
    dotacion_buso VARCHAR(10),
    uniforme_dos_piezas VARCHAR(10),
    genero_dotacion VARCHAR(10),
    talla_calzado VARCHAR(10),
    talla_pantalon VARCHAR(10),
    talla_camisa VARCHAR(10),
    talla_buso VARCHAR(10),
    observaciones_dotacion VARCHAR(500)
);
"""

cursor.execute(create_empleados_sql)

# Crear tabla dotaciones
create_dotaciones_sql = """
CREATE TABLE dotaciones (
    id INTEGER PRIMARY KEY,
    empleado_id INTEGER,
    dotacion_calzado VARCHAR(100),
    dotacion_camisa VARCHAR(100),
    dotacion_gorra VARCHAR(100),
    dotacion_pantalon VARCHAR(100),
    dotacion_proteccion VARCHAR(100),
    uniforme_dos_piezas VARCHAR(100),
    talla_calzado VARCHAR(10),
    talla_pantalon VARCHAR(10),
    talla_camisa VARCHAR(10),
    genero_dotacion VARCHAR(10),
    FOREIGN KEY (empleado_id) REFERENCES empleados (id)
);
"""

cursor.execute(create_dotaciones_sql)

conn.commit()

# Verificar las tablas creadas
cursor.execute("PRAGMA table_info(empleados)")
columns = cursor.fetchall()

print(f"✅ Tabla empleados creada manualmente con {len(columns)} columnas")
print("📋 Columnas creadas:")
for i, col in enumerate(columns, 1):
    print(f"  {i:2d}. {col[1]:<25} {col[2]}")

# Verificar columnas críticas
column_names = [col[1] for col in columns]
critical_columns = ['tipo_contrato', 'cargo', 'area_trabajo', 'centro_costo']

print("\n🔍 Verificando columnas críticas:")
for col in critical_columns:
    if col in column_names:
        print(f"  ✅ {col} - EXISTE")
    else:
        print(f"  ❌ {col} - NO EXISTE")

conn.close()
print("\n🎉 Base de datos creada manualmente con éxito")
