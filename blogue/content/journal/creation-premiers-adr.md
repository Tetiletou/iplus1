---
title: "Création des premiers ADR"
date: 2026-12-28T14:02:05-05:00
draft: false
---

## 28 décembre 2026, création des premiers ADR 

L'un des points du [jalon 2](https://cjauvin.github.io/inf1410-teluq/docs/travaux-not%C3%A9s/#jalon-2--architecture-et-donn%C3%A9es-15) est la création des premiers ADR (*Architecture Decision Record*). 
Un ADR est un document court qui traite d'un choix concernant l'architecture du projet logiciel. Le format choisi a été fortement inspiré du modèle présenté par [Nygard (2011)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions).

Chaque ADR présente le contexte, la décision, les alternatives considérées et les conséquences. Le format complet et mes ajustements au modèle de Nygard sont décrits dans le [README des ADR](https://github.com/Tetiletou/iplus1/blob/main/docs/adr/README.md).

Pour rédiger ces ADR, j'ai soumis des ébauches à l'IA (Claude) qui m'a proposé des correctifs et des ajouts. Les ADR finales sont le produit de plusieurs itérations.

La rédaction de ces documents a soulevé de nombreuses questions sur les choix et les alternatives. Par exemple, le choix principal d'utiliser Django et PostgreSQL me semblait plus évident avant la rédaction de [l'ADR 0001](https://github.com/Tetiletou/iplus1/blob/main/docs/adr/0001-django-postgresql.md).
Le fait de devoir me pencher un peu plus en détail sur les inconvénients et les alternatives m'a amené à me demander si Django, bien qu'il me soit familier et qu'il réponde aux besoins du projet, n'était pas trop gros. 
J'ai gardé Django malgré tout car avec un substitut comme *Flask*, j'aurais du choisir les extensions pour gérer, entre autres, l'authentification, l'ORM, les migrations, les formulaires et l'administration, puis les configurer pour qu'elles fonctionnent ensemble. Django inclut déjà tout ça.

Un autre exemple est pour [l'ADR 0003](https://github.com/Tetiletou/iplus1/blob/main/docs/adr/0003-monolithe-gabarits-django.md), où j'ai approfondi ma compréhension des besoins d'affichage en temps réel vs un haut niveau d'interactivité. Je croyais qu'un outil comme *React* serait mieux adapté pour un graphique avec des filtres d'affichage. J'ai compris que ces filtres sont une sorte d'interactivité simple : la page change parce que l'apprenant le demande. Elle n'a pas besoin de se mettre à jour quand les données changent ailleurs. Le rendu côté serveur (*server-side rendering*, SSR), avec un rechargement de la page à chaque filtre, suffit donc à ce besoin, sans ajouter *React* ni une API.

Le travail sur les ADR 0001, 0002 et 0003 est groupé dans [l'issue #22](https://github.com/Tetiletou/iplus1/issues/22).

La prochaine entrée de blogue reparlera de certaines décisions en lien avec les livrables du jalon 2. 
