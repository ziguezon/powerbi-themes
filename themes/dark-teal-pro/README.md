# Dark Teal Pro

![Aperçu de Dark Teal Pro](apercu.png)

Un thème sombre : fonds bleu nuit, texte gris clair, vert néon en couleur principale. Les
visuels sont des cartes aux coins arrondis, sans ombre, posées sur une page un ton plus
claire que le fond. Les axes et les quadrillages restent discrets pour laisser la place aux
données.

Fichier : [dark-teal-pro.json](dark-teal-pro.json)

## Palette

| Rôle | Couleur |
|---|---|
| Données 1, **bon**, maximum, accent des tableaux | `#56C596` vert néon |
| Données 2 | `#38BDF8` bleu ciel |
| Données 3 | `#D44FAE` magenta |
| Données 4 | `#E88CC6` rose |
| Données 5, **mauvais**, minimum | `#E8604E` corail |
| Données 6, **neutre**, centre | `#D4AE28` or |

| Surface | Couleur |
|---|---|
| Fond (wallpaper) | `#090D1A` |
| Page | `#0F1629` |
| Visuel | `#162032` |
| Quadrillage, en-têtes, info-bulles | `#1E2D3D` |
| Texte | `#E2E8F0` |
| Étiquettes d'axe | `#C8D4E0` |

Police : Calibri partout.

## Ce que le thème règle

- **Tous les visuels** : fond, bordure arrondie (rayon 8), pas d'ombre, titre, légende,
  axes, étiquettes de données (masquées par défaut), info-bulles.
- **Cartes** (`card`, `cardVisual`, `multiRowCard`, `kpi`), **segments**, **tableaux** et
  **matrices** (en-têtes en vert sur `#1E2D3D`, lignes alternées).
- **Graphiques** : barres, colonnes (groupées, empilées, 100 %), courbes, aires, ruban,
  cascade, nuage de points, anneau, secteurs, jauge, combinés courbes et colonnes.

Les couleurs **bon**, **neutre** et **mauvais** servent aux KPI et aux mises en forme
conditionnelles : vert, or et corail.
