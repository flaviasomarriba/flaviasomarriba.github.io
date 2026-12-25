# Portfolio de Flavia Luna

Site : <https://flaviasomarriba.github.io>. Il est en anglais (`/`), français (`/fr/`), espagnol (`/es/`) et catalan (`/ca/`).

**À retenir : on ne modifie jamais les fichiers `index.html` à la main.** Un script les fabrique à partir du dossier `source/`, dans les 4 langues à la fois. Une correction faite directement dans un `index.html` disparaît à la fabrication suivante.

## Où se trouve quoi

| Je veux changer… | Fichier | Chercher (Ctrl+F ou Cmd+F) |
|---|---|---|
| un texte, un titre, une légende, une date | [`source/textes.py`](source/textes.py) | quelques mots du texte |
| une photo | [`assets/img/`](assets/img) | le nom du fichier |
| l'ordre des photos ou des parties de Maquillage, Costume et Atelier | [`source/build.py`](source/build.py) | `SECTIONS` |
| les vignettes du ruban jaune de l'accueil et leur cadrage | [`source/build.py`](source/build.py) | `PERSO` |
| les projets d'études affichés sur l'accueil | [`source/build.py`](source/build.py) | `HOME` |
| l'ordre des blocs dans une page de projet ou dans « À propos » | [`source/build.py`](source/build.py) | `PAGES` |
| la position ou la taille d'un élément | [`source/positions.json`](source/positions.json) | l'identifiant de l'élément |
| les couleurs du site (fond, bleu, jaune, gris) | [`assets/style.css`](assets/style.css) | `:root` |
| les couleurs et la vitesse du carton à dessins | [`assets/carton.css`](assets/carton.css) | tout en haut du fichier |
| les carnets : périodes, couleurs, pages | [`source/build.py`](source/build.py) | `CARNETS` |
| la taille des carnets, l'angle du dernier, la vitesse au survol | [`assets/carnets.css`](assets/carnets.css) | tout en haut du fichier |
| la vitesse et la souplesse des pages qui tournent | [`assets/carnets.js`](assets/carnets.js) | `DUREE`, `COURBE` |
| le désordre des dessins posés à côté du carton | [`assets/carton.js`](assets/carton.js) | `DISPERSION`, `DEPASSE` |
| l'apparition des blocs et l'effacement de l'en-tête | [`assets/site.js`](assets/site.js) | `EFFACEMENT`, `APPARITION` |

## Faire une modification

### Directement sur GitHub

1. Ouvrir le fichier, cliquer sur le crayon, modifier, puis « Commit changes ».
2. Pour une photo : ouvrir `assets/img`, puis « Add file » et « Upload files ».
3. Attendre quelques minutes. GitHub relance le script tout seul et met le site à jour. L'onglet « Actions » montre où il en est : vert, c'est fait ; rouge, il y a une erreur dans le dernier fichier modifié (souvent une virgule ou un guillemet oublié) et les pages en ligne ne changent pas.

Si l'ancienne version reste affichée, recharger la page avec Ctrl+Maj+R (Cmd+Maj+R sur Mac).

### Sur son ordinateur

```
git pull
python3 source/build.py            # fabrique les pages
python3 -m http.server 8000        # aperçu sur http://localhost:8000
git add -A
git commit -m "Ce que j'ai changé"
git push
```

Python 3 suffit, sans rien d'autre à installer. `Ctrl+C` arrête l'aperçu.

## Changer un texte

Dans `source/textes.py`, chaque texte est écrit 4 fois, toujours dans cet ordre : **anglais, français, espagnol, catalan**.

```python
"other.p4": ("2019 (3-4h)\nArteries", "2019 (3-4h)\nArtères", "2019 (3-4h)\nArterias", "2019 (3-4h)\nArtèries"),
```

- `\n` va à la ligne.
- `same("…")` met le même texte dans les 4 langues.
- Dans les textes longs : `**gras**`, `~petites capitales grises~`, `[mot](https://adresse)` pour un lien.
- Garder les guillemets et la virgule de fin.

## Préparer une photo

- Format **`.webp`** uniquement. Les `.jpg`, `.png` et `.heic` ne sont pas reconnus. Pour convertir : <https://squoosh.app> (pour une photo d'iPhone en `.heic`, l'exporter d'abord en `.jpg`).
- Au moins 700 pixels de haut, 1000 si la photo est affichée en grand. Viser moins de 300 Ko.
- Nom sans accent ni espace. Pour Maquillage, Costume et Atelier, il commence par **`other-`**, par exemple `other-tigre2.webp`.
- **Ce dépôt est public, et garde aussi les anciennes versions des fichiers.** Avant l'envoi, retirer le lieu et la date enregistrés dans la photo (la conversion avec Squoosh le fait) et effacer de l'image les noms et les textes personnels. Les cacher sur la page ne suffit pas.

