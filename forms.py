from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, RadioField, SubmitField
from wtforms import validators


class CineForm(FlaskForm):
    nombre = StringField('Nombre',validators=[validators.DataRequired(message='El campo es requerido')])
    compradores = IntegerField('Número de compradores',validators=[validators.DataRequired(message='Cantidad de compradores'),
            validators.NumberRange(min=1, message='Poner mínimo 1 comprador')])
    boletos = IntegerField('Número de boletos',validators=[validators.DataRequired(message='Cantidad de boletos'),
            validators.NumberRange(min=1, message='Comprar mínimo un boleto')])
    tarjeta = RadioField('Cinéco',choices=[('si', 'Sí'), ('no', 'No')],
    validators=[validators.DataRequired(message='¿Tienes tarjeta Cinéco?')])

