---
title: "Création des user stories"
date: 2026-12-11T15:15:00-05:00
draft: false
---

## 11 décembre 2026, création des user stories

J'ai décidé de créer d'abord les user stories car elles représentent le besoin derrière le projet et elles vont orienter la solution. 

J'ai mis sur papier tous les besoins auxquels j'ai pu penser autant du point de vue utilisateur (j'utilise les termes *apprenant* et *visiteur* pour mon projet selon s'il possède un compte ou non) et administrateur. Je me suis imaginé visiter moi-même la plateforme et ce que je souhaiterais faire avec comme utilisateur. Similairement en tant qu'administrateur, qu'est-ce que je veux offrir, contrôler etc. Après une création de ma part des titres des user stories avec la description (en tant que... je veux que.. afin que...) et de certains critères d'acceptation, j'ai ensuite fait valider par l'IA qui m'a proposé des critères d'acceptation supplémentaires que j'ai revalidés.  

Une fois la liste faite en distinguant ce qui devait être fait dans la phase 1 et ce qui pouvait attendre (phase 2), j'ai créé dans GitHub les labels nécessaires ainsi que [ma première user story](https://github.com/Tetiletou/iplus1/issues/2) manuellement. 

Pour la suivante, j'ai utilisé le Powershell avec les fonctions `gh` tel que présenté sur le site web du cours pour [ma seconde user story](https://github.com/Tetiletou/iplus1/issues/3). J'ai dû d'abord installer gh et connecter mon compte Github. J'ai ensuite dû retravailler le format des cases à cocher dans les user stories (utilisation - []) que j'ai validé en Preview.

Finalement, les autres [user stories](https://github.com/Tetiletou/iplus1/issues?q=is%3Aissue+label%3A%22user+story%22+sort%3Acreated-asc) ont été poussées vers GitHub avec un petit script dans Powershell qui allait lire le contenu de fichiers .md. L'idée était d'apprendre à utiliser les différentes méthodes et de les comparer. En effet, pour une entrée multiple, le Powershell est beaucoup plus pratique autant pour la rapidité que pour comparer les paramètres entre eux et repérer les erreurs potentielles. J'ai aussi remarqué qu'une fois les issues créées, il n'y avait aucun moyen de voir la façon dont elles ont été créées. Cela démontre que derrière les différents clics et différentes lignes de commandes, c'est la même API GitHub qui travaille. Autre observation, la première issue est indexée à 2 parce que [le PR du blogue](https://github.com/Tetiletou/iplus1/pull/1) partage la même numérotation et a été effectué avant.
