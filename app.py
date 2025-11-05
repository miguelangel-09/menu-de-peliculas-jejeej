from flask import Flask, render_template, jsonify

app = Flask(__name__)

peliculas = {
    'romance': [
        {'titulo': 'Titanic', 'desc': 'Una historia de amor a bordo del Titanic.'},
        {'titulo': 'The Notebook', 'desc': 'Un amor inolvidable que supera el tiempo.'},
        {'titulo': 'Your Name', 'desc': 'Dos almas conectadas por el destino.'}
    ],
    'infantil': [
        {'titulo': 'Toy Story', 'desc': 'Juguetes que cobran vida cuando nadie los ve.'},
        {'titulo': 'Encanto', 'desc': 'Una familia mágica colombiana.'},
        {'titulo': 'Coco', 'desc': 'Un viaje al mundo de los muertos lleno de música y amor.'}
    ],
    'suspenso': [
        {'titulo': 'Seven', 'desc': 'Un asesino en serie con un macabro patrón.'},
        {'titulo': 'Gone Girl', 'desc': 'Un misterio psicológico lleno de giros.'},
        {'titulo': 'Shutter Island', 'desc': 'Un detective perdido en su propia mente.'}
    ],
    'terror': [
        {'titulo': 'El Conjuro', 'desc': 'Basada en hechos reales, la casa maldita.'},
        {'titulo': 'IT', 'desc': 'Un payaso que alimenta tus miedos más profundos.'},
        {'titulo': 'Hereditary', 'desc': 'Una familia marcada por el horror.'}
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/peliculas/<categoria>')
def obtener_peliculas(categoria):
    if categoria in peliculas:
        return jsonify(peliculas[categoria])
    else:
        return jsonify({'error': 'Categoría no encontrada'}), 404

if __name__ == '__main__':
    app.run(debug=True)
