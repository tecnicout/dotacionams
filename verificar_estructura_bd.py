#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para verificar la estructura de la base de datos SQLite
"""

import sqlite3
import os

def verificar_estructura_bd():
    """Verifica la estructura de la base de datos dotacion.db"""
    
    db_path = 'dotacion.db'
    
    if not os.path.exists(db_path):
        print(f"❌ La base de datos {db_path} no existe")
        return False
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Obtener información de la tabla empleados
        print("🔍 Verificando estructura de la tabla 'empleados':")
        print("=" * 60)
        
        cursor.execute("PRAGMA table_info(empleados)")
        columns = cursor.fetchall()
        
        if not columns:
            print("❌ La tabla 'empleados' no existe")
            return False
        
        print(f"📊 Tabla 'empleados' tiene {len(columns)} columnas:")
        for i, col in enumerate(columns, 1):
            cid, name, type_, not_null, default, pk = col
            print(f"  {i:2d}. {name:<25} {type_:<15} {'(PK)' if pk else ''} {'(NOT NULL)' if not_null else ''}")
        
        # Verificar si existe la columna tipo_contrato específicamente
        column_names = [col[1] for col in columns]
        
        print("\n🔍 Verificando columnas críticas:")
        critical_columns = ['tipo_contrato', 'cargo', 'area_trabajo', 'centro_costo']
        
        for col in critical_columns:
            if col in column_names:
                print(f"  ✅ {col} - EXISTE")
            else:
                print(f"  ❌ {col} - NO EXISTE")
        
        # Obtener un registro de ejemplo para verificar datos
        cursor.execute("SELECT COUNT(*) FROM empleados")
        count = cursor.fetchone()[0]
        print(f"\n📈 Total de empleados en la base de datos: {count}")
        
        if count > 0:
            cursor.execute("SELECT * FROM empleados LIMIT 1")
            sample = cursor.fetchone()
            print(f"📋 Primer registro (campos con datos):")
            for i, (col_info, value) in enumerate(zip(columns, sample)):
                if value is not None:
                    print(f"  {col_info[1]}: {value}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Error al verificar la base de datos: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Verificando estructura de la base de datos...")
    print("=" * 60)
    verificar_estructura_bd()
