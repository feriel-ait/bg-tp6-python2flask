from flask import Flask, render_template, request, redirect
import json

# Création de l'application Flask
app = Flask(__name__)

# Liste des personnes (dictionnaires)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]


# Route principale : affichage de la liste des personnes
@app.route('/')
def index():

    # Calcul du nombre de lignes
    lignes = len(persons)

    # Calcul du total des points
    points = sum(person["points"] for person in persons)

    # Affichage de la page index.html
    return render_template("index.html",
                           persons=persons,
                           lignes=lignes,
                           points=points)


# Route pour afficher le formulaire d'ajout
@app.route('/formAdd')
def formAdd():
    return render_template("formAdd.html")


# Route pour ajouter une personne
@app.route('/addPerson', methods=['POST'])
def addPerson():

    # Récupération des données du formulaire
    nom = request.form['nom']
    prenom = request.form['prenom']
    points = int(request.form['points'])

    # Création d'un dictionnaire représentant la personne
    personne = {
        "nom": nom,
        "prenom": prenom,
        "points": points
    }

    # Ajout de la personne dans la liste
    persons.append(personne)

    # Retour à la page principale
    return redirect('/')


# Route pour afficher le formulaire de suppression
@app.route('/formDelete')
def formDelete():
    return render_template("formDelete.html")


# Route pour supprimer une ou plusieurs personnes
@app.route('/deletePerson', methods=['POST'])
def deletePerson():

    # Récupération des identifiants sélectionnés
    ids = request.form.getlist('ids')

    # Suppression par cases à cocher
    if ids:

        # Conversion des identifiants en entiers
        ids = [int(i) for i in ids]

        # Suppression en ordre décroissant
        for personne_id in sorted(ids, reverse=True):

            if 0 <= personne_id < len(persons):
                persons.pop(personne_id)

    # Compatibilité avec l'ancien formulaire de suppression
    elif 'id' in request.form:

        # Récupération de l'identifiant saisi
        personne_id = int(request.form['id'])

        # Vérification de la validité de l'identifiant
        if 1 <= personne_id <= len(persons):
            persons.pop(personne_id - 1)

    # Retour à la page principale
    return redirect('/')


# Route pour afficher les données au format JSON
@app.route('/dataJson')
def dataJson():

    # Calcul du nombre de lignes
    lignes = len(persons)

    # Calcul du total des points
    points = sum(person["points"] for person in persons)

    # Création du dictionnaire JSON
    data = {
        "persons": persons,
        "lignes": lignes,
        "points": points
    }

    # Conversion en JSON
    data = json.dumps(data, indent=4)

    return render_template("dataJson.html", data=data)


# Lancement de l'application
if __name__ == '__main__':
    app.run(debug=True)