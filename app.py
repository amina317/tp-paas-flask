import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Route d'accueil (GET)
@app.route('/')
def home():
    return "Hello World from Render Etudiant!"

# Route pour récupérer des données (GET)
@app.route('/api/data')
def data():
    return jsonify({"message": "Exemple de JSON via un PaaS"})

# NOUVELLE ROUTE : Envoyer des données (POST) - TP 3
@app.route('/api/postdata', methods=['POST'])
def post_data():
    data = request.get_json() # Récupère le JSON envoyé par le client [cite : 175]
    if not data:
        return jsonify({"error": "JSON non valide"}), 400
    return jsonify({"received": data}), 200

if __name__ == "__main__":
    # Utilisation du port fourni par l'environnement (Render) ou 5000 par défaut [cite : 86]
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)