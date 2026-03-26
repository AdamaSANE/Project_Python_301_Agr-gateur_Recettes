# Projet Python 301 - Agregateur de Recettes

## Lien du depot

Depot GitHub:(https://github.com/AdamaSANE/Project_Python_301_Agr-gateur_Recettes.git)

Application console Python qui permet de:

- chercher des recettes par ingredient depuis Marmiton,
- afficher les resultats trouves,
- enregistrer des recettes favorites dans une base SQLite locale,
- relire la liste des favoris.

## Fonctionnalites

- Recherche de recettes via scraping web
- Limitation aux 5 premiers resultats
- Sauvegarde locale des favoris dans `recipes.db`
- Gestion d'erreur reseau avec exception personnalisee
- Interface console simple avec menu interactif

## Structure du projet

- `main.py` : point d'entree, menu principal et orchestration
- `scraper.py` : scraping des recettes (requests + BeautifulSoup)
- `database.py` : gestion de la base SQLite (CRUD de base)
- `exceptions.py` : exceptions personnalisees
- `README.md` : documentation

## Prerequis

- Python 3.10+
- Connexion internet (pour la recherche de recettes)

## Installation

1. Cloner ou telecharger le projet.
2. Ouvrir un terminal dans le dossier du projet.
3. Installer les dependances:

```bash
pip install requests beautifulsoup4
```

## Lancer l'application

```bash
python main.py
```

## Utilisation

Au lancement, le menu propose:

1. Chercher une recette
2. Voir mes favoris
3. Quitter

Flux principal:

- Entrer un ingredient (ex: `poulet`, `courgette`, `chocolat`)
- L'application affiche les recettes trouvees
- Entrer le numero d'une recette pour l'ajouter aux favoris
- Afficher les favoris a tout moment via le menu

## Base de donnees

Le fichier SQLite `recipes.db` est cree automatiquement au premier lancement.

Table creee:

- `favorites(id, title, link)`

## Gestion des erreurs

- Les erreurs de connexion reseau sont encapsulees dans l'exception personnalisee `ConnectionError`.
- Si le site cible est indisponible ou inaccessible, un message explicite est affiche.

## Limites connues

- Le scraping depend de la structure HTML du site cible.
- Les selecteurs CSS utilises dans `scraper.py` peuvent necessiter une mise a jour si le site change.

## Pistes d'amelioration

- Ajouter la suppression de favoris depuis le menu
- Eviter les doublons dans les favoris
- Ajouter des tests unitaires
- Permettre la recherche multi-ingredients
