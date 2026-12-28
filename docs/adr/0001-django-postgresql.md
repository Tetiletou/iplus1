# 0001. Utiliser Django et PostgreSQL
Date : 2026-12-21

Statut : Accepté

Décision prise le 2026-12-10, lors de la conception ; documentée a posteriori.

## Contexte
Dans le cadre du cours [INF1410, le projet](https://cjauvin.github.io/inf1410-teluq/docs/travaux-not%C3%A9s/#le-projet), il faut créer une application web de nature transactionnelle. 
Il doit y avoir un mécanisme d'authentification, de création de nouveaux usagers et une base de données relationnelle SQL en plus d'être déployée en ligne afin d'être accessible aux correcteurs.

Je développe seul avec un délai total de 15 semaines. Je connais déjà Python, Django et PostgreSQL pour les utiliser depuis plusieurs années à mon travail. 

De plus, les données du projet **iplus1** sont fortement relationnelles : les usagers, les ressources partagées et les évaluations qui leur sont reliées. Certaines règles d'intégrité doivent également être respectées comme une seule évaluation par usager et par ressource.

## Décision
J'utilise Django 5.2 (version LTS) comme cadre d'application web (*framework*). 

J'utilise également PostgreSQL 17.  Il ne s'agit pas de la version la plus récente à ce jour mais elle est stable et compatible avec Django 5.2.

Ces 2 outils seront exécutés avec Docker compose autant en développement qu'en production. 

## Alternatives considérées
Pour Django
- **Flask** : plus léger et flexible que Django. Cependant l'authentification, l'ORM,
  les migrations et l'administration seraient à assembler à partir
  d'extensions séparées. 
- **FastAPI** : performant et moderne, mais orienté API (JSON).
  Il faudrait une interface séparée, ce qui double le travail.
- **Un autre écosystème (Node.js, Ruby on Rails)** : viable, mais
  il exigerait d'apprendre un nouveau langage sans bénéfice clair
  pour ce projet.

Pour PostgreSQL
- **SQLite** : aucun serveur à gérer, mais il gère mal les écritures
  simultanées et convient mal à une application en ligne
  multi-usagers. Utiliser la même base en dev et en prod évite les
  surprises au déploiement.

Les gains potentiels de ces choix alternatifs ne seraient pas rentabilisés à mes yeux dans le cadre des 15 semaines du cours. 

## Conséquences
Pour Django
- (+) Multiples services inclus : authentification, admin, ORM (Object Relational Mapping), migrations des modèles et client de test.
- (+) La version LTS de Django 5.2 est maintenue jusqu'en 2028.
- (+) La documentation Django est très riche et à jour avec une immense communauté d'utilisateurs.
- (−) Puisque Django est un framework "tout inclus", il peut être plus lourd, avec
  des conventions à respecter.

Pour PostgreSQL
- (+) PostgreSQL applique les contraintes d'intégrité (clés
  étrangères, unicité) au niveau de la base.
- (+) Mature et robuste. Déjà utilisé au travail.
- (−) PostgreSQL demande un serveur, d'où l'usage de Docker, qui
  ajoute une couche à comprendre et à maintenir.

## Références
- [PR #19](https://github.com/Tetiletou/iplus1/pull/19)
- Entrée du blogue : [Squelette Django du projet](https://tetiletou.github.io/iplus1/journal/squelette-django/)

