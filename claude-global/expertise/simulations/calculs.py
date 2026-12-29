"""Calculs du cabinet : montants en centimes entiers, taux en Decimal, arrondi au centime le plus proche.

En ligne de commande : python3 calculs.py is 60000 ; python3 calculs.py delai 2027-01-04 --mois 1 ; python3 calculs.py --aide
Les taux viennent de parametres.json, avec leur source et leur date : revérifie-les avant une décision.
"""
import argparse, calendar, datetime as dt, json, pathlib
from decimal import Decimal, ROUND_HALF_UP

PARAMETRES = json.loads((pathlib.Path(__file__).parent / "parametres.json").read_text())
def rond(x) -> int: return int(Decimal(x).quantize(Decimal(1), ROUND_HALF_UP))
def centimes(euros) -> int: return rond(Decimal(str(euros).replace(" ", "").replace(",", ".")) * 100)
def euros(c: int) -> str:
    s = f"{abs(c) // 100:,}".replace(",", " ") + f",{abs(c) % 100:02d} €"
    return ("-" if c < 0 else "") + s

# ---------- TVA ----------
def depuis_ttc(ttc: int, taux) -> tuple[int, int]:
    """(HT, TVA) ; la somme redonne toujours le TTC."""
    ht = rond(Decimal(ttc) / (1 + Decimal(str(taux)) / 100)); return ht, ttc - ht
def depuis_ht(ht: int, taux) -> tuple[int, int]:
    tva = rond(Decimal(ht) * Decimal(str(taux)) / 100); return ht + tva, tva

# ---------- Impôt sur les sociétés ----------
def impot_societes(benefice: int, taux_reduit: bool = True, mois: int = 12, p: dict | None = None) -> dict:
    """Le plafond du taux réduit suit la durée de l'exercice. Une perte ne donne aucun impôt."""
    p = p or PARAMETRES["impot_societes"]
    if not 1 <= mois <= 24: raise ValueError("Durée de l'exercice : de 1 à 24 mois.")
    base = max(0, benefice); plafond = rond(Decimal(p["plafond_reduit_euros"] * 100) * mois / 12) if taux_reduit else 0
    bas = min(base, plafond); haut = base - bas
    a = rond(Decimal(bas) * Decimal(str(p["taux_reduit"])) / 100); b = rond(Decimal(haut) * Decimal(str(p["taux_normal"])) / 100)
    return {"base": base, "au_taux_reduit": bas, "au_taux_normal": haut, "impot": a + b, "reste": benefice - a - b}

# ---------- Amortissement et emprunt ----------
def amortissement_lineaire(prix: int, annees: int, mise_en_service: dt.date, cloture: tuple[int, int] = (12, 31)) -> list[dict]:
    """Prorata en jours sur une année de 360 jours ; la dernière annuité solde le bien."""
    if annees < 1 or prix < 0: raise ValueError("Prix positif et au moins une année.")
    m, j = cloture; fin = dt.date(mise_en_service.year, m, min(j, calendar.monthrange(mise_en_service.year, m)[1]))
    if fin < mise_en_service: fin = dt.date(fin.year + 1, m, min(j, calendar.monthrange(fin.year + 1, m)[1]))
    jours = (fin.year - mise_en_service.year) * 360 + (fin.month - mise_en_service.month) * 30 + (30 if fin.day == calendar.monthrange(fin.year, fin.month)[1] else min(fin.day, 30)) - min(mise_en_service.day, 30) + 1
    annuite, reste, lignes = Decimal(prix) / annees, prix, []
    while reste > 0:
        d = min(reste, rond(annuite * jours / 360 if not lignes else annuite)); reste -= d
        lignes.append({"exercice": fin, "dotation": d, "valeur_nette": reste}); fin = dt.date(fin.year + 1, m, min(j, calendar.monthrange(fin.year + 1, m)[1]))
        if len(lignes) >= annees + 1 and reste: lignes[-1]["dotation"] += reste; lignes[-1]["valeur_nette"] = 0; reste = 0
    return lignes
def emprunt(capital: int, taux_annuel, mois: int) -> dict:
    """Mensualités constantes ; la dernière solde l'emprunt au centime."""
    t = Decimal(str(taux_annuel)) / 1200; m = rond(Decimal(capital) / mois) if t == 0 else rond(Decimal(capital) * t / (1 - (1 + t) ** -mois))
    reste, interets, lignes = capital, 0, []
    for k in range(1, mois + 1):
        i = rond(Decimal(reste) * t); paye = reste + i if k == mois else m; reste -= paye - i; interets += i; lignes.append({"rang": k, "paye": paye, "interets": i, "reste": reste})
    return {"mensualite": m, "interets": interets, "total": capital + interets, "lignes": lignes}

