"""Dessine l'aperçu de chaque thème : une page de rapport factice, peinte avec
les couleurs du thème, et sa palette.

    py outils\\apercu.py            tous les thèmes
    py outils\\apercu.py dark-teal-pro

Pour chaque dossier de themes\\, lit son .json et écrit apercu.png à côté.
Vérifie au passage ce que Power BI exige d'un thème : un nom, des couleurs de
données en #RRGGBB. Les chiffres de l'aperçu sont inventés.

Requiert Pillow (pip install pillow). La police du thème est cherchée dans
C:\\Windows\\Fonts ; à défaut, la police de Pillow la remplace."""
import json
import math
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parent.parent
THEMES = RACINE / "themes"
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
L, H = 1280, 760


def couleur(objet, *chemin, defaut=None):
    """objet[chemin...][0].color.solid.color, la forme des visualStyles."""
    for cle in chemin:
        if isinstance(objet, list):
            objet = objet[0] if objet else {}
        objet = (objet or {}).get(cle)
        if objet is None:
            return defaut
    if isinstance(objet, list):
        objet = objet[0] if objet else {}
    if isinstance(objet, dict):
        objet = (objet.get("color") or objet).get("solid", {}).get("color")
    return objet or defaut


def police(nom, taille, gras=False):
    fichiers = {"calibri": ("calibri.ttf", "calibrib.ttf"), "segoe ui": ("segoeui.ttf", "segoeuib.ttf"),
                "arial": ("arial.ttf", "arialbd.ttf")}.get((nom or "").lower(), ("calibri.ttf", "calibrib.ttf"))
    try:
        return ImageFont.truetype(str(Path("C:/Windows/Fonts") / fichiers[gras]), taille)
    except OSError:
        return ImageFont.load_default()


def verifier(theme, fichier) -> list:
    erreurs = []
    if not theme.get("name"):
        erreurs.append("pas de « name »")
    couleurs = theme.get("dataColors") or []
    if not couleurs:
        erreurs.append("pas de « dataColors »")
    erreurs += [f"couleur invalide : {c}" for c in couleurs if not HEX.match(str(c))]
    return [f"{fichier.name} : {e}" for e in erreurs]


