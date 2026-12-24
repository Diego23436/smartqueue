# Tokens de design

Un token est une valeur de design partagée : une couleur, une taille, une marge.
Version 1.3 des maquettes. Les valeurs viennent du HTML. « à confirmer » veut dire que le choix n'est pas sûr.

## Couleurs principales

| Nom | Valeur | Usage |
|---|---|---|
| Navy 900 | `#00224F` | marque, titres, boutons principaux |
| Navy 700 | `#0B3A7A` | survol |
| Navy 50 | `#E6ECF5` | état en attente, panneaux clairs |
| Green 600 | `#00902F` | marque, grand texte et décoration seulement |
| Green 700 | `#007A2E` | « go », appelé, petit texte sur blanc, vert de la TV |
| Green 50 | `#E3F4E8` | servi |
| Ink | `#172033` | texte |
| Slate | `#5E6878` | texte secondaire |
| Line | `#DDE2EA` | bordures |
| Mist | `#F3F5F8` | fond |
| Red | `#B42318` | danger, erreurs, boutons de danger, part « Absent » des barres et de la légende (écran 07) |
| Red clair | `#FDECEA` | fond des erreurs et du badge « Absent » |
| Red texte | `#A3241A` | texte « Absent » : badge sur `#FDECEA`, bouton sur blanc |
| Red bordure | `#F3B8B2` | bordure du bouton « Absent » |
| Amber 50 | `#FDF0D2` | bandeau de connexion |
| Texte sur Amber | `#6B4300` | texte du bandeau de connexion |
| Focus | `#6C9BEA` | contour au clavier |

## Autres couleurs vues dans les écrans

Ces couleurs ne sont pas sur la planche officielle. Leur usage est à confirmer.

| Valeur | Où |
|---|---|
| `#3E4A5E` | texte secondaire foncé |
| `#00611F` | petit texte vert sur `#E3F4E8` |
| `#C9D0DB` | bordure des boutons et des champs |
| `#9FB0CC` | texte clair sur fond navy, points de la file |
| `#E4E8EE` | bouton désactivé |
| `#FEF0E1` et `#9A3D00` | icône d'avertissement du message « Create a service first. », écran 09. Ce n'est pas la couleur « Absent ». |
| `#8A97AD` | numéro d'un guichet occupé |
| `#F6F8FB` | fond d'un guichet occupé |
| `#3DBE63` et `#5FD283` | verts du logo sur fond navy |
| `#00183A` | fond de l'écran TV |
| `#7FDC9C` | guichets des appels récents, TV |
| `#FFD58A` | texte « Reconnecting… », TV |

## Texte

- Police : Plus Jakarta Sans, graisses 400, 500, 600, 700 et 800.
- Codes et clés : JetBrains Mono, graisses 500 et 700.
- Chiffres des tickets : largeur fixe (`tabular-nums`).

| Usage | Taille | Graisse |
|---|---|---|
| Numéro de ticket (planche officielle) | 72 px | 800 |
| Numéro de ticket (écran 02) | 80 px, espacement -0.03em | 800 |
| Titre | 28 px | 800 |
| Sous-titre | 18 px | 700 |
| Texte, téléphone | 15 px | 400 |
| Texte, personnel | 14 px | 400 |
| Étiquette en majuscules | 12 px, espacement 0.1em | 700 |

## Écran TV

| Élément | Planche officielle | Écran 14 |
|---|---|---|
| Numéro du ticket | 250 px | 250 px |
| Guichet | 120 px | 120 px |
| Plus petit texte | 32 px | 32 px, heures des appels récents comprises |

Le bloc « Now calling » est le même sur la planche officielle et dans l'écran 14 :

| Partie | Couleur |
|---|---|
| Carte | blanc `#FFFFFF`, sur le fond navy de la TV `#00183A`. Pas de cadre vert |
| Étiquette « Now calling » | `#00611F` |
| Numéro du ticket | Navy 900 `#00224F` |
| Guichet et flèche | Green 700 `#007A2E` |

## Tailles des boutons et des zones tactiles

| Élément | Planche officielle | Écrans |
|---|---|---|
| Bouton visiteur | 52 px | 52 ou 54 px |
| Bouton personnel | 44 px | 34 à 52 px |
| « Call next » | 112 px sur ordinateur, 96 px sur tablette | 112 px et 96 px |
| Liens secondaires visiteur : « Cancel my ticket », « Not now », « Go to the home page »… | 48 px au minimum | 48 px ou plus, sauf « Privacy and terms » (écran 01) et « Back » (écran 15), dessinés plus petits. Codez-les avec une zone de 48 px |
| Zone tactile sur téléphone | 48 px au minimum | même règle |
| Champ de formulaire | 46 px | 46 px ou plus |

## Guichet occupé (« In use »)

| Élément | Valeur |
|---|---|
| Bordure | `1px dashed #DDE2EA` |
| Fond | `#F6F8FB` |
| Numéro | fond `#8A97AD` |
| Texte | « In use · <nom> » en `#6B4300` |
| Clic | impossible |

## Coins arrondis

| Valeur | Usage |
|---|---|
| 8 px, 10 px, 12 px | boutons, champs, petits blocs |
| 14 px, 16 px, 18 px | cartes et tableaux |
| 22 px | carte du ticket |
| 24 px 24 px 0 0 | panneau du bas, téléphone |
| 40 px | grand bloc de la TV |
| 999 px | badges |

## Ombres

| Usage | Valeur |
|---|---|
| Notification | `0 14px 34px rgba(0,20,48,.28)` |
| Dialogue | `0 24px 60px rgba(0,20,48,.3)` |
| Panneau de formulaire | `-16px 0 40px rgba(0,20,48,.18)` |
| Panneau du bas, téléphone | `0 -12px 32px rgba(0,0,0,.18)` |
| Bouton « Call next » | `0 10px 24px rgba(0,34,79,.22)` |
| Carte « bientôt votre tour » | `0 14px 30px rgba(0,34,79,.28)` |

## Marges

Il n'y a pas d'échelle officielle. Les valeurs les plus fréquentes sont 4, 6, 8, 10, 12, 14, 16, 18, 20, 24 et 28 px.
Une échelle fixe est à confirmer.

## Règle d'accessibilité

Chaque statut montre une icône ou un point, et un mot. Jamais la couleur seule.
