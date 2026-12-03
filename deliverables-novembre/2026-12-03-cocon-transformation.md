# Cocon transformation — arborescence cible et plan de maillage

Daté du 3 décembre 2026. Périmètre arrêté par Rémi : **production, fabrication,
transformation, traçabilité**. HACCP, restauration, cuisine centrale et collectivités
sont écartés.

**56 pages** — 2 mères, 25 au niveau 2, 29 au niveau 3.  
**21 existent**, 2 sont dans la roadmap bloquée, **33 sont à créer**.  
**322 liens internes, 322 ancres distinctes**, aucune répétée vers une même cible, aucune page orpheline.

## Le modèle retenu

Mère → guide → métier → sous-fonction métier. Quatre niveaux, comme Infologic,
mais la profondeur est du côté **métier** alors que la sienne est du côté **fonction** :
ses 14 pages filière n'ont aucun enfant. C'est l'espace libre.

Chaque sous-fonction métier émet 7 à 8 liens, selon le surfeur raisonnable :

| Sens | Cible | Emplacement |
|---|---|---|
| remontée | sa page métier | premier tiers, contigu |
| remontée | la fonction générique correspondante | premier tiers, contigu |
| remontée | `/agroalimentaire/` et son guide | dernier tiers |
| latéral | 2 sœurs du même métier | corps, contigu |
| croisé | 3 fois la même fonction chez d'autres métiers | corps, contigu |

Le croisement est ce qui fait le cocon : « rendement carcasse » pointe vers
« rendement fromager », « perte à la torréfaction » et « rendement de filetage ».
Le moteur voit un champ, pas une page isolée.

## Arborescence

```
· /agroalimentaire/
    · /agroalimentaire/boulanger/
        + /agroalimentaire/boulanger/fournee-invendus/
        + /agroalimentaire/boulanger/freinte-perte-four/
        + /agroalimentaire/boulanger/prix-de-revient-piece/
    · /agroalimentaire/brasseur/
        + /agroalimentaire/brasseur/brassage-cuverie/
        + /agroalimentaire/brasseur/drm-accises/
    · /agroalimentaire/chocolatier/
        + /agroalimentaire/chocolatier/temperage-enrobage/
        + /agroalimentaire/chocolatier/tracabilite-feves/
    · /agroalimentaire/conserverie/
        + /agroalimentaire/conserverie/baremes-sterilisation/
        + /agroalimentaire/conserverie/tracabilite-autoclave/
    · /agroalimentaire/fromager/
        + /agroalimentaire/fromager/affinage/
        + /agroalimentaire/fromager/cahier-des-charges-aop/
    · /agroalimentaire/fruits-et-legumes/
        + /agroalimentaire/fruits-et-legumes/agreage-calibrage/
        + /agroalimentaire/fruits-et-legumes/quatrieme-gamme/
    · /agroalimentaire/glacier/
        + /agroalimentaire/glacier/foisonnement/
        + /agroalimentaire/glacier/mix-pasteurisation/
    ~ /agroalimentaire/guide/
    · /agroalimentaire/industrie-laitiere/
        + /agroalimentaire/industrie-laitiere/collecte-litrage/
        + /agroalimentaire/industrie-laitiere/rendement-fromager/
    · /agroalimentaire/maraicher/
        + /agroalimentaire/maraicher/tracabilite-parcelle/
    · /agroalimentaire/patissier/
        + /agroalimentaire/patissier/fiches-techniques/
    · /agroalimentaire/plats-cuisines-industriels/
        + /agroalimentaire/plats-cuisines-industriels/formulation/
        + /agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/
    · /agroalimentaire/poissonnier/
        + /agroalimentaire/poissonnier/achat-maree/
    · /agroalimentaire/produits-de-la-mer/
        + /agroalimentaire/produits-de-la-mer/rendement-filet/
        + /agroalimentaire/produits-de-la-mer/tracabilite-navire/
    · /agroalimentaire/torrefacteur/
        + /agroalimentaire/torrefacteur/perte-torrefaction/
        + /agroalimentaire/torrefacteur/profils-torrefaction/
    · /agroalimentaire/viande/
        + /agroalimentaire/viande/decoupe-piecage/
        + /agroalimentaire/viande/rendement-carcasse/
        + /agroalimentaire/viande/tracabilite-carcasse/
· /fonctionnalites/
    + /fonctionnalites/conditionnement-pesage/
    + /fonctionnalites/cout-de-revient/
    · /fonctionnalites/fabrication/
    + /fonctionnalites/gestion-recettes-multi-sites/
    · /fonctionnalites/gestion-rendement-matiere-logiciel/
    ~ /fonctionnalites/guide/
    · /fonctionnalites/planification-production-erp/
    + /fonctionnalites/qualite/
    · /fonctionnalites/tracabilite-alimentaire/
```

