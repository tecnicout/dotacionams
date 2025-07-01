#!/usr/bin/env python3
"""
Script para limpiar completamente la base de datos del sistema de dotación
"""

import os
import sys
import sqlite3
from datetime import datetime

def limpiar_base_datos():
    """Limpia completamente la base de datos"""
    
    db_path = "dotacion.db"
    
    print("🧹 LIMPIEZA DE BASE DE DATOS")
    print("=" * 40)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Base de datos: {db_path}")
    print("=" * 40)
    
    if not os.path.exists(db_path):
        print("❌ La base de datos no existe")
        return False
    
    try:
        # Mostrar estado actual
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Contar registros actuales
        cursor.execute("SELECT COUNT(*) FROM empleados")
        empleados_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM dotaciones")
        dotaciones_count = cursor.fetchone()[0]
        
        print(f"📊 Estado actual:")
        print(f"  Empleados: {empleados_count}")
        print(f"  Dotaciones: {dotaciones_count}")
        
        if empleados_count == 0 and dotaciones_count == 0:
            print("✅ La base de datos ya está limpia")
            conn.close()
            return True
        
        print(f"\n🗑️ Eliminando {empleados_count + dotaciones_count} registros...")
        
        # Eliminar todos los registros
        cursor.execute("DELETE FROM dotaciones")
        dotaciones_eliminadas = cursor.rowcount
        
        cursor.execute("DELETE FROM empleados")
        empleados_eliminados = cursor.rowcount
        
        # Resetear secuencias de ID
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='empleados'")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='dotaciones'")
        
        conn.commit()
        
        # Verificar limpieza
        cursor.execute("SELECT COUNT(*) FROM empleados")
        empleados_restantes = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM dotaciones")
        dotaciones_restantes = cursor.fetchone()[0]
        
        conn.close()
        
        print(f"✅ Eliminados:")
        print(f"  Empleados: {empleados_eliminados}")
        print(f"  Dotaciones: {dotaciones_eliminadas}")
        print(f"  IDs reiniciados: Sí")
        
        print(f"\n📊 Estado final:")
        print(f"  Empleados: {empleados_restantes}")
        print(f"  Dotaciones: {dotaciones_restantes}")
        
        if empleados_restantes == 0 and dotaciones_restantes == 0:
            print("\n🎉 BASE DE DATOS LIMPIADA EXITOSAMENTE")
            return True
        else:
            print("\n❌ Error: No se pudo limpiar completamente")
            return False
            
    except Exception as e:
        print(f"❌ Error durante la limpieza: {str(e)}")
        return False

def confirmar_limpieza():
    """Pide confirmación antes de limpiar"""
    print("⚠️ ADVERTENCIA: Esta acción eliminará TODOS los datos")
    print("   - Todos los empleados registrados")
    print("   - Todas las dotaciones asignadas")
    print("   - Esta acción NO se puede deshacer")
    print()
    
    respuesta = input("¿Está seguro de que desea continuar? (escriba 'SI' para confirmar): ")
    
    if respuesta.upper() == 'SI':
        return True
    else:
        print("❌ Operación cancelada")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--force":
        # Modo forzado sin confirmación
        exito = limpiar_base_datos()
    else:
        # Modo normal con confirmación
        if confirmar_limpieza():
            exito = limpiar_base_datos()
        else:
            exito = False
    
    if exito:
        print("\n✅ PROCESO COMPLETADO EXITOSAMENTE")
        exit(0)
    else:
        print("\n❌ PROCESO FALLÓ O FUE CANCELADO")
        exit(1)
