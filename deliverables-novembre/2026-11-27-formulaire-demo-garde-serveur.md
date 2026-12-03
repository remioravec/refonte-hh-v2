# Formulaire de demande de démo helloharel.com — la faille et son correctif

Daté du 27/11/2026. Incident constaté le 23/11/2026.

## Le fait

Trois soumissions de robot sont arrivées le **23/11/2026**, à 07h28, 14h46 et
20h10. Chacune a déclenché une notification au contact Hello Harel, en copie à
`administration@remi-oravec.fr` et à une adresse `@harelsystems.com`.

Rien depuis : la vague a duré une journée et s'est arrêtée seule.

Payload de la soumission de 20h10, relevé dans l'en-tête et le corps du mail :

| Champ | Valeur |
|---|---|
| Nom / Société | caractères cyrilliques |
| E-mail | messagerie gratuite russe |
| **Téléphone** | **`+79888882717`** |
| **IP** | **`65.108.225.106`** (datacenter Hetzner, Finlande) |
| Expédition | PHPMailer 7.0.0 depuis `www.helloharel.com` via `smtp.gmail.com` |
| Stockage | custom post type `hh_lead` |

## La cause

Le formulaire de `/contact/` porte quatre contrôles anti-bot, tous écrits dans
`submitContactForm()`, donc **uniquement en JavaScript** :

1. honeypot `hh_zc7` ;
2. garde temporelle `loaded_at` (moins de 2 s = refus) ;
3. nom, e-mail et société obligatoires ;
4. téléphone français à dix chiffres, `/^0[1-9][0-9]{8}$/` après normalisation
   de `+33` et `0033`.

L'endpoint réel est `POST /wp-json/hh/v1/contact`. Il est public et accepte
n'importe quel JSON. **Un robot qui poste directement dessus contourne les
quatre contrôles d'un coup.** Le code JS retire même `loaded_at` du payload
avant l'envoi, donc le serveur ne peut pas le lire.

Ce n'est pas un défaut de conception du formulaire : c'est une validation
posée du mauvais côté.

## Le correctif

`snippet21-garde-serveur-formulaire-demo.php`, à poser dans Code Snippets.

Il applique côté serveur **exactement** les règles que le formulaire impose
déjà côté client. C'est la propriété qui compte : par construction, aucun
visiteur passant par le vrai formulaire ne peut être bloqué, puisqu'il doit
déjà les satisfaire pour que le bouton accepte d'envoyer. Aucune règle
nouvelle, aucun captcha, aucun risque de perdre un lead.

Il s'interpose par `rest_pre_dispatch` et **ne modifie pas le handler
existant**. Le désactiver rend le site à son état actuel.

La garde temporelle n'est pas reprise : `loaded_at` étant retiré du payload
côté client, un humain l'envoie toujours absente. La reprendre bloquerait tout
le monde. Elle reste donc côté JS seul.

### Vérification

11 cas passés contre la logique exacte du snippet, hors WordPress :

| Cas | Verdict |
|---|---|
| Bot réel du 23/11 20h10 | refus 422 (téléphone) |
| Bot réel du 23/11 14h46 | refus 422 (téléphone) |
| Bot réel du 23/11 07h28 | refus 422 (téléphone) |
| Bot remplissant le honeypot | faux succès, sans l'en informer |
| `06 12 34 56 78` | passe |
| `0612345678` | passe |
| `+33 6 12 34 56 78` | passe |
| `0033612345678` | passe |
| `03.21.45.67.89` | passe |
| `01-45-67-89-10` | passe |
| `(+33) 7 65 43 21 09` | passe |

## Deux couches disponibles, non posées

Elles sont volontairement absentes : chacune est une règle **nouvelle**, donc
un risque non nul de refuser un humain. À activer seulement sur décision.

- **Refus des caractères non latins** dans le nom et la société. Aurait attrapé
  les trois soumissions même avec un faux numéro français. Risque : une société
  au nom non latin ne peut plus écrire.
- **Limite par IP** (par exemple 3 soumissions par heure). Risque : un bureau
  derrière une IP partagée se bloque lui-même.

## Ce qui reste ouvert

- Le snippet n'est **pas posé** : il manque l'accès en écriture WordPress.
- **0 demande de démo légitime en 120 jours** sur ce formulaire. Les seules
  entrées sont les 3 robots du 23/11 et trois tests internes (23/09 et 03/10).
  C'est un sujet de conversion, distinct de cet incident, et il mérite d'être
  posé comme tel.
