# -*- coding: utf-8 -*-
"""Génère l'arborescence cible et le plan de maillage du cocon transformation.
Modèle du surfeur raisonnable : liens en corps de page, ancres exactes et contiguës,
jamais neutres, jamais répétées vers une même cible."""
import json, collections, itertools, sys, re

GELEES = {"agroalimentaire/charcutier", "migration-as400"}

# ---------- niveau 1 et 2 : ce qui existe ou est deja planifie ----------
MERES = {
 "agroalimentaire":  ("erp agroalimentaire", "existe"),
 "fonctionnalites":  ("fonctionnalites erp agroalimentaire", "existe"),
}
GUIDES = {
 "agroalimentaire/guide":  ("choisir un erp agroalimentaire", "roadmap bloquee"),
 "fonctionnalites/guide":  ("choisir les fonctionnalites d'un erp agroalimentaire", "roadmap bloquee"),
}
# fonctions de transformation, niveau 2
FONCTIONS = {
 "fonctionnalites/cout-de-revient":                  ("logiciel calcul prix de revient", "A CREER", 1015),
 "fonctionnalites/fabrication":                      ("logiciel gestion de production agroalimentaire", "existe", 349),
 "fonctionnalites/conditionnement-pesage":           ("logiciel de conditionnement", "A CREER", 118),
 "fonctionnalites/planification-production-erp":     ("logiciel planification fabrication alimentaire", "existe", 117),
 "fonctionnalites/tracabilite-alimentaire":          ("logiciel tracabilite alimentaire", "existe", 104),
 "fonctionnalites/gestion-recettes-multi-sites":     ("erp gestion recettes multi-sites", "A CREER", 62),
 "fonctionnalites/qualite":                          ("logiciel qualite agroalimentaire", "A CREER", 9),
 "fonctionnalites/gestion-rendement-matiere-logiciel":("logiciel calcul rendement", "existe", 6),
}

# ---------- niveau 3 : sous-fonctions propres au metier ----------
# metier -> [(slug, requete visee, fonction mere de rattachement)]
METIERS = collections.OrderedDict([
 ("agroalimentaire/viande", [
   ("decoupe-piecage",      "logiciel gestion de la decoupe",        "fonctionnalites/fabrication"),
   ("rendement-carcasse",   "logiciel rendement carcasse",           "fonctionnalites/gestion-rendement-matiere-logiciel"),
   ("tracabilite-carcasse", "logiciel tracabilite carcasse",         "fonctionnalites/tracabilite-alimentaire"),
 ]),
 ("agroalimentaire/industrie-laitiere", [
   ("collecte-litrage",     "logiciel collecte de lait",             "fonctionnalites/fabrication"),
   ("rendement-fromager",   "logiciel rendement fromager",           "fonctionnalites/gestion-rendement-matiere-logiciel"),
 ]),
 ("agroalimentaire/fromager", [
   ("affinage",             "logiciel gestion de l'affinage",        "fonctionnalites/fabrication"),
   ("cahier-des-charges-aop","logiciel cahier des charges aop",      "fonctionnalites/qualite"),
 ]),
 ("agroalimentaire/boulanger", [
   ("freinte-perte-four",   "logiciel calcul de freinte",            "fonctionnalites/gestion-rendement-matiere-logiciel"),
   ("prix-de-revient-piece","logiciel prix de revient a la piece",   "fonctionnalites/cout-de-revient"),
   ("fournee-invendus",     "logiciel gestion des fournees",         "fonctionnalites/planification-production-erp"),
 ]),
 ("agroalimentaire/patissier", [
   ("fiches-techniques",    "logiciel fiches techniques patisserie", "fonctionnalites/gestion-recettes-multi-sites"),
 ]),
 ("agroalimentaire/chocolatier", [
   ("temperage-enrobage",   "logiciel gestion du temperage",         "fonctionnalites/fabrication"),
   ("tracabilite-feves",    "logiciel tracabilite des feves de cacao","fonctionnalites/tracabilite-alimentaire"),
 ]),
 ("agroalimentaire/glacier", [
   ("mix-pasteurisation",   "logiciel gestion du mix glacier",       "fonctionnalites/fabrication"),
   ("foisonnement",         "logiciel calcul du foisonnement",       "fonctionnalites/gestion-rendement-matiere-logiciel"),
 ]),
 ("agroalimentaire/torrefacteur", [
   ("profils-torrefaction", "logiciel profils de torrefaction",      "fonctionnalites/fabrication"),
   ("perte-torrefaction",   "logiciel perte a la torrefaction",      "fonctionnalites/gestion-rendement-matiere-logiciel"),
 ]),
 ("agroalimentaire/conserverie", [
   ("baremes-sterilisation","logiciel baremes de sterilisation",     "fonctionnalites/qualite"),
   ("tracabilite-autoclave","logiciel tracabilite par autoclave",    "fonctionnalites/tracabilite-alimentaire"),
 ]),
 ("agroalimentaire/plats-cuisines-industriels", [
   ("formulation",          "logiciel formulation agroalimentaire",  "fonctionnalites/gestion-recettes-multi-sites"),
   ("liaison-froide-dlc",   "logiciel gestion de la liaison froide", "fonctionnalites/qualite"),
 ]),
 ("agroalimentaire/produits-de-la-mer", [
   ("rendement-filet",      "logiciel rendement de filetage",        "fonctionnalites/gestion-rendement-matiere-logiciel"),
   ("tracabilite-navire",   "logiciel tracabilite navire et zone fao","fonctionnalites/tracabilite-alimentaire"),
 ]),
 ("agroalimentaire/poissonnier", [
   ("achat-maree",          "logiciel achat a la maree",             "fonctionnalites/fabrication"),
 ]),
 ("agroalimentaire/fruits-et-legumes", [
   ("agreage-calibrage",    "logiciel agreage et calibrage",         "fonctionnalites/qualite"),
   ("quatrieme-gamme",      "logiciel 4eme gamme",                   "fonctionnalites/fabrication"),
 ]),
 ("agroalimentaire/maraicher", [
   ("tracabilite-parcelle", "logiciel tracabilite parcellaire",      "fonctionnalites/tracabilite-alimentaire"),
 ]),
 ("agroalimentaire/brasseur", [
   ("brassage-cuverie",     "logiciel gestion de cuverie",           "fonctionnalites/fabrication"),
   ("drm-accises",          "logiciel drm et droits d'accises",      "fonctionnalites/qualite"),
 ]),
])

