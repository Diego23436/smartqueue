# Méthodologie de SmartQueue

Ce document dit ce que nous construisons et comment nous travaillons.
État du dépôt décrit ici : 24 décembre 2026.

- **à définir** : personne n'a encore décidé.
- **à confirmer** : il y a une proposition, l'équipe doit la valider.
- **prévu** : décidé ou écrit dans un ticket, mais pas encore dans `main`.

Les étapes de travail avec Git sont dans [CONTRIBUTING.md](../CONTRIBUTING.md). Si ce document et CONTRIBUTING.md sont différents, CONTRIBUTING.md gagne.

## 1. Le but et les utilisateurs

SmartQueue remplace la file d'attente d'un bureau par une file numérique. Le visiteur prend un ticket sur son téléphone et suit son tour.

Une installation sert un seul bureau. Ce bureau a plusieurs services et plusieurs guichets.

| Utilisateur | Appareil | Connexion |
|---|---|---|
| Visiteur | téléphone, 360 x 800 | aucun compte |
| Agent | ordinateur 1440 x 900 ou tablette 1024 x 768 | e-mail et mot de passe |
| Administrateur | ordinateur | e-mail, mot de passe et code de double authentification |
| Écran de la salle d'attente | TV, 1920 x 1080 | aucun bouton |

La phase 2 ajoute Android et iOS, avec la même API. Elle n'est pas dans le travail actuel.

### Les règles du cours

- Résoudre un vrai problème.
- Utiliser des microservices (plusieurs petits programmes séparés).
- Travailler en groupe avec des tickets.
- Chaque membre pousse ses propres commits.
- L'enseignant valide le travail.
- L'application ne doit pas être trop longue à construire.

### L'équipe

| Membre | GitHub | Travail principal |
|---|---|---|
| Nzokou Kengne Forlan | Diego23436 | responsable du groupe, relecture, base de données, tickets lourds, aide aux membres bloqués |
| Kengni Holy Wealth | King-Wealth247 | back-end et une partie du front-end |
| Fondzeyuf Bradly | bradly2025 | surtout le front-end |
| Kuetche Merveille | Clauidele25 | tickets front-end |

## 2. La stack

La stack est la liste des outils techniques.

| Partie | Choix | État |
|---|---|---|
| Back-end | Python 3.12 avec Flask | décidé |
| Accès à la base | Flask-SQLAlchemy et Flask-Migrate | dans `ticket-service` |
| Tests back-end | pytest | proposé, à confirmer. Déjà utilisé dans `ticket-service` |
| Front-end | React en JavaScript. Pas de TypeScript | décidé |
| Outil du front-end | Vite | dans les pull requests ouvertes, à confirmer |
| Base de données | PostgreSQL, une base par service | à confirmer. En local, `ticket-service` utilise SQLite par défaut |
| Redis (mémoire rapide) | limites et cache | proposé, à confirmer |
| Serveur web | Nginx : sert le front-end et transmet `/api/...` aux services | prévu |
| Déploiement | Docker Compose d'abord ; Kubernetes en petite étape finale, à confirmer avec l'enseignant | voir partie 11 |
| Applications mobiles | React Native avec Expo | proposé pour la phase 2 |

## 3. L'architecture en résumé

Une seule application React a quatre zones : visiteur, agent, administration et affichage. Elle parle aux services par une API (REST, JSON, HTTPS).

| Service | Ce qu'il fait | Tables | État |
|---|---|---|---|
| office-service | connexion, double authentification, sessions, comptes, services, guichets, QR code | `services`, `counters`, `users`, sessions, `audit_log` | prévu. Du code existe sur des branches |
| ticket-service | tickets, file, appel suivant, servi, absent, annulation, position, attente, affichage TV, chiffres du jour | `tickets`, `daily_counters`, `idempotency_keys` | squelette dans `main` |
| notify-service | alerte Telegram quand il reste 3 personnes | `telegram_links`, `alerts` | prévu, optionnel |

Règles entre les services :

- Chaque service a sa propre base. Il ne lit jamais la base d'un autre service. Il appelle son API.
- Si notify-service est arrêté, les tickets marchent normalement.

Règles de l'API :

