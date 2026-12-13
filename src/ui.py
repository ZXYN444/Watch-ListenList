def toon_menu():
    print("\n=== KIJKEN OF LUISTERLIJST (BETA) ===")
    print("\n Menu:")
    print("  1. Item toevoegen (Film, Serie, Game of Nummer)")
    print("  2. Alle items bekijken")
    print("  3. Zoeken op titel of categorie")
    print("  4. Item verwijderen")
    print("  5. Lijst bekijken gesorteerd op rating")
    print("  6. Gemiddelde rating bekijken")
    print("  7. Afsluiten")

def titel_input(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Dit veld is verplicht, voer alstublieft iets in.")

def vraag_nieuw_item():
    titel = titel_input("Titel: ")
    categorie = titel_input("Categorie (Bijv: Film, Serie, Game, Muziek nummer): ")
    while True:
        try:
            rating = float(input("Rating (1-10): "))
            if 1 <= rating <= 10:
                return titel, categorie, rating
            print("Rating moet tussen 1 en 10 liggen.")
        except ValueError:
            print("Voer een geldig getal in. bijv: 7.5")

def vraag_zoekterm():
    return titel_input("Zoek op een titel of categorie: ")

def vraag_verwijder_item():
    return titel_input("Welke Item wilt u verwijderen?: ")

def toon_items_gesorteerd_op_rating(items):
    while True: # blijft vragen totdat de gebruiker een geldige keuze maakt
        keuze = input("Wilt u de lijst in van hoge rating of lage rating volgorde zien? (h/l): ").strip().lower()
        if keuze in ("h", "hoge", ""):
            return True
        if keuze in ("l", "lage"):
            return False
        print("type 'h' voor hoge rating of 'l' voor lage rating in.")

def toon_items(lijst, titel_boven_lijst=None):
    if titel_boven_lijst:
        print(f"\n--- {titel_boven_lijst} ---")

    if not lijst:
        print("\nGeen items gevonden.")
        return

    print("\nTitel                     | Categorie  | Rating")
    print("-" * 50)
    for item in lijst:
        print(f"{item['titel']:<25} | {item['categorie']:<10} | {item['rating']}/10") # <25 zorgt ervoor dat de titel 25 karakters breed is, zodat het netjes uitgelijnd is. <10 doet hetzelfde voor de categorie.