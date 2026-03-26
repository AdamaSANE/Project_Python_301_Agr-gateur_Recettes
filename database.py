import sqlite3

class RecipeDatabase:
    def __init__(self, db_name="recipes.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            link TEXT NOT NULL
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def add_favorite(self, title, link):
        self.conn.execute("INSERT INTO favorites (title, link) VALUES (?, ?)", (title, link))
        self.conn.commit()

    def get_all_favorites(self):
        return self.conn.execute("SELECT * FROM favorites").fetchall()

    def delete_favorite(self, recipe_id):
        self.conn.execute("DELETE FROM favorites WHERE id = ?", (recipe_id,))
        self.conn.commit()