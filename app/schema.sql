# Configuración de la base de datos MySQL para dotación

CREATE DATABASE IF NOT EXISTS dotacion_db;
USE dotacion_db;

-- Tabla de empleados
CREATE TABLE IF NOT EXISTS empleados (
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
);

-- Tabla de dotaciones
CREATE TABLE IF NOT EXISTS dotaciones (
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
);

-- Tablas para listas desplegables y datos iniciales
CREATE TABLE IF NOT EXISTS tallas_calzado (
    id INT AUTO_INCREMENT PRIMARY KEY,
    talla VARCHAR(10) UNIQUE
);
INSERT IGNORE INTO tallas_calzado (talla) VALUES ('35'),('36'),('37'),('38'),('39'),('40'),('41'),('42'),('43');

CREATE TABLE IF NOT EXISTS tallas_pantalon (
    id INT AUTO_INCREMENT PRIMARY KEY,
    talla VARCHAR(10) UNIQUE
);
INSERT IGNORE INTO tallas_pantalon (talla) VALUES ('26'),('28'),('30'),('32'),('34'),('36'),('38'),('40'),('42');

CREATE TABLE IF NOT EXISTS tallas_camisa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    talla VARCHAR(10) UNIQUE
);
INSERT IGNORE INTO tallas_camisa (talla) VALUES ('XS'),('S'),('M'),('L'),('XL'),('XXL'),('XXXL');

CREATE TABLE IF NOT EXISTS generos_dotacion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    genero VARCHAR(10) UNIQUE
);
INSERT IGNORE INTO generos_dotacion (genero) VALUES ('M'),('F');

-- Tablas para tipos de dotación (puedes expandir según tus necesidades)
CREATE TABLE IF NOT EXISTS tipos_dotacion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) UNIQUE
);
INSERT IGNORE INTO tipos_dotacion (nombre) VALUES
('calzado'),('camisa/camiseta/camibuso'),('uniformes'),('protecciones'),('gorra'),('pantalon'),('proteccion'),('uniforme dos piezas');

-- Puedes agregar más tablas para otras listas desplegables si lo requieres
