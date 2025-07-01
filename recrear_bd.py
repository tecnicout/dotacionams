"""
Script para recrear completamente la base de datos con nuevos campos
"""
import sqlite3
import os

def create_database():
    # Eliminar la base de datos existente si existe
    if os.path.exists('dotacion.db'):
        os.remove('dotacion.db')
        print("Base de datos anterior eliminada")
    
    # Crear nueva base de datos
    conn = sqlite3.connect('dotacion.db')
    cursor = conn.cursor()
    
    print("Creando tabla empleados con todos los campos...")
    
    # Crear tabla empleados con todos los campos
    cursor.execute('''
    CREATE TABLE empleados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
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
    )
    ''')
    
    print("Creando tabla dotaciones...")
    
    # Crear tabla dotaciones
    cursor.execute('''
    CREATE TABLE dotaciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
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
    )
    ''')
    
    conn.commit()
    
    # Verificar las tablas creadas
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Tablas creadas: {[t[0] for t in tables]}")
    
    # Verificar columnas de empleados
    cursor.execute("PRAGMA table_info(empleados)")
    columns = cursor.fetchall()
    print(f"Columnas en empleados: {[col[1] for col in columns]}")
    
    conn.close()
    print("✅ Base de datos creada exitosamente con todos los campos")

if __name__ == "__main__":
    create_database()
