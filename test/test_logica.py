from pathlib import Path
import sys
import tempfile
import unittest

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from beta.logica import KijkLuisterLijst

class TestKijkLuisterLijst(unittest.TestCase):
    def setup(self):
        self.lijst = KijkLuisterLijst()
        self.lijst.toevoegen("Spider-man brand new day", "Film", 8.5)
        self.lijst.toevoegen("Gotham City", "Serie", 9.2)
        self.lijst.toevoegen("Path of Exile 2", "Game", 8.8)
        self.lijst.toevoegen("butterflies.", "Music", 10.0)

    def test_dubbele_titel_wordt_geweigerd(self):
        lijst = KijkLuisterLijst()

        eerste_keer = lijst.toevoegen("Inception", "Film", 9)
        tweede_keer = lijst.toevoegen("inception", "Serie", 8)

        self.assertTrue(eerste_keer)
        self.assertFalse(tweede_keer)
        self.assertEqual(len(lijst.items), 1)
        self.assertEqual(lijst.items[0]["categorie"], "Film")

    def test_toevoegen(self):
        self.assertEqual(len(self.lijst.items), 3)
        self.assertEqual(self.lijst.items[0]["titel"], "Dune")

    def test_opzoeken(self):
        resultaat = self.lijst.opzoeken("serie")
        self.assertEqual(len(resultaat), 1)
        self.assertEqual(resultaat[0]["titel"], "Dark")

    def test_verwijderen(self):
        verwijderd = self.lijst.verwijderen("Dune")
        self.assertTrue(verwijderd)
        self.assertEqual(len(self.lijst.items), 2)

    def test_sorteren_op_rating(self):
        hoog_naar_laag = self.lijst.sorteer_op_rating(aflopend=True)
        self.assertEqual([i["rating"] for i in hoog_naar_laag], [9.2, 8.8, 8.5])

        laag_naar_hoog = self.lijst.sorteer_op_rating(aflopend=False)
        self.assertEqual([i["rating"] for i in laag_naar_hoog], [8.5, 8.8, 9.2])

    def test_gemiddelde_rating(self):
        gemiddelde = self.lijst.gemiddelde_rating()
        self.assertAlmostEqual(gemiddelde, (8.5 + 9.2 + 8.8) / 3, places=2)

    def test_opslaan_en_laden_json(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            pad = Path(tmp_dir) / "test_lijst.json"
            self.lijst.opslaan_naar_json(pad)

            nieuwe_lijst = KijkLuisterLijst()
            nieuwe_lijst.laden_van_json(pad)
            self.assertEqual(nieuwe_lijst.items, self.lijst.items)


if __name__ == "__main__":
    unittest.main()