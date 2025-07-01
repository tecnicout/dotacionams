#!/usr/bin/env python3
"""
Script para limpiar AMBAS bases de datos (raíz e instance)
"""

import os
import sqlite3
from datetime import datetime

def limpiar_ambas_bases_datos():
    """Limpia ambas bases de datos encontradas"""
    
    bases_datos = [
        "dotacion.db",              # BD en directorio raíz
        "instance/dotacion.db"      # BD en directorio instance
    ]
    
    print("🧹 LIMPIEZA DE AMBAS BASES DE DATOS")
    print("=" * 50)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("=" * 50)
    
    total_eliminados = 0
    
    for i, db_path in enumerate(bases_datos, 1):
        print(f"\n📁 PROCESANDO BASE DE DATOS {i}: {db_path}")
        print("-" * 40)
        
        if not os.path.exists(db_path):
            print(f"❌ No existe: {db_path}")
            continue
        
        try:
            # Información del archivo
            file_size = os.path.getsize(db_path)
            print(f"📊 Tamaño: {file_size:,} bytes ({file_size/1024:.1f} KB)")
            
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Verificar si tiene las tablas esperadas
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = cursor.fetchall()
            table_names = [table[0] for table in tables]
            
            if 'empleados' not in table_names:
                print("⚠️ No tiene tabla 'empleados', saltando...")
                conn.close()
                continue
            
            # Contar registros actuales
            cursor.execute("SELECT COUNT(*) FROM empleados")
            empleados_count = cursor.fetchone()[0]
            
            dotaciones_count = 0
            if 'dotaciones' in table_names:
                cursor.execute("SELECT COUNT(*) FROM dotaciones")
                dotaciones_count = cursor.fetchone()[0]
            
            print(f"📊 Estado actual:")
            print(f"   Empleados: {empleados_count}")
            print(f"   Dotaciones: {dotaciones_count}")
            
            if empleados_count == 0 and dotaciones_count == 0:
                print("✅ Ya está limpia")
                conn.close()
                continue
            
            print(f"🗑️ Eliminando {empleados_count + dotaciones_count} registros...")
            
            # Deshabilitar foreign keys
            cursor.execute("PRAGMA foreign_keys = OFF")
            
            # Eliminar registros
            if dotaciones_count > 0:
                cursor.execute("DELETE FROM dotaciones")
                dot_eliminadas = cursor.rowcount
                print(f"   ✅ Dotaciones eliminadas: {dot_eliminadas}")
                total_eliminados += dot_eliminadas
            
            if empleados_count > 0:
                cursor.execute("DELETE FROM empleados")
                emp_eliminados = cursor.rowcount
                print(f"   ✅ Empleados eliminados: {emp_eliminados}")
                total_eliminados += emp_eliminados
            
            # Limpiar secuencias
            cursor.execute("DELETE FROM sqlite_sequence WHERE name IN ('empleados', 'dotaciones')")
            
            # Re-habilitar foreign keys
            cursor.execute("PRAGMA foreign_keys = ON")
            
            conn.commit()
            
            # Verificar limpieza
            cursor.execute("SELECT COUNT(*) FROM empleados")
            emp_restantes = cursor.fetchone()[0]
            
            dot_restantes = 0
            if 'dotaciones' in table_names:
                cursor.execute("SELECT COUNT(*) FROM dotaciones")
                dot_restantes = cursor.fetchone()[0]
            
            conn.close()
            
            print(f"📊 Estado final:")
            print(f"   Empleados: {emp_restantes}")
            print(f"   Dotaciones: {dot_restantes}")
            
            if emp_restantes == 0 and dot_restantes == 0:
                print("✅ LIMPIEZA EXITOSA")
            else:
                print("❌ Limpieza incompleta")
                
        except Exception as e:
            print(f"❌ Error procesando {db_path}: {str(e)}")
    
    print(f"\n" + "=" * 50)
    print(f"🎉 PROCESO COMPLETADO")
    print(f"📊 Total de registros eliminados: {total_eliminados}")
    print(f"✅ Ambas bases de datos procesadas")
    
    return total_eliminados > 0

if __name__ == "__main__":
    print("⚠️ ADVERTENCIA: Se limpiarán AMBAS bases de datos")
    print("   - dotacion.db (directorio raíz)")
    print("   - instance/dotacion.db (directorio instance)")
    print()
    
    respuesta = input("¿Continuar? (escriba 'SI' para confirmar): ")
    
    if respuesta.upper() == 'SI':
        exito = limpiar_ambas_bases_datos()
        if exito:
            print("\n🎉 LIMPIEZA COMPLETADA EXITOSAMENTE")
        else:
            print("\n⚠️ No se encontraron datos para limpiar")
    else:
        print("❌ Operación cancelada")
