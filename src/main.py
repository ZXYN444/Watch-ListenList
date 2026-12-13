from logica import KijkLuisterLijst
from ui import (toon_items, 
                toon_items_gesorteerd_op_rating,
                vraag_verwijder_item,
                vraag_zoekterm,
                vraag_nieuw_item,
                toon_menu)

def main():
    lijst = KijkLuisterLijst()
    lijst.laden_van_json()

    while True:
        toon_menu()
        keuze = input("\nMaak een Keuze (1-7): ").strip()

        if keuze == "1":
            titel, categorie, rating = vraag_nieuw_item()
            lijst.toevoegen(titel, categorie, rating)
            print(f"\nItem '{titel}' is toegevoegd aan de lijst.")

        elif keuze == "2":
            toon_items(lijst.items, "Alle Items")

        elif keuze == "3":
            zoekterm = vraag_zoekterm()
            results = lijst.opzoeken(zoekterm)
            toon_items(results, f"Zoekresultaten voor '{zoekterm}'")

        elif keuze == "4":
            titel = vraag_verwijder_item()
            if lijst.verwijderen(titel):
                print(f"\n'{titel}' is verwijderd uit de lijst.")
            else:
                print(f"\ner is geen item met de titel '{titel}' gevonden.")
        elif keuze == "5":
            aflopend = toon_items_gesorteerd_op_rating(lijst.items)
            gesorteerde_items = lijst.sorteren_op_rating(aflopend=aflopend)
            richting_tekst = "Hoog naar Laag" if aflopend else "Laag naar Hoog"
            toon_items(gesorteerde_items, f"Gesorteerd op Rating van ({richting_tekst})")

        elif keuze == "6":
            gemiddelde = lijst.gemiddle_rating()
            print(f"\nGemiddelde Rating van alle items is: {gemiddelde}/10")

        elif keuze == "7":
            lijst.opslaan_naar_json()
            print("\nTot ziens!")
            break

        else:
            print("\nOngeldige keuze, probeer een getal van 1 t/m 7")

if __name__ == "__main__":
    main()