`·` existe · `+` à créer · `~` roadmap bloquée · `X` gelée

## Les 33 pages à créer, par branche

| Page | Requête visée | Fonction de rattachement | Liens entrants prévus |
|---|---|---|---:|
| `/agroalimentaire/boulanger/fournee-invendus/` | logiciel gestion des fournees | `/fonctionnalites/planification-production-erp/` | 4 |
| `/agroalimentaire/boulanger/freinte-perte-four/` | logiciel calcul de freinte | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | 9 |
| `/agroalimentaire/boulanger/prix-de-revient-piece/` | logiciel prix de revient a la piece | `/fonctionnalites/cout-de-revient/` | 4 |
| `/agroalimentaire/brasseur/brassage-cuverie/` | logiciel gestion de cuverie | `/fonctionnalites/fabrication/` | 2 |
| `/agroalimentaire/brasseur/drm-accises/` | logiciel drm et droits d'accises | `/fonctionnalites/qualite/` | 3 |
| `/agroalimentaire/chocolatier/temperage-enrobage/` | logiciel gestion du temperage | `/fonctionnalites/fabrication/` | 6 |
| `/agroalimentaire/chocolatier/tracabilite-feves/` | logiciel tracabilite des feves de cacao | `/fonctionnalites/tracabilite-alimentaire/` | 7 |
| `/agroalimentaire/conserverie/baremes-sterilisation/` | logiciel baremes de sterilisation | `/fonctionnalites/qualite/` | 7 |
| `/agroalimentaire/conserverie/tracabilite-autoclave/` | logiciel tracabilite par autoclave | `/fonctionnalites/tracabilite-alimentaire/` | 7 |
| `/agroalimentaire/fromager/affinage/` | logiciel gestion de l'affinage | `/fonctionnalites/fabrication/` | 11 |
| `/agroalimentaire/fromager/cahier-des-charges-aop/` | logiciel cahier des charges aop | `/fonctionnalites/qualite/` | 7 |
| `/agroalimentaire/fruits-et-legumes/agreage-calibrage/` | logiciel agreage et calibrage | `/fonctionnalites/qualite/` | 6 |
| `/agroalimentaire/fruits-et-legumes/quatrieme-gamme/` | logiciel 4eme gamme | `/fonctionnalites/fabrication/` | 2 |
| `/agroalimentaire/glacier/foisonnement/` | logiciel calcul du foisonnement | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | 6 |
| `/agroalimentaire/glacier/mix-pasteurisation/` | logiciel gestion du mix glacier | `/fonctionnalites/fabrication/` | 3 |
| `/agroalimentaire/industrie-laitiere/collecte-litrage/` | logiciel collecte de lait | `/fonctionnalites/fabrication/` | 11 |
| `/agroalimentaire/industrie-laitiere/rendement-fromager/` | logiciel rendement fromager | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | 8 |
| `/agroalimentaire/maraicher/tracabilite-parcelle/` | logiciel tracabilite parcellaire | `/fonctionnalites/tracabilite-alimentaire/` | 2 |
| `/agroalimentaire/patissier/fiches-techniques/` | logiciel fiches techniques patisserie | `/fonctionnalites/gestion-recettes-multi-sites/` | 3 |
| `/agroalimentaire/plats-cuisines-industriels/formulation/` | logiciel formulation agroalimentaire | `/fonctionnalites/gestion-recettes-multi-sites/` | 4 |
| `/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/` | logiciel gestion de la liaison froide | `/fonctionnalites/qualite/` | 7 |
| `/agroalimentaire/poissonnier/achat-maree/` | logiciel achat a la maree | `/fonctionnalites/fabrication/` | 1 |
| `/agroalimentaire/produits-de-la-mer/rendement-filet/` | logiciel rendement de filetage | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | 3 |
| `/agroalimentaire/produits-de-la-mer/tracabilite-navire/` | logiciel tracabilite navire et zone fao | `/fonctionnalites/tracabilite-alimentaire/` | 6 |
| `/agroalimentaire/torrefacteur/perte-torrefaction/` | logiciel perte a la torrefaction | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | 3 |
| `/agroalimentaire/torrefacteur/profils-torrefaction/` | logiciel profils de torrefaction | `/fonctionnalites/fabrication/` | 3 |
| `/agroalimentaire/viande/decoupe-piecage/` | logiciel gestion de la decoupe | `/fonctionnalites/fabrication/` | 12 |
| `/agroalimentaire/viande/rendement-carcasse/` | logiciel rendement carcasse | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | 9 |
| `/agroalimentaire/viande/tracabilite-carcasse/` | logiciel tracabilite carcasse | `/fonctionnalites/tracabilite-alimentaire/` | 8 |
| `/fonctionnalites/conditionnement-pesage/` | logiciel de conditionnement | `/—/` | 1 |
| `/fonctionnalites/cout-de-revient/` | logiciel calcul prix de revient | `/—/` | 2 |
| `/fonctionnalites/gestion-recettes-multi-sites/` | erp gestion recettes multi-sites | `/—/` | 3 |
| `/fonctionnalites/qualite/` | logiciel qualite agroalimentaire | `/—/` | 6 |

