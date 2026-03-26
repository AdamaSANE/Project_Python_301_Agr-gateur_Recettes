class RecipeAppError(Exception):
    """Classe de base pour les exceptions de l'application."""
    pass

class ConnectionError(RecipeAppError):
    """Exception levée lorsqu'une erreur réseau survient."""
    def __init__(self, message="Impossible de se connecter au site de recettes."):
        self.message = message
        super().__init__(self.message)