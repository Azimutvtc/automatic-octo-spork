"""python3 -m unittest discover -s claude-global/expertise/simulations. Chaque attendu est calculé à la main."""
import datetime as dt, pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import calculs as c
D = dt.date
class Calculs(unittest.TestCase):
    def test_impot_societes_au_seuil(self):
        self.assertEqual(c.impot_societes(42_500_00)["impot"], 6_375_00); self.assertEqual(c.impot_societes(42_501_00)["impot"], 6_375_25)
        self.assertEqual(c.impot_societes(60_000_00)["impot"], 6_375_00 + 4_375_00); self.assertEqual(c.impot_societes(60_000_00, taux_reduit=False)["impot"], 15_000_00)
        self.assertEqual(c.impot_societes(-5_000_00)["impot"], 0); self.assertEqual(c.impot_societes(42_500_00, mois=6)["impot"], 3_187_50 + 5_312_50)
    def test_tva_redonne_le_ttc(self):
        self.assertEqual(c.depuis_ttc(110_00, 10), (100_00, 10_00)); self.assertEqual(c.depuis_ht(100_00, 20), (120_00, 20_00))
        for ttc in range(1, 3000, 7): self.assertEqual(sum(c.depuis_ttc(ttc, "5.5")), ttc)
    def test_amortissement(self):
        l = c.amortissement_lineaire(12_000_00, 4, D(2026, 7, 1)); self.assertEqual([x["dotation"] for x in l], [1_500_00, 3_000_00, 3_000_00, 3_000_00, 1_500_00]); self.assertEqual(l[-1]["valeur_nette"], 0)
        self.assertEqual([x["dotation"] for x in c.amortissement_lineaire(9_000_00, 3, D(2026, 1, 1))], [3_000_00] * 3)
        for prix in (1, 999, 100_001): self.assertEqual(sum(x["dotation"] for x in c.amortissement_lineaire(prix, 3, D(2026, 3, 17))), prix)
        self.assertEqual(c.amortissement_lineaire(3_600_00, 1, D(2026, 10, 1), (6, 30))[0], {"exercice": D(2027, 6, 30), "dotation": 2_700_00, "valeur_nette": 900_00})
    def test_emprunt(self):
        r = c.emprunt(10_000_00, 6, 12); self.assertEqual(r["mensualite"], 860_66); self.assertEqual(r["lignes"][-1]["reste"], 0); self.assertEqual(sum(x["paye"] for x in r["lignes"]), r["total"]); self.assertEqual(c.emprunt(1_200_00, 0, 12)["interets"], 0)
    def test_seuil(self):
        self.assertEqual(c.seuil_rentabilite(1_000_00, 50_00, 20_00), {"marge_unitaire": 30_00, "ventes": 34, "chiffre_affaires": 1_700_00})
        with self.assertRaises(ValueError): c.seuil_rentabilite(1, 10, 10)
    def test_comparer(self):
        r = {x["option"]: x for x in c.comparer({"A": [-100_00, 60_00, 60_00], "rien": [0, 0, 0]}, 10)}; self.assertEqual(r["A"]["cumul"], 20_00); self.assertEqual(r["A"]["retour_annee"], 2); self.assertEqual(r["A"]["valeur_actuelle"], 4_13)
    def test_tresorerie(self): self.assertEqual(c.tresorerie(100, [50, 0, 300], [80, 100, 0]), {"soldes": [70, -30, 270], "plus_bas": -30, "mois_du_plus_bas": 2})
    def test_delais(self):
        self.assertEqual(c.paques(2027), D(2027, 3, 28)); self.assertEqual(c.paques(2026), D(2026, 4, 5))
        self.assertEqual(c.delai(D(2027, 1, 4), mois=1), D(2027, 2, 4)); self.assertEqual(c.delai(D(2027, 1, 31), mois=1), D(2027, 3, 1))  # 28 février 2027 : un dimanche
        self.assertEqual(c.delai(D(2027, 1, 4), jours=10), D(2027, 1, 14)); self.assertEqual(c.delai(D(2026, 12, 15), jours=10), D(2026, 12, 28))  # Noël, puis samedi et dimanche
        with self.assertRaises(ValueError): c.delai(D(2027, 1, 4))
    def test_jours_francs_et_prescription(self):
        self.assertEqual(c.delai(D(2026, 4, 2), jours=30, francs=True), D(2026, 5, 4))   # exemple officiel : reçu le 2 avril, 31e jour le 3 mai ; en 2026 c'est un dimanche
        self.assertEqual(c.delai(D(2026, 11, 10), jours=30, francs=True), D(2026, 12, 11)); self.assertEqual(c.delai(D(2026, 11, 10), jours=30), D(2026, 12, 10))
        self.assertEqual(c.delai(D(2026, 12, 29), mois=36, prescription=True), D(2029, 12, 29)); self.assertEqual(c.delai(D(2026, 12, 29), mois=36), D(2029, 12, 31))   # un samedi : jamais de report pour une prescription
        with self.assertRaises(ValueError): c.delai(D(2026, 1, 1), mois=1, francs=True)
if __name__ == "__main__": unittest.main()