### Remplacer une photo

Envoyer dans `assets/img/` un fichier qui porte **exactement le même nom**. Rien d'autre à changer. Pour trouver le nom : clic droit sur la photo du site, « Ouvrir l'image dans un nouvel onglet », et lire la fin de l'adresse.

## Ajouter une photo

Dans `source/build.py`, on écrit le nom de la photo **sans** `other-` ni `.webp` : `other-tigre2.webp` devient `"tigre2"`.

### Archive de maquillage

1. Envoyer `assets/img/other-tigre2.webp`. Les photos détourées de l'archive ont toutes le même fond gris : `#b6b4b0` (rouge 182, vert 180, bleu 176). Ce gris fait partie de l'image, il se met donc dans la photo.
2. Dans `source/build.py`, chercher `"archive"`. Chaque ligne `("figs", …)` est une rangée de 3 ou 4 photos. Ajouter la photo et le nom de sa légende :
   ```python
   ("figs", [("2c615d", "p3"), ("766850", "p4"), ("tigre2", "p14")]),
   ```
3. Dans `source/textes.py`, à côté des autres `other.p…`, écrire la légende :
   ```python
   "other.p14": ("2026 (2h)\nTiger", "2026 (2h)\nTigre", "2026 (2h)\nTigre", "2026 (2h)\nTigre"),
   ```

Les maquillages avec dessins sont juste en dessous, dans `"drawings"` : une simple liste de photos, sans légende.

### Costumes et crochet

Dans `source/build.py`, chercher `"costume": [`. Chaque costume est une partie :

```python
("pierrot", [("row", 427, ["544c2a", "d2b1cc"]), ("making", ["0953bd", "d0c3fa", "1a71f5"])]),
```

`"row"` contient les photos principales (427 est la hauteur maximale) et `"making"` les photos de réalisation. Le titre est dans `source/textes.py`, à `"costume.pierrot"`. Le crochet est la dernière partie, `"crochet"`, et ses photos ont une légende (`"costume.crochet1"`).

### Dessins de modèle vivant (carton de Linz)

1. Envoyer `assets/img/other-linz-11.webp`.
2. Dans `source/build.py`, chercher `"linz"` et remplacer `range(1, 11)` par `range(1, 12)`. Le second nombre est toujours le numéro du dernier dessin **plus un**.
3. Dans `source/textes.py`, copier la ligne `"atelier.linz-10"`, la renommer `"atelier.linz-11"` et décrire le dessin. Ce texte est lu aux personnes aveugles.

Pour retirer un dessin sans renuméroter : écrire la liste à la main, `["linz-1", "linz-3", "linz-4"]`.

### Carnets

Les carnets sont décrits dans `source/build.py`, à `CARNETS`, du plus ancien au plus récent : période, couleurs, format, épaisseur et pages.

Pour ajouter des pages, par exemple au carnet de 2022 :

1. Photographier chaque page seule, bien à plat. Effacer les noms et les textes personnels **avant** l'envoi, garder les dates.
2. Envoyer `assets/img/other-carnet4-1.webp`, `other-carnet4-2.webp`, etc.
3. Dans `CARNETS`, à la ligne `periode="2022"`, remplacer `pages=[]` par `pages=["carnet4-1", "carnet4-2"]`.
4. Dans `source/textes.py`, décrire chaque page : `"atelier.carnet4-1": ("…", "…", "…", "…"),`

Une double page (un dessin sur deux pages) doit commencer par un numéro pair : la première image est seule à droite, puis viennent 2 et 3, 4 et 5, etc.

Un carnet dont la liste est vide (`pages=[]`) porte « Bientôt, des dessins à découvrir ici » (texte `atelier.carnets.bientot`) et ne s'ouvre pas. Pour changer une période, modifier `periode`. Son nom écrit à la main existe en trois versions, `nom="a"`, `"b"` ou `"c"`, et `encre` en donne la couleur.

### Boucles d'oreilles

1. Envoyer `assets/img/other-bo-lune.webp`, détourée (fond transparent). Le webp garde la transparence.
2. Dans `source/build.py`, chercher `"earrings"` et ajouter `"bo-lune"` dans la liste `"objets"`.

Il n'y a pas de légende. La taille, l'espacement et l'ombre se règlent dans `assets/style.css`, à `.objets`.

### Céramique (mug en 3D)

