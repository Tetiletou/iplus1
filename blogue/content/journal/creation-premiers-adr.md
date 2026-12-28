---
title: "Création des premiers ADR"
date: 2026-12-28T14:02:05-05:00
draft: true
---

## 28 décembre 2026, création des premiers. 

L'un des point du [jalon 2](https://cjauvin.github.io/inf1410-teluq/docs/travaux-not%C3%A9s/#jalon-2--architecture-et-donn%C3%A9es-15) est la création des premiers ADR (*Architecture Decision Record*). 
Un ADR est un document court, qui traite d'un choix concernant l'architecture du projet logiciel. Le format choisi a été fortement inspiré du modèle présenté par [Nygard (2011)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) avec quelques petits ajustements.

Le document en question, pour un choix donné, va comporter une section *Contexte* décrivant la réalité, le problème ou les contraintes et les forces en jeu quand le choix a été fait.
Ensuite il y a la section *Décision* en réponse au contexte. La formulation sera du genre : "J'ai choisi de...", "Je vais...". Il y a également une section *Alternatives Considérées* qui présentent différents choix qui aurait pu répondre aux besoins du contexte.
Pour chacun de ces choix, une brève description expliquant les pour et contre est émisse, résumant ainsi pourquoi ce choix n'a pas été retenu. La section *Conséquences* vient par la suite et donne également les avantages et désavantages du choix retenu. Finalement, une section référence qui pointe vers les différents documents, issues et PR.
À titre comparatif avec le modèle de Nygard, le statut de l'ADR est écrit dans l'en-tête du document afin d'être rapidement vu par la personne qui le consulte. 

La rédaction de ces documents a soulevé de nombreuses questions sur les choix et les alternatives. Par exemple, le choix principale d'utiliser Django et PostgreSQL me semblait plus évident avant la rédaction de [l'ADR 0001](https://github.com/Tetiletou/iplus1/blob/main/docs/adr/0001-django-postgresql.md).
Le fait de devoir me pencher un peu plus en détails sur les inconvénients et les alternatives m'a fait douter si Django, bien qu'il me soit familier et capable de répondre aux besoins du projet, ne soit pas trop gros pour rien. 

Un autre exemple est pour l'ADR 0003 ou j'ai approfondit ma compréhension les besoins d'affichage en temps réel vs un haut niveau d'interactivité. 