## Fiches de maillage, page par page

Chaque ligne est un lien à poser dans le corps de la page source, avec son ancre exacte.

### `/agroalimentaire/boulanger/`

**Liens à ajouter sur `/agroalimentaire/boulanger/` (3)**

| Ancre | Cible |
|---|---|
| « gestion de gestion des fournees » | `/agroalimentaire/boulanger/fournee-invendus/` |
| « calcul de freinte par lot » | `/agroalimentaire/boulanger/freinte-perte-four/` |
| « gestion de prix de revient a la piece » | `/agroalimentaire/boulanger/prix-de-revient-piece/` |

**`/agroalimentaire/boulanger/fournee-invendus/`** — requête : *logiciel gestion des fournees* — 6 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel calcul de freinte agroalimentaire » | `/agroalimentaire/boulanger/freinte-perte-four/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « prix de revient a la piece » | `/agroalimentaire/boulanger/prix-de-revient-piece/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « planification de production » | `/fonctionnalites/planification-production-erp/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP des industries alimentaires » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « gestion de boulanger » | `/agroalimentaire/boulanger/` | remontee vers la page metier | premier tiers, contigu |
| « cahier des charges ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/boulanger/freinte-perte-four/`** — requête : *logiciel calcul de freinte* — 9 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel rendement carcasse agroalimentaire » | `/agroalimentaire/viande/rendement-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de rendement fromager » | `/agroalimentaire/industrie-laitiere/rendement-fromager/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de calcul du foisonnement » | `/agroalimentaire/glacier/foisonnement/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel prix de revient a la piece » | `/agroalimentaire/boulanger/prix-de-revient-piece/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « logiciel gestion des fournees » | `/agroalimentaire/boulanger/fournee-invendus/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « suivi du rendement matière » | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP dedie a l'agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp boulanger » | `/agroalimentaire/boulanger/` | remontee vers la page metier | premier tiers, contigu |
| « choisir son logiciel agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/boulanger/prix-de-revient-piece/`** — requête : *logiciel prix de revient a la piece* — 6 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de calcul de freinte » | `/agroalimentaire/boulanger/freinte-perte-four/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « gestion des fournees » | `/agroalimentaire/boulanger/fournee-invendus/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « calcul du prix de revient » | `/fonctionnalites/cout-de-revient/` | remontee vers la fonction generique | premier tiers, contigu |
| « plateforme ERP agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « boulanger » | `/agroalimentaire/boulanger/` | remontee vers la page metier | premier tiers, contigu |
| « selectionner un ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/brasseur/`

**Liens à ajouter sur `/agroalimentaire/brasseur/` (2)**

| Ancre | Cible |
|---|---|
| « gestion de cuverie » | `/agroalimentaire/brasseur/brassage-cuverie/` |
| « drm et droits d'accises » | `/agroalimentaire/brasseur/drm-accises/` |

**`/agroalimentaire/brasseur/brassage-cuverie/`** — requête : *logiciel gestion de cuverie* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « pilotage du gestion de la decoupe » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « suivi du collecte de lait » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « suivi du gestion de l'affinage » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel drm et droits d'accises » | `/agroalimentaire/brasseur/drm-accises/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « ordres de fabrication » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire agile » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp brasseur » | `/agroalimentaire/brasseur/` | remontee vers la page metier | premier tiers, contigu |
| « selection d'un ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/brasseur/drm-accises/`** — requête : *logiciel drm et droits d'accises* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « cahier des charges aop en atelier » | `/agroalimentaire/fromager/cahier-des-charges-aop/` | croisement : meme fonction, autre metier | corps, contigu |
| « baremes de sterilisation en atelier » | `/agroalimentaire/conserverie/baremes-sterilisation/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de la liaison froide en atelier » | `/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion de cuverie » | `/agroalimentaire/brasseur/brassage-cuverie/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « non-conformités » | `/fonctionnalites/qualite/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire integre » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « brasseur » | `/agroalimentaire/brasseur/` | remontee vers la page metier | premier tiers, contigu |
| « notre guide de choix » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/chocolatier/`

**Liens à ajouter sur `/agroalimentaire/chocolatier/` (2)**

| Ancre | Cible |
|---|---|
| « gestion du temperage en atelier » | `/agroalimentaire/chocolatier/temperage-enrobage/` |
| « tracabilite des feves de cacao industriel » | `/agroalimentaire/chocolatier/tracabilite-feves/` |

**`/agroalimentaire/chocolatier/temperage-enrobage/`** — requête : *logiciel gestion du temperage* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de la decoupe en atelier » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel collecte de lait agroalimentaire » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion de l'affinage agroalimentaire » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « tracabilite des feves de cacao » | `/agroalimentaire/chocolatier/tracabilite-feves/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « pilotage de la fabrication » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP specialise agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp chocolatier » | `/agroalimentaire/chocolatier/` | remontee vers la page metier | premier tiers, contigu |
| « demarche de choix d'un ERP » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/chocolatier/tracabilite-feves/`** — requête : *logiciel tracabilite des feves de cacao* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de tracabilite carcasse » | `/agroalimentaire/viande/tracabilite-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « tracabilite par autoclave » | `/agroalimentaire/conserverie/tracabilite-autoclave/` | croisement : meme fonction, autre metier | corps, contigu |
| « tracabilite navire et zone fao » | `/agroalimentaire/produits-de-la-mer/tracabilite-navire/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion du temperage agroalimentaire » | `/agroalimentaire/chocolatier/temperage-enrobage/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « traçabilité des lots » | `/fonctionnalites/tracabilite-alimentaire/` | remontee vers la fonction generique | premier tiers, contigu |
| « logiciel de gestion agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « chocolatier » | `/agroalimentaire/chocolatier/` | remontee vers la page metier | premier tiers, contigu |
| « etapes du choix d'un ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/conserverie/`

