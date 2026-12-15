def toon_menu():
    print("\n=== Watch Or Listen (BETA) ===")
    print("\n Menu:")
    print("  1. Add an Item (Movie, Serie, Game or Number)")
    print("  2. Watch all Items")
    print("  3. Search title or category")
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
            print("Rating has to be between 1 and 10.")
        except ValueError:
            print("Input a valid rating like.. 7.5")

def vraag_zoektype():
    while True:
        keuze = int(input("\nSearch by (1) Title? or (2) Category? ").strip())
        if keuze == 1:
            return "titel"
        elif keuze == 2:
            return "categorie"
        print("\nInvalid choice, enter 1 or 2")
        

def vraag_zoekterm(zoektype="titel"):
    label = "title" if zoektype == "titel" else "category"
    return input(f"\nEnter {label} to search: ").strip()

def vraag_verwijder_item():
    return titel_input("What item do u want to delete?: ")

def toon_items_gesorteerd_op_rating(items):
    while True: # blijft vragen totdat de gebruiker een geldige keuze maakt
        keuze = input("Do ur want to see the rating from high to low or low to high? (h/l): ").strip().lower()
        if keuze in ("h", "high", ""):
            return True
        if keuze in ("l", "low"):
            return False
        print("type 'h' for high to low rating or type 'l' for low to high rating.")

def toon_items(lijst, titel_boven_lijst=None):
    if titel_boven_lijst:
        print(f"\n--- {titel_boven_lijst} ---")

    if not lijst:
        print("\nNo items found.")
        return

    print("\nTitel                     | Category   | Rating")
    print("-" * 50)
    for item in lijst:
        print(f"{item['titel']:<25} | {item['categorie']:<10} | {item['rating']}/10") # <25 zorgt ervoor dat de titel 25 karakters breed is, zodat het netjes uitgelijnd is. <10 doet hetzelfde voor de categorie.