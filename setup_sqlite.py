"""
Script alternativo usando SQLite para pruebas rápidas
Ejecutar con: python setup_sqlite.py
"""
import sqlite3
import os

def setup_sqlite_database():
    db_path = "dotacion.db"
    
    # Eliminar base de datos existente si existe
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"Base de datos anterior eliminada: {db_path}")
    
    # Crear nueva conexión
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Creando base de datos SQLite...")
    
    # Crear tablas
    tables = [
        """CREATE TABLE empleados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_documento TEXT,
            identificacion TEXT UNIQUE,
            nombre TEXT NOT NULL,
            genero TEXT,
            email TEXT,
            estado_laboral TEXT,
            fecha_ingreso DATE,
            fecha_enganche DATE,
            sueldo REAL,
            codigo_empleado TEXT,
            codigo_centro_costo TEXT,
            centro_costo TEXT,
            codigo_unidad TEXT,
            nombre_unidad TEXT,
            codigo_zona TEXT,
            zona_economica TEXT,
            linea_costo TEXT
        )""",
        """CREATE TABLE dotaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            empleado_id INTEGER,
            dotacion_calzado TEXT,
            dotacion_camisa TEXT,
            dotacion_gorra TEXT,
            dotacion_pantalon TEXT,
            dotacion_proteccion TEXT,
            uniforme_dos_piezas TEXT,
            talla_calzado TEXT,
            talla_pantalon TEXT,
            talla_camisa TEXT,
            genero_dotacion TEXT,
            FOREIGN KEY (empleado_id) REFERENCES empleados(id) ON DELETE CASCADE
        )""",
        """CREATE TABLE tallas_calzado (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            talla TEXT UNIQUE
        )""",
        """CREATE TABLE tallas_pantalon (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            talla TEXT UNIQUE
        )""",
        """CREATE TABLE tallas_camisa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            talla TEXT UNIQUE
        )""",
        """CREATE TABLE generos_dotacion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            genero TEXT UNIQUE
        )""",
        """CREATE TABLE tipos_dotacion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE
        )"""
    ]
    
    # Ejecutar creación de tablas
    for i, table_sql in enumerate(tables):
        try:
            cursor.execute(table_sql)
            print(f"✓ Tabla {i+1} creada correctamente")
        except Exception as e:
            print(f"✗ Error creando tabla {i+1}: {e}")
    
    # Insertar datos iniciales
    initial_data = [
        "INSERT OR IGNORE INTO tallas_calzado (talla) VALUES ('35'),('36'),('37'),('38'),('39'),('40'),('41'),('42'),('43')",
        "INSERT OR IGNORE INTO tallas_pantalon (talla) VALUES ('26'),('28'),('30'),('32'),('34'),('36'),('38'),('40'),('42')",
        "INSERT OR IGNORE INTO tallas_camisa (talla) VALUES ('XS'),('S'),('M'),('L'),('XL'),('XXL'),('XXXL')",
        "INSERT OR IGNORE INTO generos_dotacion (genero) VALUES ('M'),('F')",
        """INSERT OR IGNORE INTO tipos_dotacion (nombre) VALUES 
        ('calzado'),('camisa/camiseta/camibuso'),('uniformes'),('protecciones'),('gorra'),('pantalon'),('proteccion'),('uniforme dos piezas')"""
    ]
    
    for i, data_sql in enumerate(initial_data):
        try:
            cursor.execute(data_sql)
            print(f"✓ Datos iniciales {i+1} insertados correctamente")
        except Exception as e:
            print(f"✗ Error insertando datos {i+1}: {e}")
    
    # Confirmar cambios
    conn.commit()
    
    # Verificar tablas
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    print(f"\n✓ Base de datos SQLite creada: {db_path}")
    print(f"Tablas creadas: {len(tables)}")
    for table in tables:
        print(f"  - {table[0]}")
    
    conn.close()

if __name__ == "__main__":
    setup_sqlite_database()
