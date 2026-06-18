from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    (
        "Más del 50% de las personas entre 18 y 34 años "
        "se consideran dependientes de sus\n"
        "smartphones."
    ),
    "Las redes sociales tienen aspectos positivos y negativos.",
    "Una forma de combatir la dependencia tecnológica es realizar "
    "actividades al aire libre."
]


@app.route("/")
def home():
    return '<a href="/random_fact">Ver un dato aleatorio</a>'


@app.route("/random_fact")
def random_fact():
    return f"<p>{random.choice(facts_list)}</p>"


app.run(debug=True)