def dessiner(theme, sortie):
    vs = theme.get("visualStyles") or {}
    fond = couleur(vs, "page", "*", "wallpaper", defaut="#FFFFFF")
    page = couleur(vs, "page", "*", "background", defaut=fond)
    carte = couleur(vs, "*", "*", "background", defaut=page)
    try:
        grille = vs["*"]["*"]["categoryAxis"][0]["gridlineColor"]["solid"]["color"]
    except (KeyError, IndexError, TypeError):
        grille = "#DDDDDD"
    tc = theme.get("textClasses") or {}
    texte = (tc.get("title") or {}).get("color") or theme.get("foreground") or "#222222"
    discret = (tc.get("label") or {}).get("color") or texte
    nom_police = (tc.get("title") or {}).get("fontFace") or "Calibri"
    data = theme.get("dataColors") or ["#888888"]
    bon, neutre, mauvais = (theme.get("good") or data[0], theme.get("neutral") or data[-1],
                            theme.get("bad") or data[min(4, len(data) - 1)])
    accent = theme.get("tableAccent") or data[0]

    img = Image.new("RGB", (L, H), fond)
    d = ImageDraw.Draw(img)
    f_titre, f_callout = police(nom_police, 26, True), police(nom_police, 34, True)
    f_txt, f_petit = police(nom_police, 16), police(nom_police, 13)
    d.rounded_rectangle((16, 16, L - 16, H - 16), 10, fill=page)
    d.text((40, 32), theme.get("name", ""), font=f_titre, fill=texte)
    d.text((40, 66), "Aperçu : une page de rapport factice, peinte avec le thème",
           font=f_petit, fill=discret)

    def boite(x0, y0, x1, y1, titre):
        d.rounded_rectangle((x0, y0, x1, y1), 8, fill=carte)
        d.text((x0 + 14, y0 + 10), titre, font=f_txt, fill=texte)

    # quatre cartes
    cartes = [("Ventes", "1,24 M$", "+8,2 %", bon), ("Marge", "31,5 %", "+0,4 pt", bon),
              ("Panier moyen", "18,40 $", "=", neutre), ("Retours", "2,1 %", "+0,6 pt", mauvais)]
    w = (L - 80 - 3 * 16) // 4
    for i, (t, v, e, c) in enumerate(cartes):
        x = 40 + i * (w + 16)
        boite(x, 100, x + w, 200, t)
        d.text((x + 14, 132), v, font=f_callout, fill=texte)
        d.text((x + w - 14, 146), e, font=f_txt, fill=c, anchor="ra")
        d.rounded_rectangle((x, 196, x + w, 200), 2, fill=c)

    # histogramme groupé : trois séries
    x0, y0, x1, y1 = 40, 216, 640, 500
    boite(x0, y0, x1, y1, "Ventes par trimestre")
    base, haut = y1 - 34, y0 + 50
    for k in range(4):
        y = base - k * (base - haut) / 3
        d.line((x0 + 20, y, x1 - 20, y), fill=grille, width=1)
    series = [[52, 61, 58, 74], [40, 47, 55, 60], [30, 28, 36, 41]]
    groupe = (x1 - x0 - 60) / 4
    larg = groupe / 4.5
    for t in range(4):
        gx = x0 + 40 + t * groupe
        for s, vals in enumerate(series):
            h = vals[t] / 80 * (base - haut)
            bx = gx + s * (larg + 4)
            d.rectangle((bx, base - h, bx + larg, base), fill=data[s % len(data)])
        d.text((gx + 1.5 * larg, base + 8), f"T{t + 1}", font=f_petit, fill=discret, anchor="ma")

    # anneau : toutes les couleurs de données
    x0, y0, x1, y1 = 656, 216, 1240, 500
    boite(x0, y0, x1, y1, "Part par catégorie")
    cx, cy, r = x0 + 150, (y0 + y1) / 2 + 14, 100
    parts = [6 - i * 0.6 for i in range(len(data))]
    debut = -90
    for i, p in enumerate(parts):
        fin = debut + 360 * p / sum(parts)
        d.pieslice((cx - r, cy - r, cx + r, cy + r), debut, fin, fill=data[i])
        debut = fin
    d.ellipse((cx - r * 0.58, cy - r * 0.58, cx + r * 0.58, cy + r * 0.58), fill=carte)
    for i, c in enumerate(data[:8]):
        ly = y0 + 60 + i * 26
        d.rounded_rectangle((x0 + 300, ly, x0 + 316, ly + 16), 3, fill=c)
        d.text((x0 + 326, ly), f"Catégorie {i + 1}", font=f_petit, fill=discret)

    # courbes, sur toute la largeur
    x0, y0, x1, y1 = 40, 516, 860, 728
    boite(x0, y0, x1, y1, "Tendance sur 12 mois")
    base, haut = y1 - 24, y0 + 46
    for k in range(3):
        y = base - k * (base - haut) / 2
        d.line((x0 + 20, y, x1 - 20, y), fill=grille, width=1)
    for s in range(min(3, len(data))):
        pts = [(x0 + 30 + m * (x1 - x0 - 60) / 11,
                base - (0.35 + 0.18 * s + 0.2 * math.sin(m / 1.7 + s * 1.3)) * (base - haut))
               for m in range(12)]
        d.line(pts, fill=data[s], width=3, joint="curve")

    # la palette, codes compris
    x0, y0, x1, y1 = 876, 516, 1240, 728
    boite(x0, y0, x1, y1, "Palette")
    for i, c in enumerate(data[:12]):
        col, lig = i % 2, i // 2
        px, py = x0 + 14 + col * 172, y0 + 44 + lig * 28
        d.rounded_rectangle((px, py, px + 22, py + 22), 4, fill=c)
        d.text((px + 30, py + 3), c.upper(), font=f_petit, fill=texte)
    d.text((x0 + 14, y1 - 26), f"accent {accent.upper()}", font=f_petit, fill=discret)
    img.save(sortie)


def main(noms):
    dossiers = [THEMES / n for n in noms] if noms else sorted(p for p in THEMES.iterdir() if p.is_dir())
    erreurs = []
    for dossier in dossiers:
        for fichier in sorted(dossier.glob("*.json")):
            theme = json.loads(fichier.read_text(encoding="utf-8-sig"))
            e = verifier(theme, fichier)
            erreurs += e
            if not e:
                dessiner(theme, dossier / "apercu.png")
                print("écrit :", (dossier / "apercu.png").relative_to(RACINE))
    for e in erreurs:
        print("ERREUR", e)
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
