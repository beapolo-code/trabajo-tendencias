from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    """Ruta principal: información básica de la aplicación."""
    return jsonify(
        app="Mi App Web",
        mensaje="Hola, mundo!",
        status="ok",
    )


@app.route("/saludo/<nombre>")
def saludo(nombre: str):
    """Ruta que saluda al usuario indicado."""
    return jsonify(
        saludo=f"Hola, {nombre}!",
        mensaje=f"Encantado de saludarte, {nombre}.",
    )


@app.route("/health")
def health():
    """Ruta de salud: se usa para verificar que la app está corriendo."""
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
