# Portfolio de Flavia Luna

Site statique (HTML, CSS, un petit fichier JavaScript), publié avec GitHub Pages sur
<https://flaviasomarriba.github.io>. Aucune installation nécessaire.

| Langue | Adresse |
|---|---|
| Anglais (par défaut) | `/` |
| Français | `/fr/` |
| Espagnol | `/es/` |
| Catalan | `/ca/` |

## Modifier le site

Les 40 pages HTML sont fabriquées par un script. On modifie la source, puis on relance le script :

| Pour changer… | Modifier |
|---|---|
| un texte ou une traduction | `source/textes.py` |
| une image | remplacer le fichier `.webp` du même nom dans `assets/img/` |
| la position d'un élément | `source/positions.json` (`d` : ordinateur, `m` : mobile) |
| l'ordre des blocs, une nouvelle page | `PAGES` dans `source/build.py` |
| les couleurs, les tailles | `assets/style.css` |

```
python3 source/build.py
```

Python 3 suffit, sans aucun module à installer.

## Polices

Baskervville, Baskervville SC et Outfit (licence libre SIL OFL), hébergées dans `assets/fonts/`.
