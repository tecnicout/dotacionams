#!/usr/bin/env python3
"""
Script para crear un archivo Excel de ejemplo con datos reales para probar la carga masiva
"""

import pandas as pd
from datetime import datetime, date
import os

def crear_excel_datos_reales():
    """Crea un archivo Excel con datos de empleados reales para probar"""
    
    # Datos de ejemplo más realistas
    empleados_data = {
        'TipoDocumento': ['CC', 'CC', 'CC', 'CC', 'TI', 'CC', 'CE', 'CC', 'CC', 'CC'],
        'Identificacion': ['12345678', '87654321', '11223344', '55667788', '99887766', 
                         '44332211', '66778899', '33221100', '77889900', '22334455'],
        'Nombre': [
            'Juan Carlos Pérez López',
            'María Elena García Rodríguez', 
            'Carlos Andrés Martínez Silva',
            'Ana Patricia López Hernández',
            'Roberto José Gómez Castro',
            'Luz Marina Vargas Ruiz',
            'Diego Fernando Morales Jiménez',
            'Sandra Milena Torres Aguilar',
            'Andrés Felipe Ramírez Soto',
            'Carmen Rosa Delgado Méndez'
        ],
        'Genero': ['M', 'F', 'M', 'F', 'M', 'F', 'M', 'F', 'M', 'F'],
        'Email': [
            'juan.perez@empresa.com',
            'maria.garcia@empresa.com',
            'carlos.martinez@empresa.com',
            'ana.lopez@empresa.com',
            'roberto.gomez@empresa.com',
            'luz.vargas@empresa.com',
            'diego.morales@empresa.com',
            'sandra.torres@empresa.com',
            'andres.ramirez@empresa.com',
            'carmen.delgado@empresa.com'
        ],
        'EstadoLaboral': ['Activo', 'Activo', 'Activo', 'Vacaciones', 'Activo', 
                         'Activo', 'Activo', 'Inactivo', 'Activo', 'Activo'],
        'Codigo Empleado': ['EMP001', 'EMP002', 'EMP003', 'EMP004', 'EMP005',
                           'EMP006', 'EMP007', 'EMP008', 'EMP009', 'EMP010'],
        'CodigoCentroCosto': ['CC001', 'CC002', 'CC001', 'CC003', 'CC002',
                             'CC001', 'CC003', 'CC002', 'CC001', 'CC003'],
        'CentroCosto': [
            'Administración Central',
            'Producción Norte',
            'Administración Central',
            'Ventas Regional',
            'Producción Norte',
            'Administración Central',
            'Ventas Regional',
            'Producción Norte',
            'Administración Central',
            'Ventas Regional'
        ],
        'CodigoUnidad': ['UN001', 'UN002', 'UN001', 'UN003', 'UN002',
                        'UN001', 'UN003', 'UN002', 'UN001', 'UN003'],
        'NombreUnidad': [
            'Gerencia General',
            'Planta Manufacturera',
            'Recursos Humanos',
            'Comercial y Ventas',
            'Control de Calidad',
            'Contabilidad',
            'Servicio al Cliente',
            'Mantenimiento',
            'Sistemas',
            'Marketing'
        ],
        'CodigoZona': ['ZN001', 'ZN002', 'ZN001', 'ZN003', 'ZN002',
                      'ZN001', 'ZN003', 'ZN002', 'ZN001', 'ZN003'],
        'ZonaEconomica': [
            'Zona Urbana Central',
            'Zona Industrial Norte',
            'Zona Urbana Central',
            'Zona Comercial Sur',
            'Zona Industrial Norte',
            'Zona Urbana Central',
            'Zona Comercial Sur',
            'Zona Industrial Norte',
            'Zona Urbana Central',
            'Zona Comercial Sur'
        ],
        'LineaCosto': [
            'Personal Administrativo',
            'Personal Operativo',
            'Personal Administrativo',
            'Personal Comercial',
            'Personal Técnico',
            'Personal Administrativo',
            'Personal Comercial',
            'Personal Técnico',
            'Personal Técnico',
            'Personal Comercial'
        ],
        'Sueldo': [3500000, 2200000, 4200000, 2800000, 2500000,
                  3200000, 2600000, 2400000, 3800000, 2900000],
        
        # Datos de dotación
        'DotacionCalzado': [
            'ZAPATO ADMIN HOMBRE',
            'ZAPATO DAMA STEFFI NEGRO',
            'ZAPATO ADMIN HOMBRE',
            'BALETA ADMIN. DAMA',
            'BOTA SEGURIDAD DAKAR',
            'ZAPATO DAMA STEFFI NEGRO',
            'ZAPATO ADMIN HOMBRE',
            'BOTA DAMA SEGURIDAD CAFE',
            'BOTA SEGURIDAD DAKAR',
            'BALETA ADMIN. DAMA'
        ],
        'DotacionCamisa': [
            'CAMISA MANGA LARGA ADMINISTRATIVA',
            'CAMISA DAMA ADMIN LOGO SONORA/INSUMOS',
            'CAMISA MANGA CORTA ADMINISTRATIVA',
            'CAMISA DAMA ADMIN LOGO SONORA/INSUMOS',
            'CAMISA JEANS MANGA LARGA 6 ONZAS',
            'CAMISA MANGA LARGA ADMINISTRATIVA',
            'CAMISA MANGA CORTA ADMINISTRATIVA',
            'CAMISETA T SHIRT BLANCA',
            'CAMISA JEANS MANGA LARGA 6 ONZAS',
            'BUSO TIPO POLO ROJA'
        ],
        'DotacionGorra': [
            '', 'GORRA VIGILANTE', '', '', 'CAPUCHON CAQUI',
            '', '', 'COFIA EN MALLA', 'CAPUCHON CAQUI', ''
        ],
        'DotacionPantalon': [
            'PANTALON DRIL CAQUI CON LOGO',
            'PANTALON JEANS DAMA',
            'PANTALON DRIL CAQUI CON LOGO',
            'PANTALON JEANS DAMA',
            'PANTALON JEANS HOMBRE',
            'PANTALON DRIL CAQUI CON LOGO',
            'PANTALON DRIL CAQUI CON LOGO',
            'PANTALON BLANCO DRIL',
            'PANTALON JEANS HOMBRE',
            'PANTALON JEANS DAMA'
        ],
        'DotacionProteccion': [
            'TAPABOCAS EN TELA', 'TAPABOCAS EN TELA', '', 'TAPABOCAS EN TELA', 'TAPABOCAS EN TELA',
            '', 'TAPABOCAS EN TELA', 'TAPABOCAS EN TELA', 'TAPABOCAS EN TELA', ''
        ],
        'UniformeDosPiezas': [
            '', '', '', '', '',
            '', '', 'UNIFORMES CAFETERIA', '', ''
        ],
        'TallaCalzado': ['42', '37', '41', '38', '43', '36', '40', '39', '42', '37'],
        'TallaPantalon': ['34', '30', '32', '28', '36', '32', '34', '30', '38', '28'],
        'TallaCamisa': ['L', 'M', 'XL', 'S', 'L', 'M', 'L', 'S', 'XL', 'M'],
        'GeneroDotacion': ['M', 'F', 'M', 'F', 'M', 'F', 'M', 'F', 'M', 'F']
    }
    
    # Crear DataFrame
    df = pd.DataFrame(empleados_data)
    
    # Nombre del archivo con fecha
    fecha_actual = datetime.now().strftime("%Y%m%d_%H%M")
    nombre_archivo = f'empleados_reales_{fecha_actual}.xlsx'
    
    # Guardar el archivo
    df.to_excel(nombre_archivo, index=False)
    
    print(f"✅ Archivo creado: {nombre_archivo}")
    print(f"📊 Registros incluidos: {len(df)} empleados")
    print(f"📋 Campos incluidos: {len(df.columns)} columnas")
    
    # Mostrar resumen
    print(f"\n📈 RESUMEN DE DATOS:")
    print(f"   - Empleados activos: {df[df['EstadoLaboral'] == 'Activo'].shape[0]}")
    print(f"   - Empleados masculinos: {df[df['Genero'] == 'M'].shape[0]}")
    print(f"   - Empleados femeninos: {df[df['Genero'] == 'F'].shape[0]}")
    print(f"   - Con dotación de calzado: {df[df['DotacionCalzado'] != ''].shape[0]}")
    print(f"   - Con dotación de camisa: {df[df['DotacionCamisa'] != ''].shape[0]}")
    
    print(f"\n🎯 PASOS SIGUIENTES:")
    print(f"   1. Abrir http://127.0.0.1:5000")
    print(f"   2. Ir a 'Carga Masiva'")
    print(f"   3. Subir el archivo: {nombre_archivo}")
    print(f"   4. Verificar la carga en el listado de empleados")
    
    return nombre_archivo

if __name__ == '__main__':
    print("📝 CREANDO ARCHIVO EXCEL CON DATOS REALES")
    print("=" * 50)
    
    archivo_creado = crear_excel_datos_reales()
    
    print(f"\n🎉 ¡Archivo listo para usar!")
    print(f"📁 Ubicación: {os.path.abspath(archivo_creado)}")
