from flask import Flask, jsonify

app = Flask(__name__)

# Datos de ejemplo: simulan el inventario de una pequeña empresa.
PRODUCTS = [
    {"id": 1, "name": "Arroz", "stock": 25},
    {"id": 2, "name": "Aceite", "stock": 10},
]

@app.route("/")
def home():
    """Página principal de la aplicación."""
    return """
    <h1>Inventario Express</h1>
    <p>Sistema básico de consulta de inventario.</p>
    <p>Endpoints disponibles: <a href='/health'>/health</a> y
    <a href='/products'>/products</a>.</p>
    """

@app.route("/health", methods=["GET"])
def health():
    """Permite comprobar que el servicio está funcionando."""
    return jsonify({
        "status": "ok",
        "message": "Sistema de inventario activo"
    }), 200

@app.route("/products", methods=["GET"])
def products():
    """Devuelve el listado de productos de ejemplo."""
    return jsonify(PRODUCTS), 200

if __name__ == "__main__":
    # 0.0.0.0 permite acceder al servicio desde fuera del contenedor.
    app.run(host="0.0.0.0", port=5000)
