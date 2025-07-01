"""
Verificación simple de la plantilla completa
"""
import pandas as pd

def verificar_plantilla():
    try:
        # Leer plantilla
        df = pd.read_excel('plantilla_completa_empleados.xlsx', sheet_name='Plantilla_Empleados')
        
        print("VERIFICACION FINAL DE LA PLANTILLA")
        print("=" * 50)
        print(f"Total de columnas: {len(df.columns)}")
        print(f"Total de ejemplos: {len(df)}")
        
        # Campos esperados
        campos_esperados = [
            'TipoDocumento', 'Identificacion', 'Nombre', 'Genero', 'Email', 'EstadoLaboral',
            'FechaIngreso', 'FechaEnganche', 'CodigoEmpleado', 'Sueldo',
            'CodigoCentroCosto', 'CentroCosto', 'CodigoUnidad', 'NombreUnidad',
            'CodigoZona', 'ZonaEconomica', 'LineaCosto',
            'DotacionCalzado', 'DotacionCamisa', 'DotacionGorra', 'DotacionPantalon',
            'DotacionProteccion', 'UniformeDosPiezas', 'TallaCalzado', 'TallaPantalon',
            'TallaCamisa', 'GeneroDotacion'
        ]
        
        print("\nVerificando campos:")
        faltantes = []
        for campo in campos_esperados:
            if campo in df.columns:
                print(f"  OK: {campo}")
            else:
                print(f"  FALTA: {campo}")
                faltantes.append(campo)
        
        if not faltantes:
            print("\nRESULTADO: PLANTILLA COMPLETA - TODOS LOS CAMPOS PRESENTES")
            print("La plantilla esta lista para carga masiva")
            return True
        else:
            print(f"\nRESULTADO: FALTAN {len(faltantes)} CAMPOS")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    verificar_plantilla()
