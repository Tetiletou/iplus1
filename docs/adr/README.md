## Un ADR, c'est quoi?

Tel que présenté dans le [Module 4 du cours](https://cjauvin.github.io/inf1410-teluq/docs/module4/gestion-projet/#la-documentation-comme-outil-de-coordination), 
un ADR (Architecture Decision Record) est un document qui se veut être simple et qui fournit les informations sur une décision technique d'un projet logiciel. Il répond au "pourquoi" de certains choix. 
Par exemple, dans le projet actuel, il y aura un ADR expliquant pourquoi Django et PostgreSQL. 

## Format de Nygard
Les ADR se veulent être simples et courts. Dans un [billet de blog de Michael Nygard (2011)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions), ce dernier propose une structure d'ADR en 5 points:
- Un **titre** : Direct, précis et court.
- Un **contexte** : Une description neutre et factuelle des dimensions technologiques, politiques, sociales et celles propres au projet. Il est demandé non seulement de nommer les composantes individuelles mais les relations et tensions entre elles. Nygard parle des "forces" en jeu.
- Une **décision** : Ce sont les réponses aux relations et aux forces mentionnées précédemment dans le contexte. La formulation recommandée pour ces décisions est un engagement direct et complet. Un peu à l'image d'une promesse électorale sauf que nous allons la respecter vraiment.
- Un **statut** : Il s'agit de l'état d'une décision. Cette dernière peut être "proposée", "acceptée". Il est possible que l'ADR change à plusieurs niveaux et le statut peut alors être "obsolète" ou "remplacé" avec, au besoin, une référence sur le remplacement.
- Une **conséquence** : Il s'agit des conséquences (positive, neutre, négative) de l'application de la décision.

Un ADR complet selon Nygard devrait tenir entre 1 et 2 pages. L'idée est qu'il puisse informer un nouveau contributeur (ou un ancien ayant un blanc de mémoire), pourquoi les choses sont ainsi dans le projet. Le format doit être clair, détaillé, telle une conversation 1 à 1 pour expliquer les différents choix en connaissance de cause. Le format markdown (.md) sera utilisé.

*Les ADR qui seront rédigés dans ce projet auront un 6e point qui sera les alternatives considérées (tel que mentionné dans [l'issue #22](https://github.com/Tetiletou/iplus1/issues/22)). Cette information pourrait être incluse dans le contexte ou la décision mais je crois qu'il est pertinent d'isoler explicitement ce type d'information afin d'éviter à la personne lisant l'ADR d'avoir à la chercher.

** Le statut sera placé en en-tête du document plutôt que dans un point plus loin. L'idée étant que rapidement, nous pouvons voir le statut actuel, 

*** Une section référence sera ajoutée à la fin du document ADR au besoin dans le but de pointer vers les liens pertinents du projet. 

## Conventions 
Afin de standardiser la nomenclature des ADR, la convention dans [le projet adr-tools de npryce](https://github.com/npryce/adr-tools) sera utilisée. Cette dernière respecte celle de Nygard (doc/arch/adr-NNN.md) où NNN est un nombre qui s'incrémente sans jamais se répéter. Un ADR accepté n'est plus modifié. Une nouvelle décision donne lieu à un nouvel ADR. On garde ainsi une trace du cheminement.

Nous aurons donc des entrées du type: `docs/adr/0001-premier-adr.md`, `docs/adr/0002-deuxieme-adr.md`, etc. 


## Index
- [ADR0001 - Utiliser Django et PostgresQL](0001-django-postgresql.md)
- [ADR0002 - Modéliser la relation usager-ressource avec une table d'association](0002-modele-donnees-usager-ressource.md)
- [ADR0003 - Garder une seule application avec les gabarits Django](0003-monolithe-gabarits-django.md)