- Les routes commencent par `/api/office/...` et `/api/ticket/...`. Il n'y a pas de numéro de version dans la version 1 (décision 3).
- Le téléphone, le poste agent et la TV relisent les données toutes les 3 secondes (polling).
- Une erreur a la forme `{ "code", "message", "requestId" }`. L'écran montre `message` sans le changer (décision 2).

### Les documents de référence

- [Architecture du système](architecture/smartqueue-system-architecture.pdf)
- [Spécification des exigences (SRS)](architecture/smartqueue-software-requirements-specification.pdf)

À savoir quand vous les lisez :

- **Le SRS est à jour.** Les 11 décisions de l'équipe sont dans sa partie 4.3. Les tests finaux sont dans sa partie 9.3.
- **Le document d'architecture est plus ancien.** Il montre encore `/api/v1`, Argon2id, une session de 15 minutes, TypeScript, GitLab et un cluster Kubernetes. Si une ligne est différente, les 11 décisions de la [partie 14](#14-les-11-décisions) s'appliquent.
- **Déploiement.** Docker Compose d'abord ; Kubernetes en petite étape finale, à confirmer avec l'enseignant.

## 4. Le dépôt

### Ce qui existe

```text
.env.example                 réglages d'exemple, sans vrai secret
.github/                     CODEOWNERS, modèles d'issue et de pull request
  workflows/                 vide
AGENTS.md, CLAUDE.md         points d'entrée pour les agents IA
CONTRIBUTING.md              règles de travail (en anglais)
README.md                    présentation courte
contracts/                   vide
deploy/                      vide
design/maquettes/            les maquettes
docs/
  GUIDE-MAQUETTES.md         comment utiliser les maquettes
  METHODOLOGIE.md            ce document
  architecture/              architecture et SRS, en PDF
  sprints/                   vide
frontend/                    vide
services/
  office-service/            vide
  ticket-service/            squelette Flask : route /health, tests, Makefile
```

`ticket-service` écoute sur le port 5002. Il n'a pas encore de route pour les tickets.

### Le travail en cours, pas encore dans `main`

