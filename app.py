from flask import Flask, render_template, abort
from data import menu

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", menu=menu)


@app.route("/menu/<categoria>/<int:item_id>")
def menu_detalle(categoria, item_id):
    # Verificar si la categoría existe
    if categoria not in menu:
        abort(404)

    # Buscar el ítem por ID
    item = next((i for i in menu[categoria] if i["id"] == item_id), None)

    if not item:
        abort(404)

    # Renderizar la misma plantilla para cualquier comida
    return render_template("detalle.html", categoria=categoria, item=item)


if __name__ == "__main__":
    app.run(debug=True)
