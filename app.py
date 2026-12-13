import os
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory

app = Flask(__name__, template_folder='templates')
app.secret_key = "secreto123"

# Configuración de carpetas
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Datos de contacto del proyecto
contacto = [
    {"nombre": "Jesús Adrián Velasco Cedillos", "correo": "jesus.velasco@ceas.edu.sv"},
    {"nombre": "Oscar Ariel Vigil Calderon", "correo": "oscar.vigil@ceas.edu.sv"},
]


@app.route("/")
def index():
    archivos = os.listdir(app.config["UPLOAD_FOLDER"]) if os.path.exists(app.config["UPLOAD_FOLDER"]) else []
    return render_template("index.html", archivos=archivos, contacto=contacto)


@app.route("/biblioteca")
def biblioteca():
    archivos = os.listdir(app.config["UPLOAD_FOLDER"]) if os.path.exists(app.config["UPLOAD_FOLDER"]) else []
    return render_template("biblioteca.html", archivos=archivos)


@app.route("/descargar/<nombre_archivo>")
def descargar(nombre_archivo):
    return send_from_directory(app.config["UPLOAD_FOLDER"], nombre_archivo, as_attachment=True)


@app.route("/eliminar/<nombre_archivo>")
def eliminar(nombre_archivo):
    try:
        os.remove(os.path.join(app.config["UPLOAD_FOLDER"], nombre_archivo))
        flash("Archivo eliminado exitosamente")
    except Exception as e:
        flash(f"Error al eliminar: {str(e)}")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)