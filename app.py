from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)



@app.route('/')
def index():
    return render_template('index.html')



@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None

    if request.method == 'POST':
        try:

            n1 = float(request.form['nota1'])
            n2 = float(request.form['nota2'])
            n3 = float(request.form['nota3'])
            asistencia = int(request.form['asistencia'])


            promedio = round((n1 + n2 + n3) / 3, 1)


            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

        except ValueError:

            estado = "Error: Ingrese valores numéricos válidos."


    return render_template('ejercicio1.html', promedio=promedio, estado=estado)



@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_largo = None
    largo_caracteres = None

    if request.method == 'POST':

        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombres = [nombre1, nombre2, nombre3]


        nombre_largo = max(nombres, key=len)
        largo_caracteres = len(nombre_largo)


    return render_template('ejercicio2.html',
                           nombre_largo=nombre_largo,
                           largo_caracteres=largo_caracteres)



if __name__ == '__main__':

    app.run(debug=True)

