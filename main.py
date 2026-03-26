from scraper import RecipeScraper
from database import RecipeDatabase
from exceptions import ConnectionError

def main():
    db = RecipeDatabase()
    scraper = RecipeScraper()
    
    print("--- 🍳 BIENVENUE DANS L'AGRÉGATEUR DE RECETTES ---")
    
    while True:
        print("\n1. Chercher une recette\n2. Voir mes favoris\n3. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            ingredient = input("Entrez un ingrédient : ")
            try:
                resultats = scraper.search_recipes(ingredient)
                for i, r in enumerate(resultats):
                    print(f"{i+1}. {r['title']}")
                
                fav = input("Entrez le numéro pour l'ajouter aux favoris (ou Entrée pour ignorer) : ")
                if fav.isdigit():
                    idx = int(fav) - 1
                    db.add_favorite(resultats[idx]['title'], resultats[idx]['link'])
                    print("✅ Ajouté aux favoris !")
            
            except ConnectionError as e:
                print(f"❌ Erreur : {e.message}")

        elif choix == "2":
            favs = db.get_all_favorites()
            for f in favs:
                print(f"ID: {f[0]} | {f[1]} ({f[2]})")

        elif choix == "3":
            break

if __name__ == "__main__":
    main()