from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired, FileAllowed
from wtforms import StringField, SelectField, DateField, DecimalField, SubmitField
from wtforms.validators import DataRequired, Optional

class EmpleadoForm(FlaskForm):
    tipo_documento = SelectField('Tipo de Documento', 
        choices=[('CC','Cédula Ciudadanía'),('TI','Tarjeta Identidad'),('CE','Cédula Extranjería'),('PP','Pasaporte')], 
        validators=[DataRequired()])
    identificacion = StringField('Identificación', validators=[DataRequired()])
    nombre = StringField('Nombre', validators=[DataRequired()])
    genero = SelectField('Género', choices=[('M','Masculino'),('F','Femenino')], validators=[DataRequired()])
    email = StringField('Email', validators=[Optional()])
    estado_laboral = SelectField('Estado Laboral', 
        choices=[('Activo','Activo'),('Inactivo','Inactivo'),('Vacaciones','Vacaciones')], 
        validators=[Optional()])
    fecha_ingreso = DateField('Fecha Ingreso', validators=[Optional()])
    fecha_enganche = DateField('Fecha Enganche', validators=[Optional()])
    sueldo = DecimalField('Sueldo', validators=[Optional()])
    codigo_empleado = StringField('Código Empleado', validators=[Optional()])
    codigo_centro_costo = StringField('Código Centro Costo', validators=[Optional()])
    centro_costo = StringField('Centro Costo', validators=[Optional()])
    codigo_unidad = StringField('Código Unidad', validators=[Optional()])
    nombre_unidad = StringField('Nombre Unidad', validators=[Optional()])
    codigo_zona = StringField('Código Zona', validators=[Optional()])
    zona_economica = StringField('Zona Económica', validators=[Optional()])
    linea_costo = StringField('Línea Costo', validators=[Optional()])
    # Dotación
    dotacion_calzado = SelectField('Dotación Calzado', 
        choices=[('','-- Seleccionar --'),
                ('BALETA ADMIN. DAMA','BALETA ADMIN. DAMA'),
                ('BATA BLANCA MANGA LARGA','BATA BLANCA MANGA LARGA'),
                ('BATA DESECHABLE','BATA DESECHABLE'),
                ('BOTA BLANCA CUERO SAFETY','BOTA BLANCA CUERO SAFETY'),
                ('BOTA DAMA SEGURIDAD CAFE','BOTA DAMA SEGURIDAD CAFE'),
                ('BOTA MONZA SEGURIDAD NEGRA','BOTA MONZA SEGURIDAD NEGRA'),
                ('BOTA SEGURIDAD CAÑA ALTA SOLDADOR','BOTA SEGURIDAD CAÑA ALTA SOLDADOR'),
                ('BOTA SEGURIDAD DAKAR','BOTA SEGURIDAD DAKAR'),
                ('BOTA URBAN SEGURIDAD CAFE','BOTA URBAN SEGURIDAD CAFE'),
                ('ZAPATO ADMIN HOMBRE','ZAPATO ADMIN HOMBRE'),
                ('ZAPATO DAMA STEFFI NEGRO','ZAPATO DAMA STEFFI NEGRO')], 
        validators=[Optional()])
    dotacion_camisa = SelectField('Dotación Camisa', 
        choices=[('','-- Seleccionar --'),
                ('CAMISA DAMA ADMIN LOGO SONORA/INSUMOS','CAMISA DAMA ADMIN LOGO SONORA/INSUMOS'),
                ('CAMISA JEANS MANGA LARGA 6 ONZAS','CAMISA JEANS MANGA LARGA 6 ONZAS'),
                ('CAMISA MANGA CORTA ADMINISTRATIVA','CAMISA MANGA CORTA ADMINISTRATIVA'),
                ('CAMISA MANGA LARGA CUELLO EN V DRIL CAQUI','CAMISA MANGA LARGA CUELLO EN V DRIL CAQUI'),
                ('CAMISA MANGA LARGA CUELLO V BLANCA','CAMISA MANGA LARGA CUELLO V BLANCA'),
                ('CAMISA MANGA LARGA ADMINISTRATIVA','CAMISA MANGA LARGA ADMINISTRATIVA'),
                ('CAMISAS VIGILANTE','CAMISAS VIGILANTE'),
                ('CAMISETA T SHIRT BLANCA','CAMISETA T SHIRT BLANCA'),
                ('BUSO TIPO POLO ROJA','BUSO TIPO POLO ROJA')], 
        validators=[Optional()])
    dotacion_gorra = SelectField('Dotación Gorra', 
        choices=[('','-- Seleccionar --'),
                ('CAPUCHA TIPO SOLDADOR JEANS','CAPUCHA TIPO SOLDADOR JEANS'),
                ('CAPUCHON CAQUI','CAPUCHON CAQUI'),
                ('COFIA EN MALLA','COFIA EN MALLA'),
                ('GORRA VIGILANTE','GORRA VIGILANTE')], 
        validators=[Optional()])
    dotacion_pantalon = SelectField('Dotación Pantalón', 
        choices=[('','-- Seleccionar --'),
                ('PANTALON BLANCO DRIL','PANTALON BLANCO DRIL'),
                ('PANTALON DRIL CAQUI CON LOGO','PANTALON DRIL CAQUI CON LOGO'),
                ('PANTALON DRILL VIGILANCIA','PANTALON DRILL VIGILANCIA'),
                ('PANTALON JEANS CON LOGO','PANTALON JEANS CON LOGO'),
                ('PANTALON JEANS DAMA','PANTALON JEANS DAMA'),
                ('PANTALON JEANS HOMBRE','PANTALON JEANS HOMBRE')], 
        validators=[Optional()])
    dotacion_proteccion = SelectField('Dotación Protección', 
        choices=[('','-- Seleccionar --'),
                ('TAPABOCAS EN TELA','TAPABOCAS EN TELA')], 
        validators=[Optional()])
    uniforme_dos_piezas = SelectField('Uniforme Dos Piezas', 
        choices=[('','-- Seleccionar --'),
                ('UNIFORMES CAFETERIA','UNIFORMES CAFETERIA')], 
        validators=[Optional()])
    talla_calzado = SelectField('Talla Calzado', 
        choices=[('35','35'),('36','36'),('37','37'),('38','38'),('39','39'),('40','40'),('41','41'),('42','42'),('43','43')], 
        validators=[Optional()])
    talla_pantalon = SelectField('Talla Pantalón', 
        choices=[('26','26'),('28','28'),('30','30'),('32','32'),('34','34'),('36','36'),('38','38'),('40','40'),('42','42')], 
        validators=[Optional()])
    talla_camisa = SelectField('Talla Camisa', 
        choices=[('XS','XS'),('S','S'),('M','M'),('L','L'),('XL','XL'),('XXL','XXL'),('XXXL','XXXL')], 
        validators=[Optional()])
    genero_dotacion = SelectField('Género Dotación', choices=[('M','Masculino'),('F','Femenino')], validators=[Optional()])
    submit = SubmitField('Guardar')

class CargaMasivaForm(FlaskForm):
    archivo = FileField('Archivo Excel (.xlsx)', 
        validators=[FileRequired(), FileAllowed(['xlsx'], 'Solo archivos Excel (.xlsx)!')])
    submit = SubmitField('Cargar')