**Liens à ajouter sur `/agroalimentaire/conserverie/` (2)**

| Ancre | Cible |
|---|---|
| « baremes de sterilisation industriel » | `/agroalimentaire/conserverie/baremes-sterilisation/` |
| « tracabilite par autoclave industriel » | `/agroalimentaire/conserverie/tracabilite-autoclave/` |

**`/agroalimentaire/conserverie/baremes-sterilisation/`** — requête : *logiciel baremes de sterilisation* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « cahier des charges aop » | `/agroalimentaire/fromager/cahier-des-charges-aop/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de la liaison froide » | `/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/` | croisement : meme fonction, autre metier | corps, contigu |
| « agreage et calibrage » | `/agroalimentaire/fruits-et-legumes/agreage-calibrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de tracabilite par autoclave » | `/agroalimentaire/conserverie/tracabilite-autoclave/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « contrôle qualité alimentaire » | `/fonctionnalites/qualite/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire en SaaS » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp conserverie » | `/agroalimentaire/conserverie/` | remontee vers la page metier | premier tiers, contigu |
| « guide du choix d'un ERP alimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/conserverie/tracabilite-autoclave/`** — requête : *logiciel tracabilite par autoclave* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel tracabilite carcasse agroalimentaire » | `/agroalimentaire/viande/tracabilite-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de tracabilite des feves de cacao » | `/agroalimentaire/chocolatier/tracabilite-feves/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de tracabilite navire et zone fao » | `/agroalimentaire/produits-de-la-mer/tracabilite-navire/` | croisement : meme fonction, autre metier | corps, contigu |
| « baremes de sterilisation » | `/agroalimentaire/conserverie/baremes-sterilisation/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « traçabilité ascendante et descendante » | `/fonctionnalites/tracabilite-alimentaire/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire pour PME » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « conserverie » | `/agroalimentaire/conserverie/` | remontee vers la page metier | premier tiers, contigu |
| « preparer le choix de son ERP » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/fromager/`

**Liens à ajouter sur `/agroalimentaire/fromager/` (2)**

| Ancre | Cible |
|---|---|
| « pilotage du gestion de l'affinage » | `/agroalimentaire/fromager/affinage/` |
| « cahier des charges aop industriel » | `/agroalimentaire/fromager/cahier-des-charges-aop/` |

**`/agroalimentaire/fromager/affinage/`** — requête : *logiciel gestion de l'affinage* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel gestion de la decoupe agroalimentaire » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de collecte de lait » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de gestion du temperage » | `/agroalimentaire/chocolatier/temperage-enrobage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel cahier des charges aop » | `/agroalimentaire/fromager/cahier-des-charges-aop/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « logiciel de fabrication » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP metier agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp fromager » | `/agroalimentaire/fromager/` | remontee vers la page metier | premier tiers, contigu |
| « guide d'achat ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/fromager/cahier-des-charges-aop/`** — requête : *logiciel cahier des charges aop* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel baremes de sterilisation » | `/agroalimentaire/conserverie/baremes-sterilisation/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion de la liaison froide » | `/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel agreage et calibrage » | `/agroalimentaire/fruits-et-legumes/agreage-calibrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de gestion de l'affinage » | `/agroalimentaire/fromager/affinage/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « qualité agroalimentaire » | `/fonctionnalites/qualite/` | remontee vers la fonction generique | premier tiers, contigu |
| « logiciel ERP agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « fromager » | `/agroalimentaire/fromager/` | remontee vers la page metier | premier tiers, contigu |
| « methode de choix d'un ERP agro » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/fruits-et-legumes/`