# ---------- banques d'ancres, une par source, jamais repetee ----------
ANCRES_MERE_AGRO = ["ERP agroalimentaire", "logiciel agroalimentaire", "ERP pour l'agroalimentaire",
 "notre ERP agroalimentaire", "solution ERP agroalimentaire", "ERP metier agroalimentaire",
 "logiciel ERP agroalimentaire", "ERP dedie a l'agroalimentaire", "plateforme ERP agroalimentaire",
 "ERP des industries alimentaires", "ERP de l'agroalimentaire", "ERP specialise agroalimentaire",
 "logiciel de gestion agroalimentaire", "ERP agro", "ERP filiere agroalimentaire",
 "ERP pour industriels de l'agroalimentaire", "ERP agroalimentaire sur mesure",
 "ERP agroalimentaire en SaaS", "ERP agroalimentaire pour PME", "ERP agroalimentaire cloud",
 "ERP du secteur agroalimentaire", "ERP pour la transformation alimentaire",
 "ERP des PME agroalimentaires", "ERP agroalimentaire francais", "ERP agroalimentaire complet",
 "ERP de la filiere alimentaire", "ERP agroalimentaire modulaire", "ERP agroalimentaire agile",
 "ERP agroalimentaire integre", "ERP agroalimentaire par metier", "ERP pour l'industrie alimentaire",
 "ERP de production alimentaire", "ERP agroalimentaire et tracabilite", "ERP agroalimentaire multi-sites",
 "ERP agroalimentaire pour TPE et PME", "ERP agroalimentaire reconnu",
]
def pool(base, variantes):
    return [base] + [v for v in variantes]

