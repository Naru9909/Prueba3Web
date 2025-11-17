from flask import Flask, render_template, request

app = Flask(__name__)

# Ruta para el menú principal
@app.route('/')
def index():
    return render_template('index.html')

# Ruta para el Ejercicio 1: Formulario de Notas
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:
            # Recogemos los datos del formulario
            nota1 = int(request.form['nota1'])
            nota2 = int(request.form['nota2'])
            nota3 = int(request.form['nota3'])
            asistencia = int(request.form['asistencia'])
            
            # Lógica de negocio solicitada [cite: 33, 35]
            promedio = (nota1 + nota2 + nota3) / 3
            
            estado = "REPROBADO"
            # Condición: Promedio >= 40 Y Asistencia >= 75
            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
                
            return render_template('ejercicio1.html', 
                                   promedio=promedio, 
                                   estado=estado, 
                                   nota1=nota1, nota2=nota2, nota3=nota3, asistencia=asistencia)
        except ValueError:
            return render_template('ejercicio1.html', error="Por favor ingresa valores válidos.")
            
    return render_template('ejercicio1.html')

# Ruta para el Ejercicio 2: Formulario de Nombres
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']
        
        # Calcular la longitud de cada nombre
        lista_nombres = [nombre1, nombre2, nombre3]
        nombre_mas_largo = max(lista_nombres, key=len) # Encuentra el nombre con más caracteres [cite: 38]
        longitud = len(nombre_mas_largo)
        
        return render_template('ejercicio2.html', 
                               nombre_ganador=nombre_mas_largo, 
                               longitud=longitud,
                               n1=nombre1, n2=nombre2, n3=nombre3)
                               
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)