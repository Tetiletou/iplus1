# 0003. Garder une seule application avec les gabarits Django

Date : 2026-12-23

Statut : Accepté

Décision prise le 2026-12-10, lors de la conception ; documentée a posteriori.

## Contexte
La plateforme *iplus1* est majoritairement composée de pages classiques : formulaires, listes et tableau de bord.
La page la plus visuelle et dynamique est celle de la progression avec un graphique ([issue #13](https://github.com/Tetiletou/iplus1/issues/13)).
Aucune fonctionnalité prévue ne demande de mise à jour en temps réel. L'interactivité se limite à des actions simples, comme filtrer la progression par langue ou par période de temps.

Je développe seul, avec un délai de 15 semaines. Chaque outil ajouté doit être appris, maitrisé à un bon niveau, testé, déployé et maintenu. 

## Décision
Je construis *iplus1* comme [un monolithe modulaire](https://cjauvin.github.io/inf1410-teluq/docs/module3/architecture/#monolithe-vs-microservices) : une seule application Django, déployée en un bloc avec sa base de données. Les pages HTML sont générées par le serveur avec les gabarits Django (*server-side rendering*, SSR). 

- Pico.css pour le style, sans étape de compilation.
- JavaScript seulement au besoin, comme Chart.js pour le graphique.
- Le code est séparé en modules à l'intérieur de l'application. Par exemple, les appels à l'API YouTube seront isolés dans leur propre module ([issue #8](https://github.com/Tetiletou/iplus1/issues/8)).

## Alternatives considérées
Pour l'interface
- **Une SPA (React, Vue) avec une API** : interface plus fluide, mieux adaptée pour un niveau d'interactivité élevé, mais deux applications à développer et à tester, et une API à concevoir.
- **HTMX** : rend les pages Django plus dynamiques sans SPA, mais aucune story ne l'exige pour l'instant. Il pourra être ajouté plus tard.

Pour l'architecture
- **Des microservices** : à l'opposé du monolithe, l'application est divisée en plusieurs services déployés séparement. Ils sont utiles pour plusieurs équipes ou pour des parties à faire évoluer indépendamment. Pour un développeur seul, ils ajoutent surtout de la communication réseau et des déploiements à gérer.

## Conséquences
Pour l'interface
- (+) Un seul langage principal, Python, et un seul projet à tester.
- (+) Les formulaires, l'authentification et la protection CSRF de Django s'utilisent directement.
- (−) La plupart des actions rechargent la page.
- (−) Une application mobile demanderait d'ajouter une API.

Pour l'architecture
- (+) Un seul déploiement, plus simple à mettre en ligne et à déboguer.
- (+) Je respecte YAGNI (*You Aren't Gonna Need It*) : je n'ajoute pas de complexité pour des besoins qui n'existent pas encore, mais les choix actuels ne m'empêcheront pas de m'ajuster à des besoins futurs.
- (+) Si l'API YouTube change, seul le module qui l'utilise est à corriger. Une bonne séparation du code suffit, sans microservices (principe de Parnas, *information hiding*).
- (−) Rien n'empêche une partie du code de contourner cette séparation, par exemple en appelant l'API YouTube directement dans une vue. C'est à moi d'y veiller lors de la relecture des PR.

## Références
- [ADR 0001](0001-django-postgresql.md) : Django et PostgreSQL
- [Issue #8](https://github.com/Tetiletou/iplus1/issues/8) : remplir à partir d'un lien YouTube
- [Issue #13](https://github.com/Tetiletou/iplus1/issues/13) : voir ma progression
- D. L. Parnas, « On the Criteria To Be Used in Decomposing Systems into Modules », *Communications of the ACM*, 1972
