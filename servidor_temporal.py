"""
Script temporal para iniciar la aplicación Flask
"""
import os
import sys

# Asegurar que no busque el entorno virtual
if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
    # Ya estamos en un entorno virtual
    pass
else:
    # No estamos en un entorno virtual, usar instalación global
    pass

from app import app

if __name__ == '__main__':
    print("🚀 Iniciando servidor Flask...")
    app.run(host='0.0.0.0', port=5000, debug=True)