| Branche | Contenu | Pull request |
|---|---|---|
| `chore/SQ-02-pre-commit` | vérifications avant chaque commit | [30](https://github.com/Diego23436/smartqueue/pull/30), ouverte |
| `feat/SQ-06-frontend-skeleton` | squelette React et pipeline front-end | [31](https://github.com/Diego23436/smartqueue/pull/31), ouverte |
| `feat/SQ-11-components` | composants partagés | [32](https://github.com/Diego23436/smartqueue/pull/32), ouverte |
| `ci/SQ-03-python-pipeline` | pipeline des services Python | pas encore |
| `feat/SQ-04-office-skeleton` | squelette d'office-service, port 5001 | pas encore |
| `feat/SQ-07-services-counters` | services et guichets | pas encore |
| `feat/SQ-08-login-roles` | comptes, connexion et rôles | pas encore |

### Les dossiers et fichiers prévus

| Chemin | Contenu | Ticket |
|---|---|---|
| `.github/workflows/` (prévu) | pipelines | SQ-03, SQ-06, SQ-12 |
| `frontend/src/` (prévu) | application React | SQ-06, SQ-11 |
| `services/office-service/app/` (prévu) | code d'office-service | SQ-04 |
| `services/notify-service/` (prévu, optionnel) | alerte Telegram | SQ-23 |
| `contracts/office-service.json` (prévu) | exemples de réponses entre services | SQ-09 |
| `docker-compose.yml` et un `Dockerfile` par partie (prévu) | démarrage complet | SQ-18 |
| `deploy/init-db.sh` (prévu) | une base par service | SQ-18 |
| `docs/acceptance.md` (prévu) | résultats des tests finaux | SQ-24 |

## 5. Les 18 écrans

Les images sont dans [design/maquettes/](../design/maquettes/README.md). Le mode d'emploi est dans [GUIDE-MAQUETTES.md](GUIDE-MAQUETTES.md).
Les URL sont des propositions, à confirmer, sauf `/agent` pour l'écran 06 (décision 9). La colonne « Ticket » vient de GitHub.

| N° | Écran | Code | URL | Ticket |
|---|---|---|---|---|
| 01 | Choisir un service | V1 | `/` | SQ-15 |
| 02 | Mon ticket | V2 | `/t/:token` | SQ-15 |
| 03 | Ticket introuvable | V3 | `/t/:token` (lien inconnu ou ancien) | SQ-15 |
| 04 | Connexion du personnel | S1 | `/login`, `/login/2fa`, `/login/new-password`, `/login/forgot` | SQ-16 pour `/login`. Le reste : à définir |
| 05 | Choisir un guichet | A1 | `/agent` (première visite de la session) | SQ-16 |
| 06 | Poste du guichet | A2 | `/agent` | SQ-16 |
| 07 | Aujourd'hui | AD1 | `/admin` | SQ-21 |
| 08 | Services | AD2 | `/admin/services` | SQ-21 |
| 09 | Guichets | AD3 | `/admin/counters` | SQ-21 |
| 10 | Agents | AD4 | `/admin/agents` | SQ-21 |
| 11 | QR code | AD5 | `/admin/qr` | SQ-22 |
| 12 | Affiche QR (A4) | AD6 | `/admin/qr/print` | SQ-22 |
| 13 | Mon compte | AD7 | `/admin/account` | à définir |
| 14 | Écran de la salle d'attente | D1 | `/display` | SQ-17 |
| 15 | Confidentialité et conditions | L1 | `/privacy` | à définir |
| 16 | Page introuvable | X1 | toute route inconnue | SQ-17 |
| 17 | Erreur | X3 | pas d'URL, affichée en cas de plantage | à définir |
| 18 | Session terminée | X4 | pas d'URL, dialogue sur une page du personnel | à définir. SQ-16 demande seulement le message |

## 6. Les phases

**Découpage proposé, à valider par l'équipe.** Les dates et la répartition sont à définir.

1. **Mise en place** : Docker Compose, début de la CI, schémas des bases.
2. **office-service** : connexion, double authentification, comptes, services, guichets. Écrans 04 et 07 à 13.
3. **ticket-service** : prendre un ticket, file, appel suivant, servi, absent, annulation. Écrans 01 à 03, 05 et 06.
4. **Affichage et pages communes** : écran 14, chiffres du jour (07), écrans 15 à 18.
5. **notify-service et vérifications** : Telegram, tests de sécurité, test de charge, liste de lancement.
6. **Fin** : petite étape Kubernetes (à confirmer avec l'enseignant) et démonstration.

GitHub a déjà un autre découpage, en sprints. Ils n'ont pas de date de fin.

| Sprint GitHub | Tickets |
|---|---|
| 0 - Foundations | SQ-01 à SQ-06 |
| 1 - Core services | SQ-07 à SQ-12 |
| 2 - MVP | SQ-13 à SQ-17 |
| 3 - Containers and admin | SQ-18 à SQ-23 |
| 4 - Finalisation | SQ-24 et SQ-25 |

Le lien entre les phases et les sprints est à définir. Exemple : Docker Compose est en phase 1, mais dans le sprint 3 sur GitHub.
Tant que rien n'est décidé, suivez votre ticket GitHub.

## 7. Les tickets

- Les tickets sont des [issues GitHub](https://github.com/Diego23436/smartqueue/issues). Leur nom est `SQ-<numéro>`.
- Le tableau de suivi est le projet GitHub « SmartQueue ».
- Prenez seulement un ticket qui vous est assigné. Un ticket à la fois.
- Lisez tout le ticket : but, étapes, critères d'acceptation, dépendances.
- Restez dans le ticket. Une autre idée devient un autre ticket.

Les étapes complètes sont dans [CONTRIBUTING.md, partie 2](../CONTRIBUTING.md#part-2-work-on-a-ticket-repeat-for-every-ticket).

## 8. Les branches et les commits

- `main` est la branche stable. Personne ne pousse directement dessus.
- Il n'y a pas de branche `dev` pour le moment.
- Un ticket = une branche depuis `main` = une pull request vers `main`.
- Nom de branche : `type/SQ-<numéro>-nom-court`. Exemple : `feat/SQ-07-services-counters`.
- Les maquettes utilisent une branche `design/...`.

Pour les commits :

- Messages courts et clairs, en anglais.
- Format Conventional Commits : `type(scope): message`. Les types sont dans [CONTRIBUTING.md](../CONTRIBUTING.md#step-3-work-and-save-often-commit).
- Chaque membre fait ses propres commits, avec son nom.
- Jamais de ligne Co-Authored-By. Jamais de mention de Claude ou d'une IA dans un commit ou une pull request.

## 9. Les pull requests et les relectures

| Auteur | Relecteur |
|---|---|
| Diego23436 (Forlan) | King-Wealth247 |
| King-Wealth247 | Diego23436 |
| bradly2025 | Diego23436, ou Clauidele25 pour une petite pull request front-end |
| Clauidele25 | Diego23436 |

Une pull request est fusionnée seulement si :

- la CI est verte ;
- le relecteur a approuvé.

Ne fusionnez jamais votre propre pull request. La fusion se fait avec « Squash and merge ».
La liste complète est dans la [Definition of Done](../CONTRIBUTING.md#definition-of-done).

## 10. Les tests

- La couverture des tests est d'au moins 80 %.
- Chaque règle de sécurité a un test avec un utilisateur autorisé et un test avec un utilisateur refusé.
- Services Python : `make lint` et `make test`.
- Front-end : `npm run lint` et `npm test -- --run` (quand le squelette sera dans `main`).
- Le [SRS](architecture/smartqueue-software-requirements-specification.pdf) donne un exemple de test avec pytest (partie 9.1) et les tests finaux TC-01 à TC-12 (partie 9.3).

## 11. La CI/CD et le déploiement

La CI est une suite de vérifications automatiques. La CD prépare et livre l'application.

**Aujourd'hui, `main` n'a aucun pipeline.** Le dossier `.github/workflows/` est vide.

Proposition avec GitHub Actions, à confirmer, pour chaque pull request :

1. lint (vérification du style) ;
2. tests ;
3. recherche de secrets avec gitleaks ;
4. construction des images Docker.

| Sujet | État |
|---|---|
| Registre d'images | à définir. SQ-19 propose GitHub Container Registry |
| Cible de déploiement | à définir |
| Serveur | à définir |

**Déploiement : Docker Compose d'abord ; Kubernetes en petite étape finale, à confirmer avec l'enseignant.**
Chaque partie a son propre `Dockerfile`. Un seul `docker-compose.yml` démarre le tout (prévu, SQ-18).

## 12. Les règles de sécurité et de qualité

Ces règles sont l'objectif du projet. Elles ne sont pas encore codées.

**Le serveur décide, l'application affiche.**

- Ne faites jamais confiance à un prix, un rôle, un identifiant, une position, un guichet ou un statut envoyé par le navigateur.

**Les accès**

- Chaque service vérifie le rôle sur chaque route admin.
- Une personne qui n'est pas admin reçoit 404 sur une route admin.
- Les administrateurs utilisent la double authentification.
- Le lien d'un visiteur contient toujours un jeton aléatoire, jamais le numéro du ticket. Dans la base, les identifiants peuvent être des nombres entiers.
- La session est un jeton valable 8 heures, dans un cookie httpOnly (un cookie que le JavaScript ne peut pas lire). Un administrateur est déconnecté après 30 minutes sans action.
- Le guichet de « Call next » est lu par le serveur dans la session de l'agent.
- La TV lit ses données avec une clé d'affichage en lecture seule.

**Les secrets**

- Aucun secret dans le front-end ni dans Git.
- `.env` est dans `.gitignore`.
- gitleaks cherche les secrets avant chaque commit et dans la CI (prévu).

**Les données reçues**

- Le serveur vérifie chaque donnée avec un schéma.
- La base a aussi des règles CHECK.
- Le texte d'un utilisateur est affiché comme du texte, jamais comme du HTML.
- Les requêtes SQL sont toujours paramétrées.

**Les mots de passe**

- Ils sont stockés avec bcrypt.
- Après 5 essais, il y a une pause de 15 minutes.
- Le message est le même pour un mauvais e-mail et un mauvais mot de passe.
- Un mot de passe temporaire est changé à la première connexion.

**Les abus**

- Un téléphone a un seul ticket ouvert.
- Il y a des limites par IP, par appareil et par compte.
- Chaque écriture a une clé d'idempotence (deux clics font une seule action).

**Les écrans**

- Chaque écran gère le chargement, le vide et l'erreur.
- Un appel s'arrête après 8 secondes.
- Une liste montre 50 lignes au maximum par page.
- La page « Privacy and terms » est accessible depuis la page visiteur, la connexion et « My account ».

## 13. Les règles pour les agents IA

L'usage d'un assistant IA est permis. Vous devez lire et comprendre le code avant le commit (voir [CONTRIBUTING.md](../CONTRIBUTING.md#rules)).

Un agent IA doit :

1. Lire [AGENTS.md](../AGENTS.md), ce document, [GUIDE-MAQUETTES.md](GUIDE-MAQUETTES.md), puis [design/maquettes/README.md](../design/maquettes/README.md), dans cet ordre.
2. Faire un seul ticket à la fois et rester dans le ticket. Faire de petits commits.
3. Ne rien inventer : ni écran, ni texte, ni fonction, ni décision. Il demande, ou il écrit « à définir ».
4. Ne jamais ajouter de ligne Co-Authored-By. Ne jamais citer Claude ou une IA dans un commit ou une pull request.
5. Ne jamais commiter un secret. Ne jamais pousser directement sur `main`.

## 14. Les 11 décisions

Les règles, le SRS, les tickets et le code n'étaient pas toujours d'accord. L'équipe a décidé.
Ces décisions sont aussi dans la partie 4.3 du [SRS](architecture/smartqueue-software-requirements-specification.pdf).

| N° | Sujet | Décision | Ce qui est différent aujourd'hui |
|---|---|---|---|
| 1 | Personne non admin sur une route admin | 404 | les tickets SQ-08, SQ-14 et SQ-20 disent 403 |
| 2 | Format d'une erreur | `{ "code", "message", "requestId" }`. L'écran montre `message` tel quel | `ticket-service` et SQ-04 utilisent `error` et `message` |
| 3 | URL de l'API | `/api/office/...` et `/api/ticket/...`, comme dans les tickets. Pas de numéro de version dans la version 1 | le document d'architecture montre `/api/v1` |
| 4 | Identifiants | nombres entiers permis dans la base. Le lien du visiteur utilise toujours un jeton aléatoire, jamais le numéro du ticket | rien |
| 5 | Stockage des mots de passe | bcrypt | SQ-08 utilise la fonction par défaut de Werkzeug |
| 6 | Session | un jeton valable 8 heures, dans un cookie httpOnly. Un administrateur est déconnecté après 30 minutes sans action | SQ-08 et SQ-16 gardent le jeton dans `sessionStorage` |
| 7 | Guichet pour « Call next » | lu par le serveur dans la session de l'agent. Jamais envoyé par le navigateur | SQ-13 l'envoie depuis le navigateur |
| 8 | Données de la TV | clé d'affichage en lecture seule | SQ-13 a une route publique |
| 9 | URL de l'écran 06 | `/agent` | la pull request 31 utilise `/agent/counter` |
| 10 | Tests finaux TC-01 à TC-12 | ils sont dans la partie 9.3 du SRS | le ticket SQ-24 dit « section 10 », mais les tests sont dans la partie 9.3 |
| 11 | Technical Guide | document interne, gardé hors du dépôt public. Il est partagé en privé avec l'équipe | plusieurs tickets le citent |

Quand le code du Technical Guide ne suit pas les 11 décisions (format des erreurs, stockage des mots de passe, jeton en sessionStorage, guichet envoyé par le navigateur, données TV publiques), ce sont les 11 décisions qui s'appliquent.

Ces règles n'ont pas encore de ticket :

- double authentification et mot de passe temporaire obligatoire à changer ;
- pause après 5 essais et limites d'appels ;
- un seul ticket ouvert par téléphone, et clés d'idempotence ;
- journal des actions (`audit_log`) ;
- recherche de secrets avec gitleaks ;
- test de charge ;
- étape Kubernetes ;
- écrans 13, 15 et 17.