ANCRES_FONCTION = {
 "fonctionnalites/cout-de-revient": pool("calcul du prix de revient",
   ["prix de revient industriel", "coût de revient produit", "calcul du coût de revient",
    "prix de revient par produit", "pilotage du coût de revient", "coût matière",
    "suivi du coût de revient", "coût de revient en production", "prix de revient en atelier",
    "calcul du coût matière", "coût de revient par recette", "coût de revient par lot",
    "analyse du coût de revient", "prix de revient et marge", "coût de revient a la piece",
    "maîtrise du coût de revient", "coût de revient en temps reel", "coût de production"]),
 "fonctionnalites/fabrication": pool("gestion de production",
   ["gestion de production agroalimentaire", "logiciel de fabrication", "pilotage de la fabrication",
    "gestion de la fabrication", "GPAO agroalimentaire", "production en atelier",
    "suivi de production", "ordres de fabrication", "gestion des ateliers",
    "production agroalimentaire", "module de production", "fabrication alimentaire",
    "pilotage d'atelier", "production industrielle alimentaire", "gestion des lancements",
    "suivi d'atelier", "fabrication en agroalimentaire", "gestion de production industrielle"]),
 "fonctionnalites/tracabilite-alimentaire": pool("traçabilité alimentaire",
   ["traçabilité des lots", "traçabilité ascendante et descendante", "traçabilité produit",
    "gestion de la traçabilité", "traçabilité par lot", "traçabilité en agroalimentaire",
    "suivi des lots", "traçabilité et rappels", "traçabilité amont et aval",
    "traçabilité des matières premières", "traçabilité reglementaire", "traçabilité des DLC",
    "traçabilité de bout en bout", "traçabilité industrielle", "traçabilité des numeros de lot",
    "traçabilité complete", "traçabilité sanitaire", "traçabilité des flux"]),
 "fonctionnalites/gestion-rendement-matiere-logiciel": pool("rendement matière",
   ["calcul du rendement", "suivi du rendement matière", "rendement de transformation",
    "pilotage du rendement", "rendement en production", "analyse du rendement",
    "rendement par operation", "rendement reel contre theorique", "mesure du rendement",
    "rendement d'atelier", "rendement matière premiere", "ecarts de rendement",
    "rendement de fabrication", "rendement par lot", "suivi des pertes",
    "rendement et freintes", "controle du rendement", "rendement industriel"]),
 "fonctionnalites/qualite": pool("qualité agroalimentaire",
   ["contrôle qualité alimentaire", "gestion de la qualité", "plans de contrôle qualité",
    "non-conformités", "qualité en production", "contrôle qualité produit",
    "gestion des non-conformités", "auto-contrôles", "qualité et conformité",
    "contrôle qualité en atelier", "assurance qualité agroalimentaire", "conformité produit",
    "qualité des matières premières", "contrôles libératoires", "qualité et reglementaire",
    "pilotage de la qualité", "qualité industrielle alimentaire", "controles qualite"]),
 "fonctionnalites/gestion-recettes-multi-sites": pool("gestion des recettes",
   ["recettes multi-sites", "nomenclatures de production", "fiches techniques produit",
    "formulation produit", "gestion des nomenclatures", "recettes et formulations",
    "bibliotheque de recettes", "nomenclatures multi-niveaux", "recettes industrielles",
    "fiches recettes", "formulation et nomenclatures", "gestion des formules",
    "recettes et variantes", "specifications produit", "recettes par site",
    "nomenclatures alimentaires", "gestion des gammes", "recettes de fabrication"]),
 "fonctionnalites/planification-production-erp": pool("planification de production",
   ["ordonnancement de production", "planning de fabrication", "planification d'atelier",
    "ordonnancement d'atelier", "planification de la fabrication", "plan de production",
    "planification industrielle", "ordonnancement des ordres de fabrication",
    "planning de production", "planification des capacites", "lissage de charge",
    "planification a capacite finie", "ordonnancement fin", "planification des lancements",
    "calendrier de production", "planification multi-sites", "ordonnancement agroalimentaire",
    "planification de la demande"]),
 "fonctionnalites/conditionnement-pesage": pool("conditionnement et pesage",
   ["gestion du conditionnement", "pesage en production", "pesage et etiquetage",
    "conditionnement industriel", "pesage au poids variable", "lignes de conditionnement",
    "pesage automatique", "conditionnement alimentaire", "pesage et tracabilite",
    "gestion du pesage", "conditionnement par format", "pesage des produits finis",
    "conditionnement et palettisation", "pesage en atelier", "conditionnement multi-formats",
    "pesage et facturation au poids", "conditionnement a facon", "pesage et controle"]),
}

# ============ construction des pages ============
pages = {}   # chemin -> dict
for c, (req, etat) in MERES.items():
    pages[c] = {"chemin": c, "niveau": 1, "role": "mere", "requete": req, "etat": etat, "parent": None}
for c, (req, etat) in GUIDES.items():
    pages[c] = {"chemin": c, "niveau": 2, "role": "guide", "requete": req, "etat": etat,
                "parent": c.rsplit("/", 1)[0]}
for c, (req, etat, imp) in FONCTIONS.items():
    pages[c] = {"chemin": c, "niveau": 2, "role": "fonction", "requete": req, "etat": etat,
                "impressions": imp, "parent": "fonctionnalites"}
