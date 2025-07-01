"""
Script para configurar la base de datos MySQL
Ejecutar con: python setup_db.py
"""
import pymysql
import os

# Configuración de la base de datos
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Cambia esto por tu contraseña de MySQL
    'charset': 'utf8mb4'
}

# SQL para crear la base de datos y tablas
SQL_COMMANDS = [
    "CREATE DATABASE IF NOT EXISTS dotacion_db",
    "USE dotacion_db",
    """CREATE TABLE IF NOT EXISTS empleados (
        id INT AUTO_INCREMENT PRIMARY KEY,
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
        codigo_centro_costo VARCHAR(30),
        centro_costo VARCHAR(100),
        codigo_unidad VARCHAR(30),
        nombre_unidad VARCHAR(100),
        codigo_zona VARCHAR(30),
        zona_economica VARCHAR(100),
        linea_costo VARCHAR(100)
    )""",
    """CREATE TABLE IF NOT EXISTS dotaciones (
        id INT AUTO_INCREMENT PRIMARY KEY,
        empleado_id INT,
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
        FOREIGN KEY (empleado_id) REFERENCES empleados(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS tallas_calzado (
        id INT AUTO_INCREMENT PRIMARY KEY,
        talla VARCHAR(10) UNIQUE
    )""",
    "INSERT IGNORE INTO tallas_calzado (talla) VALUES ('35'),('36'),('37'),('38'),('39'),('40'),('41'),('42'),('43')",
    """CREATE TABLE IF NOT EXISTS tallas_pantalon (
        id INT AUTO_INCREMENT PRIMARY KEY,
        talla VARCHAR(10) UNIQUE
    )""",
    "INSERT IGNORE INTO tallas_pantalon (talla) VALUES ('26'),('28'),('30'),('32'),('34'),('36'),('38'),('40'),('42')",
    """CREATE TABLE IF NOT EXISTS tallas_camisa (
        id INT AUTO_INCREMENT PRIMARY KEY,
        talla VARCHAR(10) UNIQUE
    )""",
    "INSERT IGNORE INTO tallas_camisa (talla) VALUES ('XS'),('S'),('M'),('L'),('XL'),('XXL'),('XXXL')",
    """CREATE TABLE IF NOT EXISTS generos_dotacion (
        id INT AUTO_INCREMENT PRIMARY KEY,
        genero VARCHAR(10) UNIQUE
    )""",
    "INSERT IGNORE INTO generos_dotacion (genero) VALUES ('M'),('F')",
    """CREATE TABLE IF NOT EXISTS tipos_dotacion (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(100) UNIQUE
    )""",
    """INSERT IGNORE INTO tipos_dotacion (nombre) VALUES
    ('calzado'),('camisa/camiseta/camibuso'),('uniformes'),('protecciones'),('gorra'),('pantalon'),('proteccion'),('uniforme dos piezas')"""
]

def setup_database():
    try:
        # Conectar a MySQL (sin seleccionar base de datos específica)
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("Conectado a MySQL correctamente")
        
        # Ejecutar cada comando SQL
        for i, command in enumerate(SQL_COMMANDS):
            try:
                cursor.execute(command)
                print(f"✓ Comando {i+1} ejecutado correctamente")
            except Exception as e:
                print(f"✗ Error en comando {i+1}: {e}")
        
        # Confirmar cambios
        connection.commit()
        print("\n✓ Base de datos configurada correctamente")
        
        # Verificar tablas creadas
        cursor.execute("USE dotacion_db")
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"\nTablas creadas: {len(tables)}")
        for table in tables:
            print(f"  - {table[0]}")
            
    except Exception as e:
        print(f"✗ Error de conexión: {e}")
        print("\nVerifica que:")
        print("1. MySQL esté ejecutándose")
        print("2. Las credenciales sean correctas")
        print("3. Tengas permisos para crear bases de datos")
    
    finally:
        if 'connection' in locals():
            connection.close()

if __name__ == "__main__":
    print("=== Configuración de Base de Datos ===")
    print("Configurando base de datos 'dotacion_db'...")
    
    # Pedir contraseña si no está configurada
    if not DB_CONFIG['password']:
        import getpass
        DB_CONFIG['password'] = getpass.getpass("Ingresa la contraseña de MySQL root: ")
    
    setup_database()
