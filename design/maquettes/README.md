# Maquettes SmartQueue

Ce dossier contient les maquettes officielles de SmartQueue, version 1.0.
Il y a 91 planches : 18 écrans, leurs variantes et les composants.

**Règle : PNG = l'apparence, HTML = les valeurs exactes.**

## Comment utiliser ce dossier

1. Cherchez votre écran dans le tableau plus bas.
2. Ouvrez `page.png` pour voir l'écran complet.
3. Ouvrez le dossier `sections/` pour voir chaque partie de près.
4. Regardez les variantes : chargement, vide, erreur, etc. Il faut toutes les coder.
5. Ouvrez la page dans `html/` pour lire les couleurs, les tailles et les marges.
6. Regardez `components/` avant de créer un bouton, un badge ou une carte.
7. `tokens.md` donne les couleurs et les tailles. `manifest.json` donne la même chose que ce fichier, pour les outils et les agents IA.

Si un écran et la planche officielle `components/fondations.png` sont différents, la planche officielle gagne.
S'il manque un écran ou un texte, demandez. N'inventez rien.

## À ne pas coder

- Les boutons « SCREEN STATES (MOCK-UP) » en bas de certains écrans. Ils servent seulement à changer d'état dans la maquette.
- La ligne « After login: Agent → A1 · Administrator → AD1 » de la page de connexion.
- Le texte « (see S1 · Two-step setup) » de la page du nouveau mot de passe.

Les noms, e-mails, mots de passe et codes visibles sont des exemples.

## Arborescence

```text
design/maquettes/
  README.md
  manifest.json
  tokens.md
  components/
    extraits/
  visiteur/
    mobile/
      01-choisir-un-service/
      02-mon-ticket/
      03-ticket-introuvable/
  personnel/
    desktop/
      04-connexion/
  agent/
    desktop/
      05-choisir-un-guichet/
      06-poste-guichet/
    tablette/
      06-poste-guichet/
  admin/
    desktop/
      07-aujourd-hui/
      08-services/
      09-guichets/
      10-agents/
      11-qr-code/
      12-affiche-qr/
      13-mon-compte/
  affichage/
    tv/
      14-ecran-salle-attente/
  commun/
    mobile/
      15-confidentialite/
      16-page-introuvable/
      17-erreur/
    desktop/
      15-confidentialite/
      16-page-introuvable/
      17-erreur/
      18-session-terminee/
  html/
    index.html
    assets/
    (mêmes dossiers que ci-dessus)
```

Chaque dossier d'écran contient :

- `page.png` : l'état principal ;
- `page-<état>.png` : les variantes ;
- `sections/01-<nom>.png` : les parties de l'état principal ;
- `sections/<état>-01-<nom>.png` : la partie qui change dans une variante.

L'en-tête visiteur, la barre admin et la barre agent sont une seule fois dans `components/`.

## Les 18 écrans

Les URL sont des propositions. La colonne « Variantes » ne compte pas l'état principal.

