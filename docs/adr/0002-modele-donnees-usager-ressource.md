# 0002. Modéliser la relation usager-ressource avec une table d'association

Date : 2026-12-21

Statut : Accepté

Décision prise le 2026-12-10, lors de la conception ; documentée a posteriori.

## Contexte
Dans *iplus1*, la même ressource peut être consommée par plusieurs apprenants. 
Chaque apprenant doit pouvoir donner son appréciation (1 à 5), la difficulté perçue (1 à 7) et son niveau au moment d'évaluer la ressource [(issue #12)](https://github.com/Tetiletou/iplus1/issues/12). 
Donc, pour une ressource donnée, un apprenant pourrait adorer avec un 5/5 et avoir trouvé le niveau de difficulté adéquat avec un 2/7 alors qu'un autre apprenant pourrait avoir une évaluation opposée.

L'évaluation est facultative. Un apprenant pourrait en pratique ne rien évaluer et simplement consommer et comptabiliser ses heures d'exposition.

Enfin, la phase 2 prévoit des suggestions basées sur les évaluations de la communauté [(issue #16)](https://github.com/Tetiletou/iplus1/issues/16). Il faut donc pouvoir regrouper toutes les évaluations d'une même ressource.

## Décision
Je modélise la relation entre les usagers et les ressources comme étant de plusieurs-à-plusieurs (many-to-many), à l'aide d'une table d'association que je définis moi-même (user_resource), afin d'y ajouter les champs d'évaluation.

- `resource` : une ressource est enregistrée une seule fois indépendamment du nombre d'apprenants qui la consomment. Elle est définie par un titre, le type, la langue, le lien (facultatif) et la durée.
- `user_resource` : il s'agit du lien entre un usager et une ressource. Ce lien contient l'appréciation, la difficulté perçue et le niveau de l'apprenant au moment d'évaluer. Puisque l'évaluation est facultative, ces 3 champs peuvent être vides. Une contrainte d'unicité sur un couple donné apprenant-ressource (user_resource) garantit une seule évaluation par apprenant et par ressource.
- `listening_session` : une séance d'écoute décrite par la date et la durée en minutes qui sera rattachée à `user_resource`. L'idée étant qu'un apprenant peut consommer plusieurs fois la même ressource. 

## Alternatives considérées
Pour le catalogue
- **Une copie de la ressource par usager** : plus simple au départ, mais
  la même vidéo existerait en plusieurs exemplaires. Il serait difficile
  de regrouper ses évaluations pour les suggestions de la phase 2.

Pour l'évaluation
- **Dans `resource`** : une seule évaluation possible par ressource,
  alors que chaque apprenant doit pouvoir donner la sienne.
- **Un `ManyToManyField` sans table explicite** : la table générée par
  Django contient seulement le lien entre les deux modèles. Elle ne peut
  pas porter l'appréciation, la difficulté et le niveau.
- **Dans `listening_session`** : une ressource écoutée cinq fois pourrait
  avoir cinq évaluations du même apprenant. Il faudrait choisir laquelle
  compte dans la moyenne.

## Conséquences
Pour les données
- (+) Les informations d'une ressource ne sont pas dupliquées.
- (+) Une seule évaluation par ressource par personne est garantie par PostgreSQL, pas
  seulement par le code (voir [ADR 0001](https://github.com/Tetiletou/iplus1/blob/docs/adr/docs/adr/0001-django-postgresql.md)).
- (−) Il faut éviter les doublons dans le catalogue, par exemple avec une
  contrainte d'unicité sur le lien. Elle ne couvre pas les ressources
  sans lien, comme un livre.

Pour les fonctionnalités
- (+) Un apprenant peut comptabiliser ses heures sans rien évaluer.
- (+) La moyenne des évaluations d'une ressource se calcule avec une
  seule requête, utile pour les suggestions de la phase 2.
- (+) Un apprenant peut modifier son évaluation en tout temps : il suffit
  de mettre à jour sa ligne dans `user_resource`.
- (−) La nouvelle évaluation remplace l'ancienne : l'historique n'est pas
  conservé.   
- (−) Les requêtes doivent relier plusieurs tables (`JOIN` en SQL). Par exemple, les heures
  par langue passent par `listening_session`, `user_resource` et `resource`.

## Références
- [ADR 0001](https://github.com/Tetiletou/iplus1/blob/docs/adr/docs/adr/0001-django-postgresql.md) : Django et PostgreSQL
- [Issue #7](https://github.com/Tetiletou/iplus1/issues/7) : enregistrer une ressource
- [Issue #11](https://github.com/Tetiletou/iplus1/issues/11) : enregistrer une séance d'écoute
- [Issue #12](https://github.com/Tetiletou/iplus1/issues/12) : évaluer un contenu
- [Issue #16](https://github.com/Tetiletou/iplus1/issues/16) : suggestions de la communauté
