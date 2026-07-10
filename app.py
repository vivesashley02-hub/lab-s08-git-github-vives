from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return """
    <h1>Mi primera página web con Flask</h1>
    <p>Laboratorio S07b - Programación IV</p>
    """


@app.route("/acerca")
def acerca():
    return """
    <h1>Acerca de la estudiante</h1>
    <p>Nombre: Ashley Mariel Vives Cruz</p>
    <p>Espero aprender a crear aplicaciones web usando Python y Flask.</p>
    """


@app.route("/contacto")
def contacto():
    return """
    <h1>Contacto</h1>
    <p>Correo: ashley.vives@estudiante.com</p>
    """


if __name__ == "__main__":
    app.run(debug=True)