**Liens à ajouter sur `/agroalimentaire/fruits-et-legumes/` (2)**

| Ancre | Cible |
|---|---|
| « agreage et calibrage en atelier » | `/agroalimentaire/fruits-et-legumes/agreage-calibrage/` |
| « 4eme gamme » | `/agroalimentaire/fruits-et-legumes/quatrieme-gamme/` |

**`/agroalimentaire/fruits-et-legumes/agreage-calibrage/`** — requête : *logiciel agreage et calibrage* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel cahier des charges aop agroalimentaire » | `/agroalimentaire/fromager/cahier-des-charges-aop/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel baremes de sterilisation agroalimentaire » | `/agroalimentaire/conserverie/baremes-sterilisation/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion de la liaison froide agroalimentaire » | `/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel 4eme gamme » | `/agroalimentaire/fruits-et-legumes/quatrieme-gamme/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « plans de contrôle qualité » | `/fonctionnalites/qualite/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire complet » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp fruits et legumes » | `/agroalimentaire/fruits-et-legumes/` | remontee vers la page metier | premier tiers, contigu |
| « choix d'ERP en agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/fruits-et-legumes/quatrieme-gamme/`** — requête : *logiciel 4eme gamme* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « suivi du gestion de la decoupe » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « collecte de lait par lot » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de l'affinage par lot » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel agreage et calibrage agroalimentaire » | `/agroalimentaire/fruits-et-legumes/agreage-calibrage/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « suivi de production » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP de la filiere alimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « fruits et legumes » | `/agroalimentaire/fruits-et-legumes/` | remontee vers la page metier | premier tiers, contigu |
| « trancher entre deux ERP » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/glacier/`

**Liens à ajouter sur `/agroalimentaire/glacier/` (2)**

| Ancre | Cible |
|---|---|
| « calcul du foisonnement en atelier » | `/agroalimentaire/glacier/foisonnement/` |
| « gestion du mix glacier » | `/agroalimentaire/glacier/mix-pasteurisation/` |

**`/agroalimentaire/glacier/foisonnement/`** — requête : *logiciel calcul du foisonnement* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « rendement carcasse en atelier » | `/agroalimentaire/viande/rendement-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel rendement fromager agroalimentaire » | `/agroalimentaire/industrie-laitiere/rendement-fromager/` | croisement : meme fonction, autre metier | corps, contigu |
| « calcul de freinte en atelier » | `/agroalimentaire/boulanger/freinte-perte-four/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion du mix glacier » | `/agroalimentaire/glacier/mix-pasteurisation/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « rendement de transformation » | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP filiere agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « glacier » | `/agroalimentaire/glacier/` | remontee vers la page metier | premier tiers, contigu |
| « choix d'un ERP de transformation » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/glacier/mix-pasteurisation/`** — requête : *logiciel gestion du mix glacier* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de la decoupe industriel » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « collecte de lait en atelier » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de l'affinage en atelier » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel calcul du foisonnement agroalimentaire » | `/agroalimentaire/glacier/foisonnement/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « gestion de la fabrication » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agro » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp glacier » | `/agroalimentaire/glacier/` | remontee vers la page metier | premier tiers, contigu |
| « guide ERP pour l'agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/industrie-laitiere/`

**Liens à ajouter sur `/agroalimentaire/industrie-laitiere/` (2)**

