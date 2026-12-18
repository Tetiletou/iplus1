---
title: "Création du workflow CI"
date: 2026-12-17T19:15:00-05:00
draft: false
---

## 16 décembre 2026, création du CI principal

Pour cette portion, comme elle était entièrement nouvelle pour moi, j'ai d'abord consulté la [documentation officielle GitHub Actions](https://docs.github.com/fr/actions) en plus de visionner des tutoriels sur le sujet ([première vidéo](https://youtu.be/R8_veQiYBjI?si=kGlVsM7veUsdypQU), [deuxième vidéo](https://youtu.be/BQrohJ3PT7I?si=lZAZlaheFFJGVcLU)). 

J'ai d'abord créé une nouvelle branche `ci/tests-django`. Ensuite, en partant avec un gabarit de workflow [*Django*](https://github.com/actions/starter-workflows/blob/main/ci/django.yml), j'ai d'abord ajouté une permission 'lecture seule' par mesure de sécurité. À noter que les déclencheurs étaient déjà ceux souhaités (push ou demande de PR sur branche *main*). J'ai ensuite créé le service postgres ([cette référence](https://github.com/orgs/community/discussions/126453) a été utile). 

Ensuite les variables env. ont été prises de `config/settings.py` selon les demandes `os.environ`. Initialement, j'avais mis les mauvais noms de variables tirés d'un exemple non adapté à mon projet et les mots de passe entre l'env et postgres ne concordaient pas.

Finalement les steps dans lesquels les étapes du gabarit par défaut Django ont été ajustés pour mon projet en prenant les bonnes actions préconstruites de GitHub en premier lieu et en ajustant pour les versions de Python (3.13).

J'ai ensuite partagé mon code à l'IA Claude qui a proposé d'ajouter une section concurrency pour qu'advenant que je pousse 2 commits proches, le premier serait annulé afin de gagner du temps. Il a aussi proposé un timeout-minutes pour ne pas attendre inutilement. La valeur a été initialisée à 10 minutes et à titre comparatif, le [job au complet a pris 36 secondes](https://github.com/Tetiletou/iplus1/actions/runs/49948064762/job/153952693533). Sinon la ligne cache : 'pip' dans le step configuration de Python a été proposée et ajoutée afin d'éviter de retélécharger les dépendances à chaque lancement. Finalement, la vérification `makemigrations --check` a été ajoutée avant les tests "principaux" pour s'assurer que chaque changement au modèle a sa migration.


Une fois le workflow écrit sur la branche ci/tests-django, j'ai créé [l'issue #20](https://github.com/Tetiletou/iplus1/issues/20) pour décrire le besoin, puis ouvert [le PR #21](https://github.com/Tetiletou/iplus1/pull/21) avec le tag Closes #20, ce qui a fermé l'issue automatiquement à la fusion avec `main`.
Les tests de ce workflow ont passé à la première tentative de push après avoir corrigé les erreurs dans `env:` mentionnées ci-dessus.

