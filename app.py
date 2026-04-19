from flask import Flask, render_template, request, redirect
import mysql.connector
from datetime import datetime

app = Flask(__name__)

# Configuración de la conexión a MySQL (XAMPP por defecto)
db_config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': '',
    'database': 'cvitae'
}

@app.route('/')
def index():
    return render_template('index.html') 

@app.route('/contacto', methods=['POST'])
def contacto():
    if request.method == 'POST':
        nombre = request.form.get('nombre_empresa')
        telefono = request.form.get('telefono')
        correo = request.form.get('correo_corporativo')
        motivo = request.form.get('motivo_contacto')
        detalles = request.form.get('detalles_requerimiento')
        
        try:
            # Conexión a la base de datos
            conn = mysql.connector.connect(**db_config)
            cursor = conn.cursor()
            
            # Preparar la inserción
            query = """INSERT INTO propuestas_consultas 
                       (nombre_empresa, telefono, correo_corporativo, motivo_contacto, detalles_requerimiento, fecha_registro) 
                       VALUES (%s, %s, %s, %s, %s, %s)"""
            valores = (nombre, telefono, correo, motivo, detalles, datetime.now())
            
            cursor.execute(query, valores)
            conn.commit()
            
            cursor.close()
            conn.close()
            
            # Al terminar volvemos a la página con parámetro indicando éxito
            return redirect('/?success=1#contacto')
        except Exception as e:
            return f"Hubo un error al conectar con MySQL: {e}"

if __name__ == '__main__':
    app.run(debug=True)