| Ancre | Cible |
|---|---|
| « pilotage du collecte de lait » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` |
| « logiciel rendement fromager en industrie laitiere » | `/agroalimentaire/industrie-laitiere/rendement-fromager/` |

**`/agroalimentaire/industrie-laitiere/collecte-litrage/`** — requête : *logiciel collecte de lait* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de gestion de la decoupe » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de l'affinage » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion du temperage » | `/agroalimentaire/chocolatier/temperage-enrobage/` | croisement : meme fonction, autre metier | corps, contigu |
| « rendement fromager » | `/agroalimentaire/industrie-laitiere/rendement-fromager/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « gestion de production agroalimentaire » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « notre ERP agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp industrie laitiere » | `/agroalimentaire/industrie-laitiere/` | remontee vers la page metier | premier tiers, contigu |
| « criteres de choix d'un ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/industrie-laitiere/rendement-fromager/`** — requête : *logiciel rendement fromager* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de rendement carcasse » | `/agroalimentaire/viande/rendement-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « calcul de freinte » | `/agroalimentaire/boulanger/freinte-perte-four/` | croisement : meme fonction, autre metier | corps, contigu |
| « calcul du foisonnement » | `/agroalimentaire/glacier/foisonnement/` | croisement : meme fonction, autre metier | corps, contigu |
| « collecte de lait » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « calcul du rendement » | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | remontee vers la fonction generique | premier tiers, contigu |
| « solution ERP agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « industrie laitiere » | `/agroalimentaire/industrie-laitiere/` | remontee vers la page metier | premier tiers, contigu |
| « bien choisir son ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/maraicher/`

**Liens à ajouter sur `/agroalimentaire/maraicher/` (1)**

| Ancre | Cible |
|---|---|
| « logiciel tracabilite parcellaire » | `/agroalimentaire/maraicher/tracabilite-parcelle/` |

**`/agroalimentaire/maraicher/tracabilite-parcelle/`** — requête : *logiciel tracabilite parcellaire* — 7 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « tracabilite carcasse industriel » | `/agroalimentaire/viande/tracabilite-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « tracabilite des feves de cacao en atelier » | `/agroalimentaire/chocolatier/tracabilite-feves/` | croisement : meme fonction, autre metier | corps, contigu |
| « tracabilite par autoclave en atelier » | `/agroalimentaire/conserverie/tracabilite-autoclave/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de la traçabilité » | `/fonctionnalites/tracabilite-alimentaire/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire modulaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp maraicher » | `/agroalimentaire/maraicher/` | remontee vers la page metier | premier tiers, contigu |
| « guide pour choisir un ERP agro » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/patissier/`

**Liens à ajouter sur `/agroalimentaire/patissier/` (1)**

| Ancre | Cible |
|---|---|
| « fiches techniques patisserie » | `/agroalimentaire/patissier/fiches-techniques/` |

**`/agroalimentaire/patissier/fiches-techniques/`** — requête : *logiciel fiches techniques patisserie* — 5 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel formulation agroalimentaire » | `/agroalimentaire/plats-cuisines-industriels/formulation/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion des recettes » | `/fonctionnalites/gestion-recettes-multi-sites/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP de l'agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp patissier » | `/agroalimentaire/patissier/` | remontee vers la page metier | premier tiers, contigu |
| « comparer les ERP agroalimentaires » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/plats-cuisines-industriels/`

**Liens à ajouter sur `/agroalimentaire/plats-cuisines-industriels/` (2)**

| Ancre | Cible |
|---|---|
| « gestion de formulation agroalimentaire » | `/agroalimentaire/plats-cuisines-industriels/formulation/` |
| « gestion de la liaison froide industriel » | `/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/` |

**`/agroalimentaire/plats-cuisines-industriels/formulation/`** — requête : *logiciel formulation agroalimentaire* — 6 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel fiches techniques patisserie » | `/agroalimentaire/patissier/fiches-techniques/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de gestion de la liaison froide » | `/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « recettes multi-sites » | `/fonctionnalites/gestion-recettes-multi-sites/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire cloud » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp plats cuisines industriels » | `/agroalimentaire/plats-cuisines-industriels/` | remontee vers la page metier | premier tiers, contigu |
| « evaluer un ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/plats-cuisines-industriels/liaison-froide-dlc/`** — requête : *logiciel gestion de la liaison froide* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de cahier des charges aop » | `/agroalimentaire/fromager/cahier-des-charges-aop/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de baremes de sterilisation » | `/agroalimentaire/conserverie/baremes-sterilisation/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de agreage et calibrage » | `/agroalimentaire/fruits-et-legumes/agreage-calibrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « formulation agroalimentaire » | `/agroalimentaire/plats-cuisines-industriels/formulation/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « gestion de la qualité » | `/fonctionnalites/qualite/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP du secteur agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « plats cuisines industriels » | `/agroalimentaire/plats-cuisines-industriels/` | remontee vers la page metier | premier tiers, contigu |
| « bien cadrer son projet ERP » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/poissonnier/`

**Liens à ajouter sur `/agroalimentaire/poissonnier/` (1)**

| Ancre | Cible |
|---|---|
| « logiciel achat a la maree » | `/agroalimentaire/poissonnier/achat-maree/` |

