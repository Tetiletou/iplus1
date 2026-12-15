# iplus1

**iplus1** est une plateforme web pour les apprenants de langues qui pratiquent l'acquisition par l'input compréhensible selon la méthode de Stephen Krashen et de son hypothèse "i + 1": on progresse en comprenant un contenu juste un peu au-dessus de son niveau.

La plateforme permet d'enregistrer les vidéos, chaînes, podcasts et livres consultés, de calculer ses heures d'exposition par langue, et de classer chaque contenu selon sa difficulté, de super débutant à natif.

À terme, les usagers pourront noter et partager leurs contenus favoris, afin de recommander aux débutants des ressources classées par difficulté.

*Projet réalisé dans le cadre du cours INF1410 (Université TÉLUQ).*

## Démarrer le projet en local

Prérequis : [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows, macOS ou Linux). Rien d'autre à installer : Python, Django et PostgreSQL tournent dans des conteneurs.

```bash
# 1. Créer son fichier de configuration à partir du modèle, puis le modifier
#    (clé secrète et mot de passe de la base de données).
cp .env.example .env

# 2. Construire et démarrer les conteneurs (web + base de données).
docker compose up --build

# 3. Dans un deuxième terminal : créer les tables de la base de données.
docker compose exec web python manage.py migrate
```

Le site est alors accessible à l'adresse <http://localhost:8000>.

Commandes utiles :

| Action | Commande |
|---|---|
| Lancer les tests | `docker compose run --rm web python manage.py test` |
| Créer un compte administrateur | `docker compose exec web python manage.py createsuperuser` |
| Arrêter | `docker compose down` |
| Arrêter et effacer la base de données | `docker compose down -v` |

## Organisation du code

| Dossier / fichier | Rôle |
|---|---|
| `config/` | Configuration du projet Django (réglages, adresses principales) |
| `core/` | Application de base : page d'accueil |
| `templates/` | Gabarits HTML communs (`base.html`) |
| `compose.yaml`, `Dockerfile` | Conteneurs : application web et PostgreSQL |
| `requirements.txt` | Dépendances Python, versions figées |
| `blogue/` | Journal de bord du projet (Hugo) |
