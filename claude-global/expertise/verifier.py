"""Contrôle le cabinet : agents, commandes, fiches de connaissances, confidentialité, catalogue. --ecrire refait CATALOGUE.md."""
import json, pathlib, re, sys
ICI = pathlib.Path(__file__).resolve().parent; RACINE = ICI.parent
EXIGES = """coordinateur-expertise gestionnaire-dossiers chercheur-documentaire avocat-affaires avocat-societes avocat-contrats avocat-procedures-collectives avocat-droit-social avocat-droit-famille avocat-droit-penal avocat-immobilier avocat-assurances avocat-international avocat-numerique avocat-contentieux expert-comptable fiscaliste-particuliers fiscaliste-entreprises fiscaliste-international specialiste-tva specialiste-paie auditeur-comptable directeur-financier controleur-gestion analyste-financier expert-patrimonial specialiste-financements specialiste-restructuration analyste-risques consultant-strategie contre-expert verificateur-sources verificateur-calculs auditeur-conformite dpo redacteur-juridique producteur-documents""".split()
COMMANDES = "expertise-complete juridique comptabilite fiscalite finance patrimoine audit contrat contentieux optimisation simulation contre-expertise sources risques veille dossier decision consultation".split()
OUTILS = {"Agent", "Read", "Grep", "Glob", "Bash", "Edit", "Write", "WebSearch", "WebFetch"}
CHAMPS = ["Juridiction", "Source", "Vérifié le", "Valable", "Fiabilité"]; PARTIES = ["La règle", "Conditions", "Exceptions et limites", "Historique"]
FUITES = {"adresse e-mail": r"[\w.+-]+@[\w-]+\.\w{2,}", "téléphone": r"(?<!\d)0[1-9](?:[ .]?\d{2}){4}(?!\d)", "IBAN": r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){4,}", "SIRET": r"(?<!\d)\d{3} ?\d{3} ?\d{3} ?\d{5}(?!\d)"}
fautes: list[str] = []
def entete(f: pathlib.Path) -> tuple[dict, str]:
    m = re.match(r"---\n(.*?)\n---\n(.*)", f.read_text(), re.S)
    if not m: fautes.append(f"{f.name} : en-tête absent"); return {}, f.read_text()
    return {k.strip(): v.strip().strip('"') for k, v in (l.split(":", 1) for l in m[1].splitlines() if ":" in l)}, m[2]
agents = {}
for f in sorted((RACINE / "agents").rglob("*.md")):
    e, corps = entete(f); nom = e.get("name")
    if nom in agents: fautes.append(f"{nom} : nom en double")
    agents[nom] = (e, corps, f)
    if not e.get("description"): fautes.append(f"{f.name} : description absente")
    if f.parent.name != "cabinet": continue
    if nom != f.stem: fautes.append(f"{f.name} : nom différent du fichier")
    for p in ("Mission", "Matières", "Méthode", "Sources de référence", "Limites", "Ce que tu rends"):
        if f"## {p}\n" not in corps: fautes.append(f"{nom} : partie « {p} » absente")
    if "METHODE.md" not in corps: fautes.append(f"{nom} : ne renvoie pas à la méthode")
    if inconnus := {x.strip() for x in e.get("tools", "").split(",")} - OUTILS: fautes.append(f"{nom} : outils inconnus {inconnus}")
fautes += [f"agent demandé absent : {n}" for n in EXIGES if n not in agents]
for f in (RACINE / "agents" / "cabinet").glob("*.md"):
    for cite in re.findall(r"`([a-z]+(?:-[a-z]+)+)`", f.read_text()):
        if cite not in agents and cite not in {"general-purpose"}: fautes.append(f"{f.stem} : cite un agent inconnu, {cite}")
fautes += [f"commande absente : /{n}" for n in COMMANDES if not (RACINE / "commands" / f"{n}.md").exists()]
if not (RACINE / "skills" / "expertise" / "SKILL.md").exists(): fautes.append("compétence expertise absente")
fiches = [f for f in (ICI / "connaissances").rglob("*.md") if f.name != "README.md"]
for f in fiches:
    t = f.read_text()
    fautes += [f"{f.name} : champ « {c} » absent" for c in CHAMPS if not re.search(rf"^- {c} : \S", t, re.M)] + [f"{f.name} : partie « {p} » absente" for p in PARTIES if f"## {p}\n" not in t]
    if not re.search(r"^- Source : .*\]\(https://", t, re.M): fautes.append(f"{f.name} : source sans lien")
    if not re.search(r"^- Vérifié le : \d\d/\d\d/20\d\d", t, re.M): fautes.append(f"{f.name} : date de vérification illisible")
for f in [*ICI.rglob("*"), *(RACINE / "agents" / "cabinet").glob("*"), *(RACINE / "commands").glob("*"), *(RACINE / "skills").rglob("*")]:
    if f.suffix in {".md", ".py", ".json"} and f.name != "verifier.py":
        fautes += [f"{f.name} : {quoi} trouvé, donnée personnelle possible" for quoi, r in FUITES.items() if re.search(r, f.read_text())]
        if re.search(r"\b(TODO|À COMPLÉTER|lorem)\b", f.read_text()): fautes.append(f"{f.name} : texte à compléter")
if (ICI / "dossiers").exists(): fautes.append("un dossier « dossiers » existe dans le dépôt : les dossiers réels vont ailleurs")
json.loads((ICI / "simulations" / "parametres.json").read_text())
GROUPES = [("Coordination", ["coordinateur-expertise", "gestionnaire-dossiers", "chercheur-documentaire"]), ("Droit", [n for n in EXIGES if n.startswith("avocat-")]), ("Comptabilité et fiscalité", EXIGES[15:22]), ("Finance et stratégie", EXIGES[22:30]), ("Contrôle et production", EXIGES[30:])]
cat = "# Catalogue des spécialistes\n\nFabriqué par `verifier.py --ecrire` depuis les agents. Ne pas modifier à la main.\n"
for titre, noms in GROUPES: cat += f"\n## {titre}\n" + "".join(f"- `{n}` : {agents[n][0]['description']}\n" for n in noms if n in agents)
cat += "\n## Agents techniques qui complètent le cabinet sur un projet logiciel\n" + "".join(f"- `{n}` : {agents[n][0]['description']}\n" for n in ("expert-comptabilite", "expert-fiscalite", "expert-financier", "expert-conformite", "expert-rgpd", "expert-paiements", "auditeur-independant") if n in agents)
c = ICI / "CATALOGUE.md"
if "--ecrire" in sys.argv: c.write_text(cat)
elif not c.exists() or c.read_text() != cat: fautes.append("CATALOGUE.md n'est plus à jour : relance avec --ecrire")
print("\n".join(fautes) or f"Cabinet contrôlé : {sum(n in agents for n in EXIGES)} spécialistes, {len(COMMANDES) + 1} commandes, {len(fiches)} fiches de connaissances."); sys.exit(bool(fautes))