**`/agroalimentaire/poissonnier/achat-maree/`** — requête : *logiciel achat a la maree* — 7 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « gestion de la decoupe par lot » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel collecte de lait en industrie laitiere » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion de l'affinage en fromager » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « production en atelier » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire francais » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp poissonnier » | `/agroalimentaire/poissonnier/` | remontee vers la page metier | premier tiers, contigu |
| « choisir entre plusieurs ERP agroalimentaires » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/produits-de-la-mer/`

**Liens à ajouter sur `/agroalimentaire/produits-de-la-mer/` (2)**

| Ancre | Cible |
|---|---|
| « rendement de filetage » | `/agroalimentaire/produits-de-la-mer/rendement-filet/` |
| « tracabilite navire et zone fao en atelier » | `/agroalimentaire/produits-de-la-mer/tracabilite-navire/` |

**`/agroalimentaire/produits-de-la-mer/rendement-filet/`** — requête : *logiciel rendement de filetage* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel rendement carcasse en viande » | `/agroalimentaire/viande/rendement-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « rendement fromager industriel » | `/agroalimentaire/industrie-laitiere/rendement-fromager/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel calcul de freinte en boulanger » | `/agroalimentaire/boulanger/freinte-perte-four/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel tracabilite navire et zone fao agroalimentaire » | `/agroalimentaire/produits-de-la-mer/tracabilite-navire/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « rendement en production » | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP pour la transformation alimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp produits de la mer » | `/agroalimentaire/produits-de-la-mer/` | remontee vers la page metier | premier tiers, contigu |
| « questions a poser a un editeur d'ERP » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/produits-de-la-mer/tracabilite-navire/`** — requête : *logiciel tracabilite navire et zone fao* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « tracabilite carcasse en atelier » | `/agroalimentaire/viande/tracabilite-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel tracabilite des feves de cacao agroalimentaire » | `/agroalimentaire/chocolatier/tracabilite-feves/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel tracabilite par autoclave agroalimentaire » | `/agroalimentaire/conserverie/tracabilite-autoclave/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel rendement de filetage » | `/agroalimentaire/produits-de-la-mer/rendement-filet/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « traçabilité produit » | `/fonctionnalites/tracabilite-alimentaire/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP des PME agroalimentaires » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « produits de la mer » | `/agroalimentaire/produits-de-la-mer/` | remontee vers la page metier | premier tiers, contigu |
| « grille de comparaison des ERP » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/torrefacteur/`

**Liens à ajouter sur `/agroalimentaire/torrefacteur/` (2)**

| Ancre | Cible |
|---|---|
| « perte a la torrefaction » | `/agroalimentaire/torrefacteur/perte-torrefaction/` |
| « profils de torrefaction » | `/agroalimentaire/torrefacteur/profils-torrefaction/` |

**`/agroalimentaire/torrefacteur/perte-torrefaction/`** — requête : *logiciel perte a la torrefaction* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « rendement carcasse industriel » | `/agroalimentaire/viande/rendement-carcasse/` | croisement : meme fonction, autre metier | corps, contigu |
| « rendement fromager en atelier » | `/agroalimentaire/industrie-laitiere/rendement-fromager/` | croisement : meme fonction, autre metier | corps, contigu |
| « calcul de freinte industriel » | `/agroalimentaire/boulanger/freinte-perte-four/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel profils de torrefaction » | `/agroalimentaire/torrefacteur/profils-torrefaction/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « pilotage du rendement » | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire sur mesure » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « torrefacteur » | `/agroalimentaire/torrefacteur/` | remontee vers la page metier | premier tiers, contigu |
| « reussir le choix de son ERP » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/torrefacteur/profils-torrefaction/`** — requête : *logiciel profils de torrefaction* — 8 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel gestion de la decoupe en viande » | `/agroalimentaire/viande/decoupe-piecage/` | croisement : meme fonction, autre metier | corps, contigu |
| « collecte de lait industriel » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de l'affinage industriel » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel perte a la torrefaction » | `/agroalimentaire/torrefacteur/perte-torrefaction/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « GPAO agroalimentaire » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP pour industriels de l'agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp torrefacteur » | `/agroalimentaire/torrefacteur/` | remontee vers la page metier | premier tiers, contigu |
| « choisir un ERP metier » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

### `/agroalimentaire/viande/`

**Liens à ajouter sur `/agroalimentaire/viande/` (3)**

| Ancre | Cible |
|---|---|
| « gestion de la decoupe pour viande » | `/agroalimentaire/viande/decoupe-piecage/` |
| « rendement carcasse par lot » | `/agroalimentaire/viande/rendement-carcasse/` |
| « logiciel tracabilite carcasse en viande » | `/agroalimentaire/viande/tracabilite-carcasse/` |

**`/agroalimentaire/viande/decoupe-piecage/`** — requête : *logiciel gestion de la decoupe* — 9 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel collecte de lait » | `/agroalimentaire/industrie-laitiere/collecte-litrage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion de l'affinage » | `/agroalimentaire/fromager/affinage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion du temperage » | `/agroalimentaire/chocolatier/temperage-enrobage/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel rendement carcasse » | `/agroalimentaire/viande/rendement-carcasse/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « logiciel tracabilite carcasse » | `/agroalimentaire/viande/tracabilite-carcasse/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « gestion de production » | `/fonctionnalites/fabrication/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « erp viande » | `/agroalimentaire/viande/` | remontee vers la page metier | premier tiers, contigu |
| « choisir un ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/viande/rendement-carcasse/`** — requête : *logiciel rendement carcasse* — 9 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel rendement fromager » | `/agroalimentaire/industrie-laitiere/rendement-fromager/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel calcul de freinte » | `/agroalimentaire/boulanger/freinte-perte-four/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel calcul du foisonnement » | `/agroalimentaire/glacier/foisonnement/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel gestion de la decoupe » | `/agroalimentaire/viande/decoupe-piecage/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « tracabilite carcasse » | `/agroalimentaire/viande/tracabilite-carcasse/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « rendement matière » | `/fonctionnalites/gestion-rendement-matiere-logiciel/` | remontee vers la fonction generique | premier tiers, contigu |
| « logiciel agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « viande » | `/agroalimentaire/viande/` | remontee vers la page metier | premier tiers, contigu |
| « guide de choix d'un ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

