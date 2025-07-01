from flask import render_template, request, redirect, url_for, flash
from . import app, db
from .models import Empleado, Dotacion
from .forms import EmpleadoForm, CargaMasivaForm
import pandas as pd
from sqlalchemy.exc import IntegrityError

@app.route('/')
def index():
    empleados = Empleado.query.all()
    return render_template('index.html', empleados=empleados)

@app.route('/nuevo', methods=['GET', 'POST'])
def nuevo_empleado():
    form = EmpleadoForm()
    if form.validate_on_submit():
        empleado = Empleado(
            tipo_documento=form.tipo_documento.data,
            identificacion=form.identificacion.data,
            nombre=form.nombre.data,
            genero=form.genero.data,
            email=form.email.data,
            estado_laboral=form.estado_laboral.data,
            fecha_ingreso=form.fecha_ingreso.data,
            fecha_enganche=form.fecha_enganche.data,
            sueldo=form.sueldo.data,
            codigo_empleado=form.codigo_empleado.data,
            codigo_centro_costo=form.codigo_centro_costo.data,
            centro_costo=form.centro_costo.data,
            codigo_unidad=form.codigo_unidad.data,
            nombre_unidad=form.nombre_unidad.data,
            codigo_zona=form.codigo_zona.data,
            zona_economica=form.zona_economica.data,
            linea_costo=form.linea_costo.data
        )
        db.session.add(empleado)
        try:
            db.session.commit()
            # Crear dotación asociada si hay datos
            if any([form.dotacion_calzado.data, form.dotacion_camisa.data, form.talla_calzado.data]):
                dotacion = Dotacion(
                    empleado_id=empleado.id,
                    dotacion_calzado=form.dotacion_calzado.data,
                    dotacion_camisa=form.dotacion_camisa.data,
                    dotacion_gorra=form.dotacion_gorra.data,
                    dotacion_pantalon=form.dotacion_pantalon.data,
                    dotacion_proteccion=form.dotacion_proteccion.data,
                    uniforme_dos_piezas=form.uniforme_dos_piezas.data,
                    talla_calzado=form.talla_calzado.data,
                    talla_pantalon=form.talla_pantalon.data,
                    talla_camisa=form.talla_camisa.data,
                    genero_dotacion=form.genero_dotacion.data
                )
                db.session.add(dotacion)
                db.session.commit()
            flash('Empleado guardado correctamente', 'success')
        except IntegrityError:
            db.session.rollback()
            flash('Error: identificación duplicada', 'danger')
        return redirect(url_for('index'))
    return render_template('nuevo_empleado.html', form=form)

@app.route('/carga_masiva', methods=['GET', 'POST'])
def carga_masiva():
    form = CargaMasivaForm()
    if form.validate_on_submit():
        archivo = form.archivo.data
        try:
            df = pd.read_excel(archivo)
            registros_procesados = 0
            
            for _, row in df.iterrows():
                empleado = Empleado(
                    tipo_documento=row.get('TipoDocumento'),
                    identificacion=str(row.get('Identificacion', '')),
                    nombre=row.get('Nombre', ''),
                    genero=row.get('Genero'),
                    email=row.get('Email'),
                    estado_laboral=row.get('EstadoLaboral'),
                    codigo_empleado=row.get('Codigo Empleado'),
                    codigo_centro_costo=row.get('CodigoCentroCosto'),
                    centro_costo=row.get('CentroCosto'),
                    codigo_unidad=row.get('CodigoUnidad'),
                    nombre_unidad=row.get('NombreUnidad'),
                    codigo_zona=row.get('CodigoZona'),
                    zona_economica=row.get('ZonaEconomica'),
                    linea_costo=row.get('LineaCosto'),
                    sueldo=row.get('Sueldo')
                )
                db.session.add(empleado)
                registros_procesados += 1
            
            db.session.commit()
            flash(f'Carga masiva completada: {registros_procesados} registros procesados', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error en la carga masiva: {str(e)}', 'danger')
        
        return redirect(url_for('index'))
    
    return render_template('carga_masiva.html', form=form)

@app.route('/empleado/<int:id>')
def ver_empleado(id):
    empleado = Empleado.query.get_or_404(id)
    return render_template('empleado.html', empleado=empleado)
