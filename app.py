import os

from flask import Flask, request, jsonify, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv 

#Cargar las variables de entorno
load_dotenv()

#crear instancia
app =  Flask(__name__)

# Configuración de la base de datos PostgreSQL
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#Modelo de la base de datos
class Oxxo(db.Model):
    __tablename__ = 'oxxo'
    cod_sucursal = db.Column(db.String, primary_key=True)
    nombre_gerente = db.Column(db.String)
    ap_paterno = db.Column(db.String)
    ap_materno = db.Column(db.String)
    no_sucursal = db.Column(db.String)

    def to_dict(self):
        return {
            'cod_sucursal': self.cod_sucursal,
            'nombre_gerente': self.nombre_gerente,
            'ap_paterno': self.ap_paterno,
            'ap_materno': self.ap_materno,
            'no_sucursal': self.no_sucursal,
        }


#Ruta raiz
@app.route('/oxxo')
def index():
    #Trae todos los estudiantes
    oxxos = Oxxo.query.all()
    #return estudiantes
    return render_template('index.html', oxxos = oxxos)

#Ruta /alumnos crear un nuevo alumno
@app.route('/oxxo/new', methods=['GET','POST'])
def create_oxxo():
    if request.method == 'POST':
        #Agregar sucursAL
        cod_sucursal = request.form['cod_sucursal']
        nombre_gerente = request.form['nombre_gerente']
        ap_paterno = request.form['ap_paterno']
        ap_materno = request.form['ap_materno']
        no_sucursal = request.form['no_sucursal']

        nvo_oxxo = Oxxo(cod_sucursal=cod_sucursal, nombre_gerente=nombre_gerente, ap_paterno=ap_paterno, ap_materno= ap_materno, no_sucursal=no_sucursal)

        db.session.add(nvo_oxxo)
        db.session.commit()

        return redirect(url_for('index'))
    
    #Aqui sigue si es GET
    return render_template('create_oxxo.html')

#Actualizar oxxo
@app.route('/oxxo/update/<string:cod_sucursal>', methods=['GET','POST'])
def update_oxxo(cod_sucursal):
    oxxo = Oxxo.query.get(cod_sucursal)
    if request.method == 'POST':
        oxxo.nombre_gerente = request.form['nombre_gerente']
        oxxo.ap_paterno = request.form['ap_paterno']
        oxxo.ap_materno = request.form['ap_materno']
        oxxo.no_sucursal = request.form['no_sucursal']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('update_oxxo.html', oxxo=oxxo)

#Eliminar oxxo
@app.route('/oxxo/delete/<string:cod_sucursal>')
def delete_oxxo(cod_sucursal):
    oxxo = Oxxo.query.get(cod_sucursal)
    if oxxo:
        db.session.delete(oxxo)
        db.session.commit()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)