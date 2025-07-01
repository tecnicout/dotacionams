#!/usr/bin/env python3
"""
Script para verificar y limpiar TODAS las bases de datos del sistema
"""

import os
import sqlite3
from datetime import datetime

def verificar_todas_las_bd():
    """Verifica todas las bases de datos encontradas"""
    
    print("🔍 VERIFICACIÓN DE TODAS LAS BASES DE DATOS")
    print("=" * 50)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("=" * 50)
    
    bases_datos = []
    
    # Base de datos principal
    if os.path.exists("dotacion.db"):
        bases_datos.append(("dotacion.db", "Principal"))
    
    # Base de datos instance
    if os.path.exists("instance/dotacion.db"):
        bases_datos.append(("instance/dotacion.db", "Instance"))
    
    total_empleados = 0
    total_dotaciones = 0
    
    for db_path, db_name in bases_datos:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) FROM empleados")
            empleados = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM dotaciones")
            dotaciones = cursor.fetchone()[0]
            
            conn.close()
            
            print(f"📊 {db_name} ({db_path}):")
            print(f"   Empleados: {empleados}")
            print(f"   Dotaciones: {dotaciones}")
            print(f"   Tamaño: {os.path.getsize(db_path):,} bytes")
            
            total_empleados += empleados
            total_dotaciones += dotaciones
            
        except Exception as e:
            print(f"❌ Error en {db_name}: {e}")
    
    print(f"\n📈 TOTAL GENERAL:")
    print(f"   Empleados: {total_empleados}")
    print(f"   Dotaciones: {total_dotaciones}")
    
    return bases_datos, total_empleados, total_dotaciones

def limpiar_todas_las_bd():
    """Limpia todas las bases de datos encontradas"""
    
    bases_datos, total_empleados, total_dotaciones = verificar_todas_las_bd()
    
    if total_empleados == 0 and total_dotaciones == 0:
        print("\n✅ Todas las bases de datos ya están limpias")
        return True
    
    print(f"\n🗑️ INICIANDO LIMPIEZA DE TODAS LAS BASES DE DATOS...")
    print("=" * 50)
    
    total_eliminados_emp = 0
    total_eliminados_dot = 0
    
    for db_path, db_name in bases_datos:
        try:
            print(f"\n🧹 Limpiando {db_name} ({db_path})...")
            
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Contar antes
            cursor.execute("SELECT COUNT(*) FROM empleados")
            emp_antes = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM dotaciones")
            dot_antes = cursor.fetchone()[0]
            
            if emp_antes == 0 and dot_antes == 0:
                print(f"   ✅ {db_name} ya está limpia")
                conn.close()
                continue
            
            # Eliminar registros
            cursor.execute("DELETE FROM dotaciones")
            dot_eliminadas = cursor.rowcount
            
            cursor.execute("DELETE FROM empleados")
            emp_eliminados = cursor.rowcount
            
            # Resetear secuencias (si existe la tabla)
            try:
                cursor.execute("DELETE FROM sqlite_sequence WHERE name='empleados'")
                cursor.execute("DELETE FROM sqlite_sequence WHERE name='dotaciones'")
            except Exception:
                # Si no existe sqlite_sequence, no es un problema
                pass
            
            conn.commit()
            
            # Verificar
            cursor.execute("SELECT COUNT(*) FROM empleados")
            emp_despues = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM dotaciones")
            dot_despues = cursor.fetchone()[0]
            
            conn.close()
            
            print(f"   ✅ {db_name} limpiada:")
            print(f"      Empleados eliminados: {emp_eliminados}")
            print(f"      Dotaciones eliminadas: {dot_eliminadas}")
            print(f"      Empleados restantes: {emp_despues}")
            print(f"      Dotaciones restantes: {dot_despues}")
            
            total_eliminados_emp += emp_eliminados
            total_eliminados_dot += dot_eliminadas
            
        except Exception as e:
            print(f"   ❌ Error limpiando {db_name}: {e}")
    
    print(f"\n🎉 LIMPIEZA COMPLETADA:")
    print(f"   Total empleados eliminados: {total_eliminados_emp}")
    print(f"   Total dotaciones eliminadas: {total_eliminados_dot}")
    print(f"   Total registros eliminados: {total_eliminados_emp + total_eliminados_dot}")
    
    return True

if __name__ == "__main__":
    print("🚨 ADVERTENCIA: Esta acción eliminará TODOS los empleados y dotaciones")
    print("   de TODAS las bases de datos del sistema")
    print("   - Esta acción NO se puede deshacer")
    print()
    
    respuesta = input("¿Está seguro de que desea continuar? (escriba 'ELIMINAR TODO' para confirmar): ")
    
    if respuesta.upper() == 'ELIMINAR TODO':
        exito = limpiar_todas_las_bd()
        if exito:
            print("\n✅ TODAS LAS BASES DE DATOS LIMPIADAS EXITOSAMENTE")
            print("💡 La página web ahora mostrará 0 empleados")
        else:
            print("\n❌ ERROR EN LA LIMPIEZA")
    else:
        print("❌ Operación cancelada")
