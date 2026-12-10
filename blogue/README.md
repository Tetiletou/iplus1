# Blogue : journal de bord d'iplus1

Site statique Hugo publié sur GitHub Pages par le workflow
`.github/workflows/blogue.yml` à chaque push sur `main` qui touche ce dossier.

## Prévisualiser localement

```bash
git submodule update --init      # une fois : récupère le thème PaperMod
cd blogue
hugo server -D                   # http://localhost:1313/iplus1/ (-D = montre les brouillons)
```

## Écrire une entrée

```bash
cd blogue
hugo new content journal/mise-en-place-du-blogue.md
```

L'entrée est créée en brouillon (`draft: true`) à partir de `archetypes/default.md`.
Passer `draft: false` pour la publier.
