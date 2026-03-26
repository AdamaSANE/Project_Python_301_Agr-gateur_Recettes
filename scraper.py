import requests
from bs4 import BeautifulSoup
from exceptions import ConnectionError

class RecipeScraper:
    def __init__(self, base_url="https://www.marmiton.org/recettes/recherche.aspx?aqt="):
        self.base_url = base_url

    def search_recipes(self, ingredient):
        try:
            response = requests.get(self.base_url + ingredient, timeout=5)
            response.raise_for_status()
        except requests.RequestException:
            raise ConnectionError()

        soup = BeautifulSoup(response.text, 'html.parser')
        recipes = []
        
        # Logique de scraping simplifiée (dépend de la structure du site)
        for card in soup.select('.recipe-card')[:5]: # On prend les 5 premières
            title = card.select_one('.recipe-card__title').text.strip()
            link = "https://www.marmiton.org" + card.select_one('a')['href']
            recipes.append({'title': title, 'link': link})
            
        return recipes