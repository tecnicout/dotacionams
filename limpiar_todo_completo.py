#!/usr/bin/env python3
"""
Script para eliminar ABSOLUTAMENTE TODOS los registros de TODAS las tablas
"""

import os
import sys
import sqlite3
from datetime import datetime

def limpiar_todo_completamente():
    """Elimina TODOS los registros de TODAS las tablas"""
    
    db_path = "dotacion.db"
    
    print("🧹 LIMPIEZA TOTAL Y ABSOLUTA DE BASE DE DATOS")
    print("=" * 50)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Base de datos: {db_path}")
    print("=" * 50)
    
    if not os.path.exists(db_path):
        print("❌ La base de datos no existe")
        return False
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Obtener todas las tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name != 'sqlite_sequence'")
        tables = cursor.fetchall()
        
        print(f"📊 Estado antes de la limpieza:")
        total_before = 0
        for table in tables:
            table_name = table[0]
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            total_before += count
            if count > 0:
                print(f"  {table_name}: {count} registros")
        
        print(f"  TOTAL: {total_before} registros")
        
        if total_before == 0:
            print("✅ No hay datos para eliminar")
            conn.close()
            return True
        
        print(f"\n🗑️ ELIMINANDO TODOS LOS DATOS...")
        
        # Deshabilitar foreign keys temporalmente
        cursor.execute("PRAGMA foreign_keys = OFF")
        
        total_deleted = 0
        for table in tables:
            table_name = table[0]
            try:
                cursor.execute(f"DELETE FROM {table_name}")
                deleted = cursor.rowcount
                total_deleted += deleted
                if deleted > 0:
                    print(f"  ✅ {table_name}: {deleted} registros eliminados")
            except Exception as e:
                print(f"  ❌ {table_name}: Error - {e}")
        
        # Limpiar completamente sqlite_sequence
        cursor.execute("DELETE FROM sqlite_sequence")
        
        # Re-habilitar foreign keys
        cursor.execute("PRAGMA foreign_keys = ON")
        
        conn.commit()
        
        # Verificar limpieza
        print(f"\n📊 Verificando limpieza:")
        total_after = 0
        for table in tables:
            table_name = table[0]
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            total_after += count
            if count > 0:
                print(f"  ❌ {table_name}: {count} registros restantes")
        
        cursor.execute("SELECT COUNT(*) FROM sqlite_sequence")
        sequence_count = cursor.fetchone()[0]
        
        conn.close()
        
        print(f"\n📈 RESULTADO:")
        print(f"  Registros eliminados: {total_deleted}")
        print(f"  Registros restantes: {total_after}")
        print(f"  Secuencias de ID: {sequence_count}")
        
        if total_after == 0 and sequence_count == 0:
            print("\n🎉 BASE DE DATOS COMPLETAMENTE VACÍA")
            print("⚠️ NOTA: Será necesario recargar datos de configuración básica")
            return True
        else:
            print(f"\n⚠️ Aún quedan {total_after} registros")
            return False
            
    except Exception as e:
        print(f"❌ Error durante la limpieza total: {str(e)}")
        return False

def confirmar_limpieza_total():
    """Pide confirmación antes de limpiar TODO"""
    print("🚨 ADVERTENCIA CRÍTICA: Esta acción eliminará ABSOLUTAMENTE TODO")
    print("   - TODOS los empleados registrados")
    print("   - TODAS las dotaciones asignadas")
    print("   - TODAS las tallas de calzado, pantalón y camisa")
    print("   - TODOS los géneros y tipos de dotación")
    print("   - TODOS los datos de configuración")
    print("   - Esta acción NO se puede deshacer")
    print("   - Será necesario reconfigurar el sistema desde cero")
    print()
    
    respuesta = input("¿Está ABSOLUTAMENTE seguro? (escriba 'ELIMINAR TODO' para confirmar): ")
    
    if respuesta.upper() == 'ELIMINAR TODO':
        return True
    else:
        print("❌ Operación cancelada")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--force-all":
        # Modo forzado sin confirmación
        exito = limpiar_todo_completamente()
    else:
        # Modo normal con confirmación
        if confirmar_limpieza_total():
            exito = limpiar_todo_completamente()
        else:
            exito = False
    
    if exito:
        print("\n✅ LIMPIEZA TOTAL COMPLETADA")
        print("💡 Para usar el sistema nuevamente:")
        print("   1. python setup_db.py  (reconfigurar estructura)")
        print("   2. python add_sample_data.py  (agregar datos de prueba)")
        exit(0)
    else:
        print("\n❌ PROCESO FALLÓ O FUE CANCELADO")
        exit(1)
