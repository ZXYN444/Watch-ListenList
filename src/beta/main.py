from beta.logica import KijkLuisterLijst
from beta.ui import (toon_items, 
                toon_items_gesorteerd_op_rating,
                vraag_verwijder_item,
                vraag_zoekterm,
                vraag_nieuw_item,
                vraag_zoektype,
                toon_menu)

def main():
    lijst = KijkLuisterLijst()
    lijst.laden_van_json()

    while True:
        toon_menu()
        keuze = input("\nMake a choice (1-7): ").strip()

        if keuze == "1":
            titel, categorie, rating = vraag_nieuw_item()
            if lijst.toevoegen(titel, categorie, rating):
                lijst.opslaan_naar_json()
                print(f"\nItem '{titel}' is added to the list.")
            else:
                print(f"\nItem '{titel} already exist. Add something else'")

        elif keuze == "2":
            toon_items(lijst.items, "All Items")

        elif keuze == "3":
            zoektype = vraag_zoektype()
            zoekterm = vraag_zoekterm(zoektype)
            results = lijst.opzoeken(zoekterm, zoektype)
            toon_items(results, f"Search results for '{zoekterm}'")

        elif keuze == "4":
            titel = vraag_verwijder_item()
            if lijst.verwijderen(titel):
                lijst.opslaan_naar_json()
                print(f"\n'{titel}' is Deleted out of the List.")
            else:
                print(f"\nThere is no item with name '{titel}' found.")
        elif keuze == "5":
            aflopend = toon_items_gesorteerd_op_rating(lijst.items)
            gesorteerde_items = lijst.sorteren_op_rating(aflopend=aflopend)
            richting_tekst = "High to Low" if aflopend else "Low to High"
            toon_items(gesorteerde_items, f"Sortedon rating ({richting_tekst})")

        elif keuze == "6":
            gemiddelde = lijst.gemiddle_rating()
            print(f"\nAverage Rating of all items is: {gemiddelde}/10")

        elif keuze == "7":
            lijst.opslaan_naar_json()
            print("\nGoodbye see you soon!")
            break

        else:
            print("\nUnvalid choice, try a number from 1 up to 7")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()