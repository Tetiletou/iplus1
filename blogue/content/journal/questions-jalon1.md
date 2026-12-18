---
title: "Réponses aux questions du jalon 1"
date: 2026-12-18T14:14:05-05:00
draft: false
---

## 18 décembre 2026, réponses aux questions du 1er jalon du cours. 

En relisant les consignes du [jalon 1](https://cjauvin.github.io/inf1410-teluq/docs/travaux-not%C3%A9s/#jalon-1--fondations-10), j'ai constaté que ma première entrée aurait dû présenter la vision et les choix techniques du projet.

La plateforme *iplus1* s'adresse aux apprenants de langues qui utilisent l'acquisition par exposition. Il existe un nombre incalculable de ressources en ligne pour apprendre n'importe quelle langue à tous les niveaux et on peut s'y perdre facilement.
Mon expérience personnelle avec l'espagnol, l'allemand et le mandarin est le moteur derrière ce que ce projet vise à combler.
L'idée de *iplus1* est de permettre aux apprenants, peu importe la langue et peu importe le niveau, de gérer ces ressources en les classant par appréciation et difficulté. Il sera possible de calculer le temps d'exposition à une langue et d'obtenir des recommandations en conséquence. À plus long terme, les utilisateurs pourraient partager et voir les préférences des autres.
Cela permettrait d'éviter de perdre des heures à chercher du matériel de qualité et de profiter de l'expérience des autres. 

D'un point de vue technique, j'ai choisi de bâtir le projet sur Django pour plusieurs raisons. Django me permet de centraliser la gestion de l'authentification, du modèle et de la base de données. De plus, la documentation Python/Django est abondante.
Finalement, il s'agit également de technologies que je connais déjà, ce qui me permet de consacrer du temps aux autres nombreuses étapes du projet, surtout que je le réalise seul. 
J'ai remplacé la base de données par défaut SQLite par PostgreSQL, qui est mieux adapté pour mon projet (plusieurs usagers en même temps, serveur à part, bien géré par Docker).
Similairement pour Docker que j'ai déjà utilisé par le passé. Il s'agissait d'un bel ajout au projet, non seulement d'un point de vue technique, mais aussi parce qu'il simplifie le partage et le fonctionnement une fois implanté.

J'ai quand même regardé d'autres options (Java plutôt que Python, FastAPI plutôt que Django). Il n'y avait pas de bénéfices suffisamment grands à mes yeux pour justifier l'apprentissage de ces technologies inconnues pour réaliser le projet souhaité.

En ce qui concerne l'hébergement, je n'ai pas encore tranché ni étudié la question profondément. Dans les prochaines semaines, je regarderai les différentes options (serveur virtuel avec Docker compose ou une plateforme gérée). 
Je n'ai pas non plus exploré comment me connecter à l'API de YouTube ou autres plateformes et l'algorithme pour faire des recommandations aux apprenants est encore un simple souhait que je devrai concrétiser prochainement. 
