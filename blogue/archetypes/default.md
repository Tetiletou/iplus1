---
# Gabarit utilisé par « hugo new content ». Remplacer le titre au besoin.
title: "{{ replace .File.ContentBaseName "-" " " | strings.FirstUpper }}"
date: {{ .Date }}
# draft: true = brouillon. Visible avec « hugo server -D », jamais publié.
# Passer à false quand l'entrée est prête.
draft: true
tags: []
---

## Ce que j'ai fait

## Décisions et justifications

## Problèmes rencontrés

## Prochaines étapes
