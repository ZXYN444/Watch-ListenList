import json
from pathlib import Path

class KijkLuisterLijst:
    def __init__(self):
        self.items = []

    def opslaan_naar_json(self, pad="data/lijst.json"):
        """Sla de lijst van items op in een JSON-bestand."""
        bestand = Path(pad)
        bestand.parent.mkdir(parents=True, exist_ok=True)  # Zorg ervoor dat de map bestaat
        with open(bestand, "w", encoding="utf-8") as file:  # utf-8 zorgt voor normale tekens zoals é, è, etc. in de JSON
            json.dump(self.items, file, ensure_ascii=False, indent=2)  # Sla de items op in JSON-formaat met indents voor leesbaarheid

    def laden_van_json(self, pad="data/lijst.json"):
        """Laad de lijst van items vanuit een JSON-bestand."""
        bestand = Path(pad)
        if not bestand.exists():  # Check of het bestand bestaat
            self.items = []  # Als het bestand niet bestaat, initialiseer een lege lijst
            return
        with open(bestand, "r", encoding="utf-8") as file:
            self.items = json.load(file)  # Laad de items vanuit het JSON-bestands

    def toevoegen(self, titel: str, categorie: str, rating: float):
        """Voegt een item toe aan de lijst."""
        if not titel.strip() or not categorie.strip():  #dit checkt of er een titel en categorie is ingevuld en dat het nein iets terug geeft :3
            return False
        if rating < 1 or rating > 10: # rating mag niet lager zijn dan 1 of hoger dan 10 
            return False
        for item in self.items:
            if item["titel"].lower().strip() == titel.lower().strip():
                return False
        nieuw_item = { #dit is wat een item bevat, namelijk een titel, categorie en rating :/
            "titel": titel,
            "categorie": categorie,
            "rating": rating
        }
        self.items.append(nieuw_item) #neemt het item en voegt het toe aan de lijst van items ez pz
        return True #dit returned het toeegevoegde item...

    def opzoeken(self, zoeken):
        """Zoekt items in de lijst op basis van een zoekterm."""
        term = zoeken.strip().lower() #haalt de zoekterm op en maakt het lowercase zodat het makkelijker is om te vergelijken
        if not term: # en als er niets is ingevuld dan returned het een lege lijst en dan stopt het programma met zoeken
            return []
        return [item for item in self.items if term in item["titel"].lower() or term in item["categorie"].lower()] #dit returned een lijst van items die de zoekterm bevatten in de titel of categorie, en maakt het lowercase van zodat het overeen komt met de zoekterm

    def gemiddle_rating(self):
        """Bereken de gemiddelde rating van alle items in de lijst."""
        if not self.items:  # Check of de lijst leeg is
            return 0.0
        totaal_rating = sum(item["rating"] for item in self.items)  # Bereken de som van alle ratings
        gemiddelde = totaal_rating / len(self.items)  # Bereken het gemiddelde
        return gemiddelde  # Return het gemiddelde

    def sorteren_op_rating(self, aflopend):
        """Sorteer de items op basis van hun rating in aflopende volgorde."""
        return sorted(self.items, key=lambda item: item["rating"], reverse=aflopend)  # Sorteren van de items op basis van rating in aflopende volgorde
    # key=lambda is een anonieme functie die wordt gebruike om de lijst te sorteren op basis van de rating van elk item. reverse=True zorgt ervoor dat de lijst in aflopende volgorde wordt gesorteerd.

    def verwijderen(self, titel: str):
        """Verwijdert een item uit de lijst op basis van de titel."""
        zoeken = titel.strip().lower()  # Haal de titel op en maak het lowercase
        if not zoeken:  # Check of de titel leeg is
            return False
        for index, item in enumerate(self.items):  # Loop door de lijst van items
            if item["titel"].lower() == zoeken:  # Check of de titel overeenkomt met de zoekterm
                self.items.pop(index)  # Verwijder het item uit de lijst
                return True  # Return True als het item is verwijderd
        return False  # Return False als het item niet is gevonden
    