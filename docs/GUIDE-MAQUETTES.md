# Guide des maquettes

Ce guide explique comment utiliser les maquettes de SmartQueue.
Une maquette est le dessin d'un écran, fait avant le code.
Les fichiers sont dans [design/maquettes/](../design/maquettes/README.md). Ce guide décrit la version 1.3.

**Règle principale : PNG = l'apparence, HTML = les valeurs exactes.**

## 1. L'arborescence

```text
design/maquettes/
  README.md            tableau des 18 écrans et corrections des versions 1.1 à 1.3
  manifest.json        la même liste, pour les outils et les agents IA
  tokens.md            couleurs, polices, tailles, coins, ombres
  components/          les composants partagés
    extraits/          variantes de composants
  visiteur/mobile/     écrans 01 à 03
  personnel/desktop/   écran 04
  agent/desktop/       écrans 05 et 06
  agent/tablette/      écran 06, version tablette
  admin/desktop/       écrans 07 à 13
  affichage/tv/        écran 14
  commun/mobile/       écrans 15 à 17, version téléphone
  commun/desktop/      écrans 15 à 18, version ordinateur
  html/                les mêmes écrans en HTML
```

### Les noms

Tous les noms de dossiers et d'images sont en minuscules, sans accent, avec des tirets.

| Forme | Exemple | Contenu |
|---|---|---|
| `<zone>/<appareil>/<numéro>-<nom>/` | `visiteur/mobile/02-mon-ticket/` | un écran |
| `page.png` | `visiteur/mobile/02-mon-ticket/page.png` | l'état principal |
| `page-<état>.png` | `visiteur/mobile/02-mon-ticket/page-appele.png` | une variante |
| `sections/<numéro>-<nom>.png` | `visiteur/mobile/02-mon-ticket/sections/01-carte-ticket.png` | une partie de l'état principal |
| `sections/<état>-<numéro>-<nom>.png` | `visiteur/mobile/02-mon-ticket/sections/bientot-01-carte-ticket-bientot.png` | une partie qui change dans une variante |
| `html/<même chemin>.html` | `html/visiteur/mobile/02-mon-ticket/page-appele.html` | la même page en HTML |

## 2. Trouver un écran

Il y a trois moyens :