| N° | Écran | Code | Appareil | URL | Variantes | Sorties |
|---|---|---|---|---|---|---|
| 01 | Choisir un service | V1 | téléphone 360 x 800 | / | 8 | Toucher un service → panneau de confirmation → 02<br>« Go to my ticket » → 02<br>Lien du bas « Privacy and terms » → 15 |
| 02 | Mon ticket | V2 | téléphone 360 x 800 | /t/:token | 11 | « Cancel my ticket » → dialogue → état annulé<br>Servi, absent ou annulé : « Take a new ticket » → 01<br>Panneau Telegram → alerte Telegram activée |
| 03 | Ticket introuvable | V3 | téléphone 360 x 800 | /t/:token (lien inconnu ou ancien) | 0 | « Take a new ticket » → 01 |
| 04 | Connexion du personnel | S1 | ordinateur 1440 x 900 | /login<br>/login/2fa<br>/login/new-password<br>/login/forgot | 9 | Agent → 05<br>Administrateur → code de double authentification → 07<br>Mot de passe oublié → retour à 04<br>Mot de passe temporaire → nouveau mot de passe → 05 (agent) ou configuration de la double authentification (admin)<br>« Privacy and terms » → 15 |
| 05 | Choisir un guichet | A1 | ordinateur 1440 x 900 | /agent (première visite de la session) | 2 | Choisir un guichet → 06 (un guichet « In use » par un autre agent ne peut pas être choisi)<br>« Log out » → 04 |
| 06 | Poste du guichet | A2 | ordinateur 1440 x 1000, tablette 1024 x 768 | /agent | 7 | « Change counter » → 05 (dialogue si un ticket est ouvert)<br>« Log out » → 04 |
| 07 | Aujourd'hui | AD1 | ordinateur 1440 x 1260 | /admin | 3 | Barre latérale → 08, 09, 10, 11<br>Nom dans la barre → 13<br>« Log out » → 04 |
| 08 | Services | AD2 | ordinateur 1440 x 1000 | /admin/services | 7 | Barre latérale → 07, 09, 10, 11<br>Nom dans la barre → 13<br>« Log out » → 04 |
| 09 | Guichets | AD3 | ordinateur 1440 x 960 | /admin/counters | 6 | « Go to Services » quand aucun service existe → 08<br>Barre latérale → 07, 08, 10, 11<br>Nom dans la barre → 13<br>« Log out » → 04 |
| 10 | Agents | AD4 | ordinateur 1440 x 1000 | /admin/agents | 7 | Barre latérale → 07, 08, 09, 11<br>Nom dans la barre → 13<br>« Log out » → 04 |
| 11 | QR code | AD5 | ordinateur 1440 x 900 | /admin/qr | 2 | « Print poster » → 12<br>Barre latérale → 07, 08, 09, 10<br>Nom dans la barre → 13<br>« Log out » → 04 |
| 12 | Affiche QR (A4) | AD6 | ordinateur 794 x 1123 | /admin/qr/print | 0 | Aucune (pas de bouton) |
| 13 | Mon compte | AD7 | ordinateur 1440 x 900 | /admin/account | 1 | Barre latérale → 07, 08, 09, 10, 11<br>« Log out » → 04 |
| 14 | Écran de la salle d'attente | D1 | TV 1920 x 1080 | /display | 3 | Aucune (pas de bouton) |
| 15 | Confidentialité et conditions | L1 | téléphone 360 x 800, ordinateur 1440 x 900 | /privacy | 0 | « Back » → page précédente |
| 16 | Page introuvable | X1 | téléphone 360 x 800, ordinateur 1440 x 900 | toute route inconnue | 0 | « Go to the home page » → 01<br>Ordinateur : « Staff login » → 04 |
| 17 | Erreur | X3 | téléphone 360 x 800, ordinateur 1440 x 900 | pas d'URL : affiché en cas de plantage | 0 | « Go to the home page » → 01<br>« Try again » → nouvel essai |
| 18 | Session terminée | X4 | ordinateur 1440 x 900 | pas d'URL : dialogue au-dessus d'une page du personnel | 0 | « Log in again » → 04 |

## Images

- Les images sont en taille double (2x) pour garder un texte net. Un écran de 360 px fait 720 px de large.
- Elles viennent des exports PDF. Le nombre de couleurs est réduit à 256 pour des fichiers plus légers. Ne prenez pas une couleur dans une image : lisez-la dans `tokens.md`.
- Certaines pages sont plus hautes que la taille prévue. L'image montre toute la page : poste du guichet (1202 à 1258 px), erreur de « Aujourd'hui » (1289 px), compte désactivé (930 px).
- `components/fondations.png` était sur deux pages du PDF. Les deux moitiés sont assemblées.

## Version HTML

Ouvrez `html/index.html` par double-clic. Tout marche sans internet.
Cette version est une référence. **Ce n'est pas du code de production** : ne la copiez pas dans `frontend/`.

Dans l'écran 14, la carte du nouvel appel clignote en vert clair pendant environ 5 secondes. L'image PNG montre la carte blanche.

Les pages ont besoin de JavaScript pour s'afficher. Les fichiers nécessaires sont dans `html/assets/` :

- `support.js` : le moteur de l'outil de design ;
- `react.production.min.js` et `react-dom.production.min.js` : React 18.3.1 ;
- `composants.js` : la barre admin et la barre agent, partagées par les pages ;
- `fonts/` : Plus Jakarta Sans et JetBrains Mono (licence SIL Open Font License 1.1).

## Planches non classées

Aucune. Les 91 planches ont une place.

## Points à confirmer

Les maquettes ne disent pas toujours la même chose. L'équipe doit décider :

1. **Écran TV** : la planche officielle montre « Now calling » en blanc sur vert. L'écran 14 le montre en bleu et vert sur blanc.
2. **Taille du ticket sur la TV** : 260 px sur la planche officielle, 250 px dans l'écran 14.
3. **Bouton « Call next »** : 88 px de haut sur la planche officielle, 112 px sur ordinateur et 96 px sur tablette dans l'écran 06.
4. **Couleur « Absent »** : rouge sur la planche officielle, orange dans les écrans 06 et 07.
5. **Guichets occupés (écran 05)** : les guichets 1 et 3 disent « In use by… » mais ont l'air actifs. Seul le guichet 5 a l'air bloqué. La règle dit qu'un guichet occupé ne peut pas être choisi.
6. **Écran 09, « Form error »** : la planche montre une notification d'erreur du serveur, pas une erreur dans le formulaire. L'erreur de champ du formulaire guichet n'est pas dessinée.
7. **« Cancel my ticket » (écran 02)** : la zone tactile fait 44 px de haut. La règle est de 48 px au minimum.
8. **Petits textes de la TV** : l'écran 14 a des textes de 26, 28 et 30 px. La règle est de 32 px au minimum.