# ---------- Décider ----------
def seuil_rentabilite(charges_fixes: int, prix_vente: int, cout_variable: int) -> dict:
    marge = prix_vente - cout_variable
    if marge <= 0: raise ValueError("Chaque vente perd de l'argent : aucun volume n'est rentable.")
    n = -(-charges_fixes // marge); return {"marge_unitaire": marge, "ventes": n, "chiffre_affaires": n * prix_vente}
def comparer(options: dict[str, list[int]], taux_actualisation=0) -> list[dict]:
    """Flux par année, le premier étant le départ (année 0). Rend le cumul, la valeur actuelle et l'année où le cumul devient positif."""
    r = Decimal(str(taux_actualisation)) / 100; sortie = []
    for nom, flux in options.items():
        cumul, retour = 0, None
        for k, f in enumerate(flux):
            cumul += f
            if cumul < 0: retour = None
            elif retour is None: retour = k
        sortie.append({"option": nom, "cumul": cumul, "valeur_actuelle": rond(sum(Decimal(f) / (1 + r) ** k for k, f in enumerate(flux))), "retour_annee": retour})
    return sorted(sortie, key=lambda x: -x["valeur_actuelle"])
def tresorerie(depart: int, encaissements: list[int], decaissements: list[int]) -> dict:
    solde, soldes = depart, []
    for e, d in zip(encaissements, decaissements, strict=True): solde += e - d; soldes.append(solde)
    bas = min(range(len(soldes)), key=soldes.__getitem__); return {"soldes": soldes, "plus_bas": soldes[bas], "mois_du_plus_bas": bas + 1}

# ---------- Délais de procédure ----------
def paques(a: int) -> dt.date:
    g = a % 19; c, d = divmod(a, 100); h = (c - c // 4 - (8 * c + 13) // 25 + 19 * g + 15) % 30; i = h - h // 28 * (1 - h // 28 * (29 // (h + 1)) * ((21 - g) // 11))
    j = (a + a // 4 + i + 2 - c + c // 4) % 7; e = i - j; m = 3 + (e + 40) // 44; return dt.date(a, m, e + 28 - 31 * (m // 4))
def feries(a: int) -> set[dt.date]:
    """Jours fériés légaux, sans ceux d'Alsace-Moselle ni d'outre-mer."""
    p = paques(a); return {dt.date(a, *x) for x in ((1, 1), (5, 1), (5, 8), (7, 14), (8, 15), (11, 1), (11, 11), (12, 25))} | {p + dt.timedelta(k) for k in (1, 39, 50)}
def delai(depart: dt.date, jours: int = 0, mois: int = 0, francs: bool = False, prescription: bool = False) -> dt.date:
    """Articles 640 à 642 du Code de procédure civile : le jour de l'acte ne compte pas en jours ; en mois, même quantième ou dernier jour ;
    un délai qui finit un samedi, un dimanche ou un jour férié va au premier jour ouvrable. D'autres procédures comptent autrement.
    francs : ni le premier ni le dernier jour ne comptent, donc un jour de plus (réponse à une proposition de rectification fiscale).
    prescription : durée pour agir en justice ; aucun report au jour ouvrable, la date rendue est la plus prudente."""
    if bool(jours) == bool(mois) or jours < 0 or mois < 0: raise ValueError("Donne des jours ou des mois, pas les deux.")
    if francs and (mois or prescription): raise ValueError("Des jours francs se comptent en jours, et jamais avec une prescription.")
    jours += francs
    if mois:
        k = depart.month - 1 + mois; a, m = depart.year + k // 12, k % 12 + 1; fin = dt.date(a, m, min(depart.day, calendar.monthrange(a, m)[1]))
    else: fin = depart + dt.timedelta(jours)
    while not prescription and (fin.weekday() >= 5 or fin in feries(fin.year)): fin += dt.timedelta(1)
    return fin

def principal(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, add_help=False); p.add_argument("--aide", action="help", help="cette aide"); s = p.add_subparsers(dest="quoi", required=True)
    x = s.add_parser("is", help="impôt sur les sociétés"); x.add_argument("benefice"); x.add_argument("--sans-taux-reduit", action="store_true"); x.add_argument("--mois", type=int, default=12)
    x = s.add_parser("tva", help="HT et TVA depuis un TTC"); x.add_argument("ttc"); x.add_argument("taux")
    x = s.add_parser("emprunt", help="mensualité et intérêts"); x.add_argument("capital"); x.add_argument("taux"); x.add_argument("mois", type=int)
    x = s.add_parser("seuil", help="seuil de rentabilité"); x.add_argument("charges_fixes"); x.add_argument("prix"); x.add_argument("cout")
    x = s.add_parser("delai", help="fin d'un délai : procédure civile, jours francs ou prescription"); x.add_argument("depart", type=dt.date.fromisoformat); x.add_argument("--jours", type=int, default=0); x.add_argument("--mois", type=int, default=0); x.add_argument("--francs", action="store_true"); x.add_argument("--prescription", action="store_true")
    x = s.add_parser("amortissement", help="linéaire, clôture au 31 décembre"); x.add_argument("prix"); x.add_argument("annees", type=int); x.add_argument("debut", type=dt.date.fromisoformat)
    a = p.parse_args(argv)
    if a.quoi == "is":
        r = impot_societes(centimes(a.benefice), not a.sans_taux_reduit, a.mois); i = PARAMETRES["impot_societes"]; print(f"Impôt : {euros(r['impot'])} ({euros(r['au_taux_reduit'])} à {i['taux_reduit']} %, {euros(r['au_taux_normal'])} à {i['taux_normal']} %)\nTaux vérifiés le {i['verifie_le']} : {i['source']}")
    elif a.quoi == "tva": ht, t = depuis_ttc(centimes(a.ttc), a.taux.replace(",", ".")); print(f"HT {euros(ht)}, TVA {euros(t)}")
    elif a.quoi == "emprunt": r = emprunt(centimes(a.capital), a.taux.replace(",", "."), a.mois); print(f"Mensualité {euros(r['mensualite'])}, intérêts {euros(r['interets'])}, total {euros(r['total'])}, hors assurance")
    elif a.quoi == "seuil": r = seuil_rentabilite(*(centimes(v) for v in (a.charges_fixes, a.prix, a.cout))); print(f"{r['ventes']} ventes, soit {euros(r['chiffre_affaires'])}")
    elif a.quoi == "delai": print(delai(a.depart, a.jours, a.mois, a.francs, a.prescription).strftime("%d/%m/%Y"))
    else:
        for l in amortissement_lineaire(centimes(a.prix), a.annees, a.debut): print(l["exercice"].strftime("%d/%m/%Y"), euros(l["dotation"]), "reste", euros(l["valeur_nette"]))
if __name__ == "__main__": principal()