- **Le tableau du [README](../design/maquettes/README.md#les-18-écrans).** Il donne le numéro, le code (V2, A1…), l'URL et les sorties.
- **`html/index.html`.** Ouvrez-le par double-clic. Il liste tous les écrans et leurs variantes. Il marche sans internet.
- **[manifest.json](../design/maquettes/manifest.json).** Cherchez l'`id` (`02-mon-ticket`) ou le `designCode` (`V2`).

Les tickets GitHub utilisent les codes. « V2 » dans un ticket est l'écran 02.

### L'ordre de lecture

1. `page.png` : voir l'écran complet.
2. `sections/` : voir chaque partie de près.
3. `page.html`, dans `html/` : lire les tailles, les marges et les couleurs exactes.
4. Les variantes, dans le même ordre.

Pour lire une valeur, ouvrez la page HTML dans le navigateur. Faites un clic droit, puis « Inspecter ».

Les PNG sont en taille double. Un écran de 360 px fait 720 px de large. Ne mesurez pas une taille dans un PNG.

## 3. Les composants

Un composant est un morceau d'écran réutilisé, comme un bouton.

- **La planche officielle gagne.** C'est `components/fondations.png`. Si un écran est différent, suivez la planche.
- **Construisez chaque composant une seule fois, puis réutilisez-le.** Ne copiez pas le code d'un bouton dans chaque page.
- Avant de créer un composant, regardez s'il existe déjà dans `frontend/src/components/`. Le ticket SQ-11 crée les composants partagés.

La colonne « Écrans » vient de `manifest.json`.

**Références**

| Fichier dans `components/` | À quoi ça sert | Écrans |
|---|---|---|
| `fondations.png` | La planche officielle, avec tout le reste | tous |
| `couleurs.png` | Les couleurs officielles | tous |
| `typographie.png` | Les tailles et graisses de texte | tous |

**Communs**

| Fichier dans `components/` | À quoi ça sert | Écrans |
|---|---|---|
| `boutons.png` | Tous les boutons et leurs états | 01, 02, 03, 04, 06, 11, 13, 16, 17 |
| `badges-statut.png` | Montrer un statut : Open, Waiting, Served… | 06, 07, 09, 10 |
| `champs-formulaire.png` | Saisir une valeur, normale ou en erreur | 04, 08, 09, 10, 13 |
| `notifications-toast.png` | Dire qu'une action a réussi ou échoué | 02, 06, 08, 09 |
| `bandeau-connexion.png` | Dire que la connexion est perdue | 01, 02, 04, 06 |
| `squelette-chargement.png` | Remplacer le contenu pendant le chargement | 01, 02, 05, 07, 08, 09, 10, 11 |
| `dialogue-confirmation.png` | Demander une confirmation | 02, 06, 08, 10, 13, 18 |
| `etat-vide.png` | Dire qu'il n'y a rien, avec une action | 01, 05, 06, 07, 08, 09, 10, 11 |

**Visiteur et pages communes**

| Fichier dans `components/` | À quoi ça sert | Écrans |
|---|---|---|
| `en-tete-visiteur.png` | Le haut des pages visiteur | 01, 03, 15, 16, 17 |
| `extraits/en-tete-mon-ticket.png` | Le haut de la page ticket, avec « Live » | 02 |
| `extraits/en-tete-commun-bureau.png` | Le haut des pages communes, sur ordinateur | 15, 16, 17 |
| `carte-service.png` | Choisir un service | 01 |
| `carte-ticket-attente.png`, `carte-ticket-bientot.png`, `carte-ticket-appele.png`, `carte-ticket-servi.png`, `carte-ticket-absent.png`, `carte-ticket-annule.png` | Montrer le ticket selon son état | 02 |

**Agent**

| Fichier dans `components/` | À quoi ça sert | Écrans |
|---|---|---|
| `barre-agent.png` | Le haut du poste agent | 06 |
| `extraits/barre-agent-sans-guichet.png` | La même barre, avant le choix du guichet | 05 |
| `extraits/barre-agent-tablette.png` | La même barre, sur tablette | 06 |
| `bouton-appeler-suivant.png` | Appeler le visiteur suivant | 06 |

**Administration**

| Fichier dans `components/` | À quoi ça sert | Écrans |
|---|---|---|
| `barre-laterale-admin.png` | Le menu de l'administration | 07, 08, 09, 10, 11, 13, 18 |
| `tableau-admin.png` | Montrer une liste | 08, 09, 10 |
| `panneau-formulaire.png` | Ajouter ou modifier un élément | 08, 09, 10 |
| `extraits/interrupteur.png` | Activer ou désactiver | 09 |
| `tuile-resume.png` | Montrer un chiffre du jour | 07 |

**TV**

| Fichier dans `components/` | À quoi ça sert | Écrans |
|---|---|---|
| `blocs-affichage-tv.png` | Les blocs de la TV, sur la planche officielle | 14 |
| `bloc-appel-tv.png` | L'appel en cours, sur la TV | 14 |
| `ligne-appel-recent.png` | Un appel récent, sur la TV | 14 |

## 4. Les tokens : couleurs, polices et marges

Un token est une valeur de design avec un nom. La liste est dans [tokens.md](../design/maquettes/tokens.md).

Dans le code, chaque token est une variable CSS. Le nom commence par `--sq-`.

```css
:root {
  --sq-navy-900: #00224F;
  --sq-navy-700: #0B3A7A;
  --sq-green-700: #007A2E;
  --sq-red: #B42318;
  --sq-ink: #172033;
  --sq-line: #DDE2EA;
  --sq-font: "Plus Jakarta Sans", sans-serif;
}
```

À faire :

```css
.button { background: var(--sq-navy-900); }
```

À ne pas faire :

```css
.button { background: #00224F; }
```

- N'écrivez jamais une couleur, une police ou une marge directement dans un composant.
- Le vert `#00902F` sert seulement au grand texte et à la décoration. Pour un petit texte sur blanc, prenez `#007A2E`.
- Un statut a toujours une icône ou un point, et un mot. Jamais la couleur seule.
- Les échelles de marges et les valeurs « à confirmer » de `tokens.md` ne sont pas décidées. Demandez avant de les fixer.

Le ticket SQ-11 donne `--color-primary` comme exemple de nom. Ce guide utilise `--sq-`. Le nom final est à confirmer dans la pull request de SQ-11.

## 5. Le HTML des maquettes n'est pas du code de production

Le HTML sert à lire des valeurs. **Ne le copiez jamais dans `frontend/`.**
Il est fait par un outil de design. Il a ses propres scripts et des données d'exemple.
Écrivez de vrais composants React en JavaScript.

Ne codez pas non plus :

- les boutons « SCREEN STATES (MOCK-UP) » en bas de certains écrans ;
- les notes comme « After login: Agent → A1 » ;
- les noms, e-mails, mots de passe et codes. Ce sont des exemples.

## 6. Les états et les sorties

Un écran n'est pas fini avec sa page principale. Il faut aussi coder ses autres états, comme ils sont dessinés :

| État | Exemple |
|---|---|
| Chargement | `visiteur/mobile/01-choisir-un-service/page-chargement.png` |
| Vide | `admin/desktop/08-services/page-vide.png` |
| Erreur | `admin/desktop/07-aujourd-hui/page-erreur.png` |
| Hors ligne | `visiteur/mobile/02-mon-ticket/page-hors-ligne.png` |

Si un état n'est pas dessiné pour votre écran, demandez. Ne le dessinez pas vous-même.

Les textes de l'application restent en anglais, exactement comme sur la maquette.

### Où va chaque bouton

Dans `manifest.json`, la liste `exits` dit où va chaque bouton. Exemple pour l'écran 02 :

```json
"exits": [
  "« Cancel my ticket » → dialogue → état annulé",
  "Servi, absent ou annulé : « Take a new ticket » → 01",
  "Panneau Telegram → alerte Telegram activée"
]
```

Le nombre est le numéro de l'écran d'arrivée. La même liste est dans le tableau du README.

## 7. La version 1.3

C'est la version finale. Les maquettes n'ont plus de doute de design ouvert. Les listes sont dans le [README des maquettes](../design/maquettes/README.md#version-13).

Les valeurs à utiliser :

| Sujet | Valeur |
|---|---|
| Statut « Absent » | rouge partout. Badge : texte `#A3241A` sur `#FDECEA`. Bouton : texte `#A3241A`, bordure `#F3B8B2`. Barres et légende de l'écran 07 : `#B42318` |
| Bouton de danger | `#B42318` |
| Vert de la TV | Green 700, `#007A2E` |
| TV | ticket 250 px, guichet 120 px, aucun texte sous 32 px, heures des appels récents comprises |
| Bloc « Now calling » (planche et écran 14) | carte blanche sur navy, sans cadre vert. Étiquette `#00611F`, ticket `#00224F`, guichet `#007A2E` |
| « Call next » | 112 px de haut sur ordinateur, 96 px sur tablette |
| Liens secondaires du visiteur : « Cancel my ticket », « Not now », « Go to the home page »… | 48 px de haut au minimum |
| Guichet occupé (écran 05) | bordure en tirets, numéro gris, « In use · <nom> », pas de clic |

L'écran 09 a maintenant deux états d'erreur :

| Fichier dans `admin/desktop/09-guichets/` | Ce qu'il montre |
|---|---|
| `page-erreur-serveur.png` | la notification « Service unavailable, please try again ». Dans la version 1.0, cette image s'appelait `page-formulaire-erreur.png` |
| `page-formulaire-erreur.png` | le formulaire, avec le champ « Name » en erreur. C'est une nouvelle image |

L'icône orange du message « Create a service first. » (écran 09) est un avertissement, pas la couleur « Absent ».

## 8. Un écran manque ou n'est pas clair

1. Cherchez encore dans `manifest.json` et dans le README.
2. Posez la question dans le ticket GitHub. Mettez une capture.
3. Attendez la réponse. Écrivez « à définir » s'il faut noter le point quelque part.

**N'inventez jamais un écran, un texte ou une fonction.**

## 9. Mettre à jour les maquettes

1. Créez une branche `design/<nom-court>` depuis `main`.
2. Remplacez le fichier par le nouveau, **avec le même nom**. Les liens restent bons.
3. Faites la même chose pour le PNG, ses `sections/` et la page HTML. Ils doivent montrer la même chose.
4. Mettez à jour `manifest.json`. Changez aussi le README et `tokens.md` si besoin.
5. Vérifiez que `manifest.json` est valide (Git Bash, à la racine) :

   ```bash
   python -m json.tool design/maquettes/manifest.json > /dev/null && echo OK
   ```

6. Faites un commit, par exemple `docs(design): update ticket screen`, puis une pull request vers `main`.

N'ajoutez pas de zip. Gardez chaque fichier sous 5 Mo.
