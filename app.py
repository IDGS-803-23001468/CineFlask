from flask import Flask, render_template, request
from flask import flash
from flask_wtf.csrf import CSRFProtect

import forms

app = Flask(__name__)
app.secret_key = 'clave-secreta'
csrf = CSRFProtect()


@app.route("/cinepolis", methods=['GET', 'POST'])
def cinepolis():
    total=0
    error=''
    if request.method == 'POST':
        nombre=request.form.get('nombre')
        compradores=int(request.form.get('compradores'))
        boletos=int(request.form.get('boletos'))
        tarjeta=request.form.get('tarjeta')

        precio = boletos * 12

        if boletos>compradores * 7:
            error='No se pueden comprar más de 7 boletos por persona'
        else:
            precio = boletos * 12

            if boletos > 5:
                descuento = 0.15
            elif boletos >= 3:
                descuento = 0.10
            else:
                descuento = 0
            
            total = precio - (precio*descuento)

            if tarjeta == 'si':
                total = total - (total * 0.10)
        
    return render_template('cinepolis.html', total=total, error=error)


if __name__ == '__main__':
    csrf.init_app(app)
    app.run(debug=True)