**`/agroalimentaire/viande/tracabilite-carcasse/`** — requête : *logiciel tracabilite carcasse* — 9 liens sortants

| Ancre | Cible | Sens | Emplacement |
|---|---|---|---|
| « logiciel tracabilite des feves de cacao » | `/agroalimentaire/chocolatier/tracabilite-feves/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel tracabilite par autoclave » | `/agroalimentaire/conserverie/tracabilite-autoclave/` | croisement : meme fonction, autre metier | corps, contigu |
| « logiciel tracabilite navire et zone fao » | `/agroalimentaire/produits-de-la-mer/tracabilite-navire/` | croisement : meme fonction, autre metier | corps, contigu |
| « gestion de la decoupe » | `/agroalimentaire/viande/decoupe-piecage/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « rendement carcasse » | `/agroalimentaire/viande/rendement-carcasse/` | lien lateral vers une soeur du meme metier | corps, contigu |
| « traçabilité alimentaire » | `/fonctionnalites/tracabilite-alimentaire/` | remontee vers la fonction generique | premier tiers, contigu |
| « ERP pour l'agroalimentaire » | `/agroalimentaire/` | remontee vers la mere de filiere | dernier tiers |
| « gestion de viande » | `/agroalimentaire/viande/` | remontee vers la page metier | premier tiers, contigu |
| « comment choisir son ERP agroalimentaire » | `/agroalimentaire/guide/` | remontee vers le guide de la filiere | dernier tiers |

## Ordre de production

| Lot | Quoi | Pourquoi d'abord |
|---|---|---|
| **0** | `/agroalimentaire/guide/` et `/fonctionnalites/guide/` | ce sont les deux distributeurs : 29 et 12 liens entrants. Ils sont écrits et bloqués sur l'accès WordPress. |
| **1** | les 4 fonctions à créer : coût de revient, qualité, recettes, conditionnement-pesage | elles sont les points de remontée des 29 sous-fonctions. Sans elles, les niveaux 3 pointent dans le vide. |
| **2** | branche **viande** puis **boulanger** | les deux seules branches avec une demande mesurée : rendement boucherie en position 5,0, et « logiciel boulangerie » à 110 recherches où Infologic est 4ᵉ. |
| **3** | laitier, fromager, produits de la mer, conserverie | filières de transformation industrielle, cœur de l'ICP. |
| **4** | chocolatier, glacier, torréfacteur, brasseur, maraîcher, poissonnier, pâtissier, plats cuisinés, fruits et légumes | complètent la couverture. |

## Les réserves, et elles comptent

**Aucune de ces 33 requêtes n'a de volume Google Ads publié.** Vingt termes relevés le
03/12/2026 : seuls « logiciel boulangerie » (110, CPC 7,48 €) et « logiciel traiteur »
(70, CPC 8,45 €) en ont. Découpe, désossage, rendement carcasse, affinage, salaison,
freinte, rendement fromager : zéro. Le cocon se justifie par la couverture sémantique
et le maillage, pas par la demande directe. C'est la décision de Rémi, prise en
connaissance de ce chiffre.

**Le vocabulaire métier est ma connaissance du secteur, pas une mesure.** Il doit être
confronté à ce que le produit fait réellement : une page sur une fonction absente du
logiciel se retourne contre vous en démonstration.

**`/agroalimentaire/charcutier/` est gelée par la Règle 0.** La branche salaison —
saumurage, étuvage, séchage, fumage, rendement de séchage — n'est pas dans le plan.
Elle ne peut pas y entrer sans lever la règle, puisqu'une mère qui ne peut pas émettre
de lien ne peut pas nourrir ses filles.

**Les deux guides sont le point de fragilité.** Ils portent 41 liens entrants à eux deux
et ils n'existent pas encore. Tant qu'ils ne sont pas en ligne, ces 41 liens sont des 404 :
ils se posent **après**, pas avant.

**Aucune SERP de ces 33 requêtes n'est relevée.** Sur les 6 relevés faits dans ce
périmètre, 6 affichent une réponse IA au rang 1 absolu. Le rendement se calcule à 2 %
de taux de clic, pas 19 %.

**Volume de travail.** 33 créations plus 4 fonctions, soit 37 pages. À la cadence
standard de 4 par semaine : 10 semaines. À la cadence réelle mesurée de 2,8 : 13 semaines.
