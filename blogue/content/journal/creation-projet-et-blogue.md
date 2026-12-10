---
title: "Création du projet et du blogue"
date: 2026-12-10T10:30:00-05:00
draft: false
---

## 9 décembre 2026, création du projet
### Résumé et idée du projet iplus1

Après quelques jours de réflexions à savoir si j'opterais pour un projet relié à mon travail dans le domaine de la radio-oncologie ou en lien avec mes intérêts personnels, j'ai choisi le second. 
J'adore apprendre des nouvelles langues et quiconque partage cet intérêt peut comprendre qu'il est facile de se disperser dans les nombreuses ressources (chaînes YouTube, podcast, applications, plateformes, cours privés etc.)
Cependant, peu importe les moyens, chaque personne aime pouvoir comptabiliser, quantifier en quelques sorte son cheminement et ses progrès. Chacun a ses ressources de préférence à un moment donné.

L'idée de ce projet est de créer une plateforme qui va servir d'outil pour orchestrer et structurer l'apprentissage des langues. Il sera donc possible de comptabiliser son temps d'exposition à une langue, d'enregistrer les liens 
vers des ressources digitales, de noter l'appréciation et la difficulté de chacune. Un nouvel apprenant peut passer énormément de temps à chercher du contenu de qualité. La communauté permettra, par ses suggestions et évaluations, 
de cibler rapidement et efficacement le contenu adapté pour chaque niveau. 

Le nom iplus1 fait référence à l'hypothèse du linguiste américain Stephen Krashen. Il prétend qu'on apprend une langue quelconque en étant exposé à un niveau tout juste supérieur à notre niveau actuel : **i + 1**. Comprendre 
l'ensemble du message et déduire les quelques éléments nouveaux pour augmenter de manière naturelle ses connaissances de la langue. 

### Création du compte GitHub et paramètres du projet

J'ai créé un compte GitHub avec l'adresse courriel de l'université. Je possède déjà un compte GitLab pour mon emploi, j'ai donc une certaine familiarité de base avec git même si je suis loin d'être un expert. Avec l'aide de l'assistant IA Claude, 
j'ai créé les premiers fichiers du projet dont le .gitignore. 

https://github.com/Tetiletou/iplus1/blob/main/.gitignore

Les paramètres de ce fichier ont été choisis pour alléger les push et protéger les informations sensibles comme l'environnement .env pouvant contenir des mots de passe/clés d'accès ou
les BD locales. 
L'environnement virtuel (.venv) est aussi ignoré : il contient les librairies installées sur ma machine, propres à mon système. Ce qu'on versionne, c'est plutôt la liste des dépendances et leurs versions, dans un fichier requirements.txt.
Comme je prévois utiliser Docker Compose (la justification suivra), ce fichier servira à construire l'image de l'application. Docker installera exactement les mêmes versions dans un environnement isolé, identique sur mon laptop, dans la CI et sur le serveur.
Le fichier README avec un bref résumé du projet a également été fait. Il sera appelé à changer dans les prochaines semaines. 

Après avoir initialement choisi un projet privé, j'ai décidé de rendre le dépôt public. Les raisons étant la simplicité d'utilisation et l'accès à des services GitHub gratuitement dont GitHub Actions et Pages nécessaires pour écrire et publier ces lignes!
L'environnement GitHub étant nouveau pour moi, j'ai eu un peu de difficulté à trouver tous les paramètres de sécurité comme masquer mon adresse courriel et modifier la confidentialité du dépôt. 

J'ai également choisi la licence MIT afin de refléter l'esprit communautaire avec lequel je veux créer ce projet. Il n'y a pas de brevet, technologie ou modèle à protéger non plus.

## 10 décembre 2026, création du blogue
### Ajout de Hugo dans le projet

N'étant pas familier avec un outil blogue en particulier, j'ai décidé d'explorer l'une des recommandations du cours et y aller avec Hugo. Avec l'aide de l'assistant IA Claude, il a été possible d'ajouter plus rapidement cet outil au projet.
Ce dernier m'a proposé une Pull Request (lien ci-dessous) que j'ai révisée en m'assurant de comprendre les différents rôles et explications. Cette façon de travailler en partenariat avec l'IA a pour but d'accélérer la production sans pour autant perdre la maîtrise et la compréhension. 

https://github.com/Tetiletou/iplus1/pull/1

L'assistance de l'IA m'a permis de comprendre que Hugo, comparativement à d'autres alternatives comme Jekyll, MkDocs ou Notion, n'avait pas de dépendance, était très rapide et s'intègre directement au projet (même chronologie, renvois faciles).
Je peux également le gérer comme les autres composants du projet via git et surtout, Hugo a besoin d'un workflow GitHub Actions qui construit et déploie le site à chaque push. C'est donc mon tout premier pipeline d'intégration et de déploiement continu!
Bien qu'Hugo demande plus de travail pour sa mise en place que l'option intégrée à GitHub Pages (une installation locale, la gestion du thème avec PaperMod, la configuration d'un workflow), son utilisation me fait développer une compétence centrale du cours.

### Prochaines étapes
Maintenant que les fondations sont en place, les prochaines étapes sont:
- clarifier ce que l'application devra faire
- convertir ces objectifs en *user stories* GitHub
- justifier les choix de langages de programmation et autres outils 
- concevoir le squelette du projet en Django et Docker Compose
- clarifier la manière d'héberger l'application
