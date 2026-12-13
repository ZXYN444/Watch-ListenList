class KijkLuisterLijst:
    def __init__(self):
        self.items = []

    def toevoegen(self, titel: str, categorie: str, rating: float):
        """Voegt een item toe aan de lijst."""
        if not titel.strip() or not categorie.strip():  #
            return None
        if rating < 1 or rating > 10:
            return None
        item = {
            "titel": titel,
            "categorie": categorie,
            "rating": rating
        }
        self.items.append(item)
        return item

    def opzoeken(self, zoeken):
        """Zoekt items in de lijst op basis van een zoekterm."""
        term = zoeken.strip().lower()
        if not term:
            return []
        return [item for item in self.items if term in item["titel"].lower() or term in item["categorie"].lower()]