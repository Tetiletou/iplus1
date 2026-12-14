"""
Réglages Django du projet iplus1.

Principe : tout ce qui change d'un environnement à l'autre (secret, base de
données, mode débogage) est lu dans des variables d'environnement. Ces
variables viennent du fichier .env (jamais versionné), chargé par Docker
compose. Le fichier .env.example montre lesquelles définir.

Documentation : https://docs.djangoproject.com/fr/5.2/ref/settings/
"""

import os
from pathlib import Path

# Dossier racine du dépôt (celui qui contient manage.py).
BASE_DIR = Path(__file__).resolve().parent.parent

# Clé secrète : sert à signer les sessions et les jetons CSRF.
# Pas de valeur par défaut : si elle manque, Django refuse de démarrer
# (KeyError), ce qui évite de tourner en ligne avec une clé connue de tous.
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

# Mode débogage : pages d'erreur détaillées. Désactivé sauf si on écrit
# DJANGO_DEBUG=1 dans le .env (donc désactivé par défaut en production).
DEBUG = os.environ.get("DJANGO_DEBUG", "0") == "1"

# Noms de domaine que le site accepte de servir, séparés par des virgules.
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")


# Applications ------------------------------------------------------------

INSTALLED_APPS = [
    # Fournies par Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Applications d'iplus1
    "core",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Gabarits communs à tout le site (ex. base.html).
        "DIRS": [BASE_DIR / "templates"],
        # Gabarits propres à chaque application (ex. core/templates/core/).
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# Base de données : PostgreSQL ---------------------------------------------
# Les valeurs viennent du .env. POSTGRES_HOST vaut « db », le nom du service
# PostgreSQL dans compose.yaml : Docker le traduit en adresse réseau.
# Les valeurs sensibles sont dans .env qui lui n'est pas envoyé à GitHub car dans .gitignore

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("POSTGRES_DB", "iplus1"),
        "USER": os.environ.get("POSTGRES_USER", "iplus1"),
        "PASSWORD": os.environ.get("POSTGRES_PASSWORD", ""),
        "HOST": os.environ.get("POSTGRES_HOST", "localhost"),
        "PORT": os.environ.get("POSTGRES_PORT", "5432"),
    }
}


# Mots de passe -----------------------------------------------------------
# Règles de Django à la création d'un compte (story 2) : pas trop semblable
# au nom d'usager, 8 caractères minimum, pas dans une liste de mots de passe
# courants, pas uniquement des chiffres.

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# Langue et fuseau horaire -------------------------------------------------

LANGUAGE_CODE = "fr-ca"
TIME_ZONE = "America/Toronto"  # heure de l'Est (Québec)
USE_I18N = True
USE_TZ = True  # dates enregistrées en UTC, affichées dans TIME_ZONE


# Fichiers statiques (CSS, images) -----------------------------------------

STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
