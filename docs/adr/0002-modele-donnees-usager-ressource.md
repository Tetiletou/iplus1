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


## Alternatives considérées


## Conséquences


## Références