for m, sous in METIERS.items():
    if m not in pages:
        pages[m] = {"chemin": m, "niveau": 2, "role": "metier",
                    "requete": "erp " + m.split("/")[-1].replace("-", " "),
                    "etat": "GELEE" if m in GELEES else "existe", "parent": "agroalimentaire"}
    for slug, req, fonc in sous:
        c = m + "/" + slug
        pages[c] = {"chemin": c, "niveau": 3, "role": "sous-fonction metier", "requete": req,
                    "etat": "A CREER", "parent": m, "fonction": fonc}

# ============ plan de maillage, modele du surfeur raisonnable ============
liens = []          # (source, cible, ancre, raison, emplacement)
compteur = collections.defaultdict(int)   # cible -> index d'ancre deja servi

def ancre(cible):
    """Retourne une ancre jamais encore utilisee vers cette cible."""
    if cible == "agroalimentaire":
        banque = ANCRES_MERE_AGRO
    elif cible == "agroalimentaire/guide":
        banque = ["choisir un ERP agroalimentaire", "guide de choix d'un ERP agroalimentaire",
          "comment choisir son ERP agroalimentaire", "criteres de choix d'un ERP agroalimentaire",
          "bien choisir son ERP agroalimentaire", "guide d'achat ERP agroalimentaire",
          "methode de choix d'un ERP agro", "choisir son logiciel agroalimentaire",
          "selectionner un ERP agroalimentaire", "cahier des charges ERP agroalimentaire",
          "comparer les ERP agroalimentaires", "demarche de choix d'un ERP",
          "etapes du choix d'un ERP agroalimentaire", "guide ERP pour l'agroalimentaire",
          "choix d'un ERP de transformation", "choisir un ERP metier",
          "reussir le choix de son ERP", "guide du choix d'un ERP alimentaire",
          "preparer le choix de son ERP", "evaluer un ERP agroalimentaire",
          "bien cadrer son projet ERP", "questions a poser a un editeur d'ERP",
          "grille de comparaison des ERP", "choisir entre plusieurs ERP agroalimentaires",
          "choix d'ERP en agroalimentaire", "trancher entre deux ERP",
          "guide pour choisir un ERP agro", "selection d'un ERP agroalimentaire",
          "notre guide de choix", "la methode de choix d'un ERP"]
    elif cible == "fonctionnalites/guide":
        banque = ["choisir les fonctionnalites de son ERP", "quelles fonctionnalites pour un ERP agroalimentaire",
          "guide des fonctionnalites ERP", "fonctionnalites indispensables d'un ERP agroalimentaire",
          "quelles fonctions ERP retenir", "cadrer les fonctionnalites de son ERP",
          "modules ERP agroalimentaire a retenir", "prioriser les fonctionnalites de son ERP",
          "guide des modules ERP", "fonctionnalites a exiger d'un ERP agroalimentaire",
          "perimetre fonctionnel d'un ERP agro", "choisir ses modules ERP"]
    elif cible == "fonctionnalites":
        banque = ["fonctionnalites de l'ERP agroalimentaire", "les modules de l'ERP",
          "toutes les fonctionnalites", "le perimetre fonctionnel", "les modules ERP agroalimentaire",
          "fonctionnalites ERP", "nos fonctionnalites agroalimentaires", "le detail des modules",
          "les fonctions de l'ERP", "couverture fonctionnelle de l'ERP",
          "les fonctionnalites par metier", "l'ensemble des modules"]
    elif cible in ANCRES_FONCTION:
        banque = ANCRES_FONCTION[cible]
    else:
        base = pages[cible]["requete"]
        # le sujet nu, sans le mot « logiciel », pour varier sans devenir neutre
        nu = re.sub(r"^(logiciel|erp)\s+", "", base)
        met = pages[cible]["parent"].split("/")[-1].replace("-", " ")
        banque = [
            base,
            nu,
            "gestion " + ("de " if not nu.startswith(("de ", "du ", "des ", "l'", "a ")) else "") + nu,
            base + " agroalimentaire",
            nu + " en atelier",
            nu + " industriel",
            base + " en " + met,
            nu + " par lot",
            "suivi " + ("du " if not nu.startswith(("de ", "du ", "des ", "l'")) else "") + nu,
            "pilotage " + ("du " if not nu.startswith(("de ", "du ", "des ", "l'")) else "") + nu,
            nu + " pour " + met,
            base + " pour PME",
            nu + " multi-sites",
            "module " + nu,
            nu + " en production",
            base + " sur mesure",
            nu + " et tracabilite",
            "notre " + base,
            nu + " en temps reel",
            base + " cloud",
        ]
    i = compteur[cible]; compteur[cible] += 1
    if i >= len(banque):
        raise SystemExit(f"BANQUE EPUISEE pour {cible} : il faut {i+1} ancres distinctes")
    return banque[i]

