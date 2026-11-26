# Thèmes Power BI

Des thèmes de rapport pour Power BI Desktop, prêts à importer. Chaque thème est un fichier
`.json` dans son dossier, avec un aperçu.

| Thème | Aperçu | En bref |
|---|---|---|
| [Dark Teal Pro](themes/dark-teal-pro/) | ![Dark Teal Pro](themes/dark-teal-pro/apercu.png) | Sombre, bleu nuit, vert néon. Six couleurs de données, visuels arrondis, axes discrets |

## Importer un thème

1. Télécharger le `.json` du thème (bouton **Download raw file** sur la page du fichier).
2. Dans Power BI Desktop : **Affichage** › **Thèmes** › **Parcourir les thèmes**, puis
   choisir le fichier.

Le thème s'applique à tout le rapport. Un réglage fait à la main sur un visuel garde le
dessus sur le thème : pour qu'un visuel suive le thème, il faut remettre ce réglage à sa
valeur par défaut.

## Ajouter un thème

Un dossier par thème, sous `themes/`, avec :

- le `.json` du thème ;
- un `README.md` qui dit son intention et donne sa palette ;
- `apercu.png`, que dessine le script :

```
py outils\apercu.py nom-du-dossier
```

Le script vérifie au passage ce que Power BI exige (un nom, des couleurs de données en
`#RRGGBB`) et dessine une page de rapport factice avec les couleurs du thème. Il requiert
Pillow (`pip install pillow`).

## Voir aussi

[PBIdouille](https://github.com/ziguezon/PBIdouille), un outil pour les rapports Power BI au
format PBIP, dont l'interface reprend la palette de Dark Teal Pro.

## Licence

MIT : voir [LICENSE](LICENSE).
