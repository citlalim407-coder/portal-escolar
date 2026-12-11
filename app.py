from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<html>
<head><title>Portal Escolar</title></head>
<body style="font-family: Arial; text-align:center; background:#eef2ff;">
<h1>Portal de Control Escolar - CloudCONALEP</h1>
<h2>Bienvenido, Alumno</h2>
<p>Matricula: 12345 | Grupo: 304 | CONALEP Leon II</p>
<table border=1 align=center style="background:white; padding:10px;">
<tr><th>Materia</th><th>Calificacion</th><th>Asistencia</th></tr>
<tr><td>Gestion en la Nube</td><td>9.5</td><td>95%</td></tr>
<tr><td>Ingles</td><td>8.8</td><td>90%</td></tr>
<tr><td>Matematicas</td><td>9.0</td><td>100%</td></tr>
</table>
<br>
<button>Descargar Boleta en PDF</button>
</body>
</html>
"""

@app.route('/')
def inicio():
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)