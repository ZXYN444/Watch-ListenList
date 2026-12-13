def toon_menu():
    print("\n=== KIJKEN OF LUISTERLIJST (BETA) ===")
    print("\n Menu:")
    print("  1. Add an Item (Movie, Serie, Game or Number)")
    print("  2. Watch all Items")
    print("  3. Search title on category")
    print("  4. Delete an item")
    print("  5. List optimized based on rating")
    print("  6. Average Rating")
    print("  7. Log out")

def titel_input(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field is not valid please put in a valid prompt.")

def vraag_nieuw_item():
    titel = titel_input("Titel: ")
    categorie = titel_input("Category (Like: Movie, Serie, Game, Music nummer): ")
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