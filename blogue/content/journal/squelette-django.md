---
title: "Squelette Django du projet"
date: 2026-12-16T20:14:05-05:00
draft: false
---

## 14 décembre 2026, relecture et fusion du squelette Django et des fonctions de base.

L'idée était de générer le minimum pour le projet : le répertoire *core* du projet Django avec les fichiers Python apps, urls, tests et views, un template de base pour la page d'accueil et la mise en place pour les migrations futures.
Le répertoire config a également été créé au même moment. 

J'avais déjà créé des projets Django par le passé en utilisant principalement les modèles du GUI Pycharm. Pour gagner du temps lors de cette mise en place, j'ai décrit le projet à Claude pour qu'il me propose un [PR (#19)](https://github.com/Tetiletou/iplus1/pull/19).

Dans le module révision de GitHub, j'ai passé chaque fichier en revue en questionnant Claude sur la raison des choix (ex: utiliser runserver vs gunicorn en développement, le contenu de .gitignore et les raisons, asgi vs wsgi en config).
J'ai ensuite testé localement `docker compose up --build` avant de lancer manuellement les tests automatisés *core/tests.py* avec la commande `docker compose exec web python manage.py test`. Le premier test `test_accueil_repond` s'assure que la page d'accueil s'affiche sans erreur (code 200).
Le second test, `test_accueil_utilise_le_bon_gabarit` vérifie que cette page d'accueil utilise le bon fichier html et que le mot clé *iplus1* s'affiche.

Après plusieurs ajouts de [commentaires](https://github.com/Tetiletou/iplus1/pull/19#pullrequestreview-6342479628) pour m'aider à discerner les concepts moins clairs, j'ai fusionné avec la branche *main*.