- Vitesse et angle de départ : `VITESSE` et `DEPART`, en haut de `assets/mug.js`. Épaisseur de la peinture : `RELIEF`.
- Taille : `width` de `.mug`, dans `assets/mug.css`.
- Dessins : `assets/img/other-mug-tour.webp` (la tasse déroulée) et `other-mug-anse.webp` (l'anse).
- Titre et phrase : `atelier.ceramics` dans `source/textes.py`.
- `other-mug-fixe.webp` est l'image montrée quand le navigateur n'affiche pas la 3D.

### Estampage

Dans `source/build.py`, chercher `"prints"`.

- `"tirages"` : un même tampon en plusieurs couleurs. Pour ajouter une couleur de Calçots, envoyer `other-calcots-6.webp` et ajouter `"calcots-6"` à la liste. La première de la liste est montrée en grand.
- `("row", 155, ["mer", "meduse", "fls", "cbs"])` : une rangée d'estampes, 155 est la hauteur maximale. Pour en ajouter une, écrire son nom dans une rangée, ou copier une ligne `("row", …)`.

## Changer l'ordre, ajouter ou retirer une partie

Dans `SECTIONS`, l'ordre des lignes est l'ordre sur la page. Pour déplacer une partie, couper et coller toute sa ligne. Pour la retirer, effacer sa ligne : le titre disparaît avec elle.

Pour en ajouter une dans Atelier :

1. dans `source/build.py` : `("peinture", [("row", 330, ["ma-photo"])]),`
2. dans `source/textes.py` : `"atelier.peinture": ("Painting", "Peinture", "Pintura", "Pintura"),`

Toutes les sortes de blocs (rangée, photos superposées, colonnes, note…) sont expliquées juste au-dessus de `SECTIONS`.

## CV

Le CV est `assets/cv/CV-Flavia-Luna-Somarriba.pdf`. Pour le mettre à jour, envoyer le nouveau PDF au même endroit avec **exactement le même nom** : le lien de la page « À propos » n'a pas à changer. Ne pas y laisser de numéro de téléphone, le site est public.

Le texte du lien (« CV (PDF) ») est à la fin de chaque ligne de `aboutme.meta`, dans `source/textes.py`.

## Accueil

Pour changer la phrase sous le titre de l'accueil : dans `source/textes.py`, chercher `hi.phrase` et modifier les quatre lignes (anglais, français, espagnol, catalan). Deux lignes au plus, environ 75 caractères. La ligne en gras sous Ballad of a Frog est `hi.koi.expo`.

Sous chaque projet de l'accueil : le nom et une petite explication. Pour la changer, modifier la ligne `hi.<page>.type` dans `source/textes.py` (par exemple `hi.whisphair.type`), dans les 4 langues.

`PERSO`, dans `source/build.py`, règle les vignettes du ruban jaune :

```python
("costume", "other-705b1b", "50% 24%"),
```

Dans l'ordre : la page, la photo (ici avec `other-`), et le cadrage (gauche-droite puis haut-bas : `50% 0%` montre le haut, `50% 100%` le bas). La hauteur du ruban vient de la taille des photos, `--ph`, dans `assets/style.css`.

## Créer une page avec sa vignette

1. Dans `source/build.py`, ajouter une page à la fin de `SECTIONS` :
   ```python
   "ceramique": [
       ("bols", [("row", 427, ["bol1", "bol2"])]),
   ],
   ```
2. Dans `PERSO`, ajouter sa vignette : `("ceramique", "other-bol1", "50% 50%")`.
3. Dans `source/textes.py`, écrire le nom de la page et le titre de la partie :
   ```python
   "perso.ceramique": ("Ceramics", "Céramique", "Cerámica", "Ceràmica"),
   "ceramique.bols": ("Bowls", "Bols", "Cuencos", "Bols"),
   ```

Les 4 pages, les liens et le plan du site se créent tout seuls. Vérifier ensuite que le ruban jaune tient encore sur l'écran.

## Positions

Les pages de projets d'études sont placées au millimètre dans `source/positions.json`. Pour chaque élément :

- `d` : ordinateur, `[gauche, haut, largeur, hauteur]`, sur un écran de 1024 de large ;
- `m` : la même chose sur mobile, sur un écran de 320 de large ;
- `z` : l'élément qui a le plus grand nombre passe devant.

L'identifiant est la fin du nom de la photo : `koi-57334a.webp` correspond à `"57334a"`, dans `"koi"`.

## Revenir en arrière

Sur GitHub, ouvrir le fichier, puis « History » : toutes les versions y sont. Ouvrir la bonne, copier son contenu et le remettre dans le fichier.

## Polices

Baskervville, Baskervville SC et Outfit (licence libre SIL OFL), dans `assets/fonts/`.