def pose(src, cible, raison, emplacement):
    if src in GELEES:
        return  # Regle 0 : la page gelee n'emet aucun lien nouveau
    liens.append({"source": src, "cible": cible, "ancre": ancre(cible),
                  "raison": raison, "emplacement": emplacement})

# -- chaque sous-fonction metier : remonte, traverse, croise --
sousf = [p for p in pages.values() if p["niveau"] == 3]
par_fonction = collections.defaultdict(list)
for p in sousf: par_fonction[p["fonction"]].append(p["chemin"])

for p in sousf:
    c, m, f = p["chemin"], p["parent"], p["fonction"]
    pose(c, m, "remontee vers la page metier", "premier tiers, contigu")
    pose(c, f, "remontee vers la fonction generique", "premier tiers, contigu")
    pose(c, "agroalimentaire", "remontee vers la mere de filiere", "dernier tiers")
    pose(c, "agroalimentaire/guide", "remontee vers le guide de la filiere", "dernier tiers")
    freres = [x[0] for x in METIERS[m] if m + "/" + x[0] != c]
    for fr in freres[:2]:
        pose(c, m + "/" + fr, "lien lateral vers une soeur du meme metier", "corps, contigu")
    cousins = [x for x in par_fonction[f] if x != c and pages[x]["parent"] != m]
    for co in cousins[:3]:
        pose(c, co, "croisement : meme fonction, autre metier", "corps, contigu")

# -- chaque page metier descend vers ses sous-fonctions --
for m, sous in METIERS.items():
    for slug, _, _ in sous:
        pose(m, m + "/" + slug, "descente vers la sous-fonction metier", "corps, contigu")

# -- chaque fonction remonte vers sa mere et son guide --
for f in FONCTIONS:
    pose(f, "fonctionnalites", "remontee vers la mere des fonctionnalites", "premier tiers, contigu")
    pose(f, "fonctionnalites/guide", "remontee vers le guide des fonctionnalites", "dernier tiers")

# -- conditionnement et pesage : pas d'enfant, il traverse vers les metiers concernes --
for m in ["agroalimentaire/fruits-et-legumes", "agroalimentaire/plats-cuisines-industriels",
          "agroalimentaire/viande"]:
    pose("fonctionnalites/conditionnement-pesage", m,
         "traversee : metier qui conditionne", "section par metier")

# -- chaque fonction descend vers ses declinaisons metier (max 6) --
for f, enfants in par_fonction.items():
    for e in enfants[:6]:
        pose(f, e, "descente : declinaison metier de la fonction", "section par metier")

# -- les guides distribuent --
for g, cible_role in [("agroalimentaire/guide", "metier"), ("fonctionnalites/guide", "fonction")]:
    for p in pages.values():
        if p["role"] == cible_role and p["niveau"] == 2 and p["chemin"] not in GELEES:
            pose(g, p["chemin"], "guide intermediaire : une section par page", "une section par cible")

# ============ verifications ============
err = []
par_cible = collections.defaultdict(list)
for l in liens: par_cible[l["cible"]].append(l["ancre"])
for cible, anc in par_cible.items():
    if len(anc) != len(set(anc)):
        err.append(f"ANCRE REPETEE vers {cible}")
emis = collections.Counter(l["source"] for l in liens)
recus = collections.Counter(l["cible"] for l in liens)
orphelines = [c for c in pages if recus[c] == 0]

print("=" * 108)
print("COCON TRANSFORMATION — ARBORESCENCE CIBLE")
print("=" * 108)
par_niveau = collections.Counter(p["niveau"] for p in pages.values())
par_etat = collections.Counter(p["etat"] for p in pages.values())
print(f"Pages : {len(pages)}   par niveau {dict(sorted(par_niveau.items()))}   par etat {dict(par_etat)}")
print(f"Liens : {len(liens)}   ancres distinctes {len({l['ancre'] for l in liens})}")
print(f"Erreurs d'unicite : {err or 'aucune'}")
print(f"Pages sans aucun lien entrant : {orphelines or 'aucune'}")
print()
print(f"{'liens emis':>10} {'recus':>6}  page")
for c in sorted(pages, key=lambda c: (pages[c]['niveau'], c)):
    p = pages[c]
    g = "  <<< GELEE" if c in GELEES else ""
    print(f"{emis[c]:>10} {recus[c]:>6}  {'  '*(p['niveau']-1)}/{c}/   [{p['role']} · {p['etat']}]{g}")

json.dump({"pages": pages, "liens": liens}, open(sys.argv[1], "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
