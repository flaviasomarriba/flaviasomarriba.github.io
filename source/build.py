#!/usr/bin/env python3
"""Fabrique toutes les pages HTML du site (12 pages x 4 langues).

    python3 source/build.py

Textes      : source/textes.py
Positions   : source/positions.json (d = ordinateur, sur une page large de 1024 ; m = mobile, sur 320)
Mise en page: les variables PAGES et SECTIONS ci-dessous
"""
import hashlib
import html
import json
import re
from pathlib import Path

from textes import LANGS, T

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://flaviasomarriba.github.io/"
POS = json.loads((ROOT / "source/positions.json").read_text())

# Blocs, de haut en bas :
#   ("title",) ("meta",)                   titre ; colonne de gauche
#   ("text", clé, id)                      un texte
#   ("pic", id) ("video", id, id YouTube) ("slides", id, nombre d'images)
#   ("group", [éléments], options)         éléments placés librement ; "stack" = empilés sur mobile
#   ("beside", clé, id texte, id image)    texte avec une image à sa droite
PAGES = {
    "koi": [
        ("title", "f6e730"), ("meta", "f6e732"), ("text", "intro", "f6e731", "after"),
        ("group", [("pic", "57334a"), ("pic", "e68ed7")], "before"),
        ("text", "ongoing", "f6e737"), ("pic", "ed51d9"), ("text", "video", "14c416"),
        ("group", [("pic", "21ba8b"), ("video", "20df3e", "BvkgDk5hjmY")], "stack"),
        ("video", "5e8b05", "X0EwVtGdgPc"),
        ("text", "interview", "88cbf5"), ("text", "b2025", "d76556"), ("slides", "2fdecd", 15),
        ("text", "b2024", "1ff8a1"), ("group", [("pic", "68a9cd"), ("pic", "b44ef7")]), ("slides", "dc12c2", 7),
        ("group", [("pic", "0d8ac4"), ("pic", "c972c7"), ("pic", "9c335d")]),
    ],
    "tu_heal": [
        ("title", "88442f"), ("meta", "884431"), ("text", "a", "884430"), ("pic", "884432"), ("text", "b", "53955a"),
        ("pic", "884435"), ("text", "c", "bd12b4"), ("pic", "884439"), ("text", "d", "33d7ed"),
    ],
    "woodlight": [
        ("title", "3da2ae"), ("meta", "3da2b0"), ("text", "a", "3da2af"), ("pic", "3da2b1"), ("text", "b", "3da2b4"),
        ("group", [("pic", "3da2bc"), ("pic", "3da2b2")]), ("text", "c", "3da2b6"), ("text", "d", "3da2bd"),
        ("group", [("pic", "3da2b7"), ("pic", "3da2b8")], "stack"), ("text", "e", "3da2bb"),
        ("group", [("pic", "3da2ba"), ("pic", "3da2b9")], "stack"),
    ],
    "melissa": [
        ("title", "745180"), ("meta", "745182"), ("text", "a", "745181"),
        ("group", [("pic", "745183"), ("pic", "745186")]), ("text", "b", "3f34bc"), ("pic", "88f004"),
        ("group", [("pic", "a87868"), ("text", "3d", "fd63f1")], "desk"),
        ("group", [("pic", "555bdb", "https://www.instagram.com/reels/CxK5nXPtq7P/"), ("text", "mat", "64be5a")]),
    ],
    "permissiontoact": [
        ("title", "08eaaf"), ("meta", "08eab1"), ("text", "a", "08eab0"), ("pic", "08eab2"), ("text", "b", "08eab6"),
        ("text", "c", "3bc5b5"),
        ("group", [("pic", "d71de7"), ("pic", "13f03c"), ("pic", "eefa2e"), ("pic", "3be458")]),
        ("text", "d", "08eab8"), ("pic", "bf41d0"), ("text", "e", "08eab9"),
        ("group", [("pic", "86968d"), ("text", "f", "b7b9ed")], "stack flip"),
    ],
    "abracadabra": [
        ("title", "1b5314"), ("meta", "1b5316"), ("text", "a", "1b5315"), ("pic", "1b5317"), ("text", "b", "624d80"),
        ("group", [("pic", "38a93c"), ("pic", "aff4e4")]), ("text", "c", "30b6a2"), ("text", "d", "261b2e"),
        ("pic", "9b957e"), ("text", "e", "1b531b"),
        ("group", [("pic", "9e2e13"), ("pic", "9e336e"), ("pic", "c087ab"), ("pic", "6286be")]),
        ("text", "f", "ec67d5"), ("video", "85f5ea", "mYmRVzLvzZI"),
    ],
    "whisphair": [
        ("title", "4d3ce3"), ("meta", "4d3ce5"), ("text", "a", "4d3ce4"), ("pic", "4d3ce6"), ("text", "b", "4d3cf1"),
        ("pic", "4d3cea"), ("text", "c", "4eca5f"), ("pic", "4af091"),
    ],
    "aboutme": [
        ("title", "a05319"), ("meta", "b91ed4"), ("text", "a", "a0531a"),
        ("beside", "b", "a0531a", "f8d5b0"), ("text", "c", "a0531a"), ("beside", "d", "6be4b6", "f088fd"),
    ],
}
# Pages en sections : titre à gauche, images à droite. Chaque section : (clé du titre dans textes.py, blocs).
#   ("row", hauteur max, images)      images côte à côte, même hauteur, sans recadrage
#   ("making", images)                pareil en plus petit, sous le mot « réalisation »
#   ("figs", [(image, texte), ...])   images légendées, côte à côte (l'une sous l'autre sur mobile)
#   ("over", hauteur, hauteur mobile, [(image, [x, y, l, h], [x, y, l, h] mobile), ...])  images superposées
#   ("mosaic", images)                en colonnes, sans recadrage
#   ("carton", textes, images)       carton à dessins qu'on ouvre et qu'on feuillette (assets/carton.css et carton.js)
#   ("carnets",)                      l'étagère de carnets, décrite dans CARNETS (assets/carnets.css et carnets.js)
#   ("objets", images)               objets détourés, espacés régulièrement, sans légende
#   ("mug",)                          le mug en 3D (assets/mug.css et mug.js)
#   ("tirages", [(texte, images), ...])  un même tampon en plusieurs couleurs : on choisit le tirage sous l'image
#   ("note", texte)
# Une section sans contenu n'est simplement pas écrite ici.
# Une image s'écrit sans "other-" ni ".webp" : "705b1b" est assets/img/other-705b1b.webp.
# L'ordre des lignes est l'ordre sur la page. Le titre de "carnaval" est "costume.carnaval" dans textes.py.
SECTIONS = {
    # ---- Costume et création textile : une partie par costume, le crochet à la fin
    "costume": [
        ("carnaval", [
            ("over", 288, 415, [("705b1b", [0, 0, 192, 288], [0, 0, 136, 204]), ("d951d7", [201, 0, 192, 288], [144, 0, 136, 204]),
                                ("347fe8", [368, 0, 384, 288], [61, 190, 300, 225])]),
            ("making", ["fd9809", "7700c6"])]),
        ("h26", [
            ("over", 392, 269, [("528155", [88, 22, 259, 345], [0, 0, 140, 187]), ("d8f68f", [347, 22, 259, 345], [140, 0, 140, 187]),
                                ("e80fdc", [-28, 0, 190, 392], [-8, 65, 99, 203]), ("a92314", [434, 130, 294, 420], [146, 60, 181, 258])]),
            ("making", ["56c657", "89ef37"])]),
        ("h24", [("row", 427, ["6ab371"]), ("making", ["c93034", "91f9f3", "df748f"]), ("note", "h24b")]),
        ("hatter", [("row", 427, ["a6e6f4", "4fe185"]), ("making", ["8c8193", "1dc161", "0cd13d"])]),
        ("pierrot", [("row", 427, ["544c2a", "d2b1cc"]), ("making", ["0953bd", "d0c3fa", "1a71f5"])]),
        ("h22", [("row", 427, ["256456", "08916b"]), ("making", ["564767", "fd2f7a"])]),
        ("crochet", [("figs", [("cff2bd", "crochet1")])]),
    ],
    # ---- Atelier
    "atelier": [
        ("carnets", [("carnets",)]),
        # Dessins de Linz : other-linz-1 à other-linz-10. Pour un 11e dessin, écrire range(1, 12).
        ("linz", [("carton", "linz", [f"linz-{n}" for n in range(1, 11)])]),
        ("earrings", [("objets", ["bo-clown", "bo-tubes", "bo-palette", "bo-lettre", "bo-cadre", "bo-livre"])]),
        ("ceramics", [("mug",)]),
        ("prints", [("tirages", [("calcots", ["calcots-2", "calcots-1", "calcots-3", "calcots-5"]), ("calcotets", [f"calcotets-{n}" for n in range(1, 5)])]),
                    ("row", 155, ["mer", "meduse", "fls", "cbs"]), ("row", 185, ["poisson", "visage", "sac"])]),
    ],
    # ---- Maquillage artistique. Archive : (image, légende) ; "p1" est "other.p1" dans textes.py
    "other": [
        ("archive", [
            ("figs", [("cca8ec", "p1"), ("f3768c", "p2"), ("2024c1", "p13")]),
            ("figs", [("2c615d", "p3"), ("766850", "p4"), ("65a015", "p5")]),
            ("figs", [("c0d012", "p6"), ("20ec58", "p7"), ("cc6e7b", "p8")]),
            ("figs", [("39d561", "p9"), ("ce4bb9", "p10"), ("931696", "p11"), ("533c2f", "p12")]),
            ("note", "more")]),
        # Maquillages avec dessins, sans légende
        ("drawings", [("mosaic", ["fd4386", "142513", "b39feb", "984c4b", "bc650a", "d12e70", "ad21f6"])]),
    ],
}
# Carnets de l'étagère, du plus ancien au plus récent (dans Atelier, bloc "carnets").
#   periode   écrite sur la couverture et sur le dos ; numero seulement si deux carnets ont la même période
#   pages     images de assets/img, sans "other-" ni ".webp". Liste vide = carnet marqué « à venir », qui ne s'ouvre pas.
#             Chaque page a sa description dans textes.py : "atelier.carnet6-2"
#   couleur, dos (dos toilé ou élastique), texte (sur la couverture), texte_dos (sur le dos toilé), encre (son nom)
#   toile     True = dos toilé, False = élastique
#   nom       version de son nom écrit à la main : "a", "b" ou "c" (source/signatures.svg)
#   format    largeur divisée par hauteur ; taille : 1 = le plus grand ; epaisseur : 0.12 = fin, 0.18 = épais
CARNETS = [
    dict(periode="2015-2016", pages=[], couleur="#d0a878", dos="#f2e6cf", encre="#54300f", nom="c", format=.76, taille=.94, epaisseur=.15),
    dict(periode="2016-2017", pages=[], couleur="#5b73a0", dos="#e9b75f", texte="#fff", texte_dos="#14213d", toile=True, encre="#fbf0da", nom="a", format=.7, taille=1, epaisseur=.13),
    dict(periode="2017-2018", pages=[], couleur="#f6e2a4", dos="#5b73a0", texte_dos="#fff", toile=True, encre="#2c4168", nom="b", format=.8, taille=.84, epaisseur=.17),
    dict(periode="2022", pages=[], couleur="#b3cade", dos="#f7f0df", encre="#1d355c", nom="c", format=.74, taille=.97, epaisseur=.125),
    dict(periode="2023-2025", pages=[], couleur="#efb957", dos="#fbf1da", toile=True, encre="#5a340a", nom="a", format=.8, taille=.87, epaisseur=.18),
    dict(periode="2026", numero=1, pages=[f"carnet6-{n}" for n in range(2, 7)], couleur="#f4eee1", dos="#14213d", encre="#14213d", nom="b", format=.63, taille=1, epaisseur=.135),
    dict(periode="2026", numero=2, pages=[f"carnet7-{n}" for n in range(1, 24)], couleur="#e3d6b8", dos="#e2a03f", encre="#4d3714", nom="c", format=.63, taille=.92, epaisseur=.15),
]
# Accueil, projets d'études : (page, id de l'image, id du texte). Leur place est dans positions.json, à "hi".
HOME = [("koi", "a2dc0a", "a6f0d4"), ("melissa", "2941f4", "185dc4"), ("whisphair", "bd8102", "ed9a67"),
        ("permissiontoact", "b32b8e", "bf2aec"), ("woodlight", "fa87a3", "ed9746"), ("abracadabra", "882b3b", "8a5c6e"),
        ("tu_heal", "78272d", "35de85")]
# Ruban jaune de l'accueil, projets hors études : (page, image, cadrage)
# Cadrage "50% 28%" : gauche-droite puis haut-bas (0% = haut, 100% = bas).
# Pour en ajouter un : une ligne ici et son titre "perso.<page>" dans textes.py.
PERSO = [("other", "other-984c4b", "50% 4%"), ("costume", "other-705b1b", "50% 24%"), ("atelier", "other-visage", "50% 34%")]
# Hauteurs de départ corrigées à la main (le reste vient de positions.json)
Y = {("aboutme", "b"): 296, ("aboutme", "c"): 535, ("aboutme", "title"): 91, ("tu_heal", "d"): 2154}
# Largeurs maximales de quelques légendes (ordinateur, mobile)
WMAX = {}
POS["permissiontoact"]["1d8941"]["m"] = [122, 112, 220, 124]
# Hauteur réservée à un texte, quand il est plus court que dans la version d'origine
SLOT = {("permissiontoact", "e"): 112}
# Hauteur de chaque page sur ordinateur : à augmenter si on ajoute quelque chose tout en bas
END = {"koi": 4551, "tu_heal": 2480, "woodlight": 3644, "melissa": 2629, "permissiontoact": 3215, "abracadabra": 3253,
       "whisphair": 2460, "aboutme": 1327}


class Page:
    def __init__(self, page, lang):
        self.page, self.lang, self.n = page, lang, LANGS.index(lang)
        self.depth = (lang != "en") + (page != "hi")
        self.up = "../" * self.depth
        self.img_no = 0

    # --- textes
    def t(self, key):
        s = T[key][self.n]
        if self.lang == "fr":
            s = re.sub(r" ([:;!?»])", "\u00a0\\1", s).replace("« ", "«\u00a0")
        return s

    def url(self, page, lang=None):
        lang = lang or self.lang
        path = ("" if lang == "en" else lang + "/") + ("" if page == "hi" else page + "/")
        return (self.up + path) or "./"

    def rich(self, s, tag="p"):
        s = html.escape(s, quote=False)

        def link(m):
            u = m[2]
            if u.startswith("@"):
                return f'<a href="{self.url(u[1:])}">{m[1]}</a>'
            if u.startswith("/"):  # fichier du site, par exemple le CV
                u = self.up + u[1:]
            ext = "" if u.startswith("mailto:") else ' target="_blank" rel="noopener"'
            return f'<a href="{u}"{ext}>{m[1]}</a>'

        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"~(.+?)~", r'<span class="sc">\1</span>', s)
        return "".join(f"<{tag}>{p.replace(chr(10), '<br>')}</{tag}>" for p in s.split("\n\n"))

    # --- éléments
    def pic(self, i, cls="", style="", link=None, lazy=True, alt=None):
        self.img_no += 1
        name = f"{'other' if self.page in SECTIONS else self.page}-{i}"
        w, h = SIZES[name]
        alt = alt if alt is not None else f"{self.name} – {self.img_no}"
        lz = ' loading="lazy"' if lazy else ""
        im = (f'<img class="{cls}" style="{style}" src="{self.up}assets/img/{name}.webp" '
              f'width="{w}" height="{h}" alt="{html.escape(alt)}"{lz} decoding="async">')
        if link:
            im = im.replace(f'class="{cls}" style="{style}" ', "")
            return f'<a class="piclink {cls}" style="{style}" href="{link}" target="_blank" rel="noopener">{im}</a>'
        return im

    def video(self, yt, cls="", style=""):
        return (f'<div class="video {cls}" style="{style}"><iframe src="https://www.youtube-nocookie.com/embed/{yt}?rel=0" '
                f'title="{self.t("ui.video")} – {html.escape(self.name)}" loading="lazy" allowfullscreen '
                f'referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen"></iframe></div>')

    def slides(self, i, n, cls="", style=""):
        ims = "".join(self.pic(f"{i}-{k:02d}", alt=f"{self.name} – {k}/{n}") for k in range(1, n + 1))
        return (f'<div class="slides {cls}" style="{style}"><div class="track" tabindex="0">{ims}</div>'
                f'<button class="prev" type="button" aria-label="{self.t("ui.prev")}"></button>'
                f'<button class="next" type="button" aria-label="{self.t("ui.next")}"></button>'
                f'<span class="count">1/{n}</span></div>')

    def free(self, item, y0, my0, stack):
        """Un élément placé librement dans un groupe."""
        kind, a = item[0], item[1]
        i = item[2] if kind in ("text", "h1", "h2") else a
        p = POS[self.page][i]
        x, y, w, h = p["d"]
        if kind == "text":  # les textes ne dépassent jamais de l'écran
            w = min(w, 1016 - x, WMAX.get(i, (999, 999))[0])
        css = f"--x:{x};--y:{round(y - y0, 1)};--w:{w};--h:{h};z-index:{p['z'] - 300 if p['z'] >= 300 else 1}"
        cls = "f"
        if p["m"]:
            mx, my, mw, mh = p["m"]
            if kind == "text":
                mw = min(mw, 312 - mx, WMAX.get(i, (999, 999))[1])
            css += f";--mx:{mx};--my:{round(my - my0, 1)};--mw:{mw};--mh:{mh}"
        elif not stack:
            cls += " desk"
        if kind == "box":  # fond gris derrière une légende
            return f'<div class="{cls} box desk" style="{css}"></div>'
        if kind == "pic":
            return self.pic(a, cls, css, link=item[2] if len(item) > 2 else None)
        if kind == "video":
            return self.video(item[2], cls, css)
        s = self.t(f"{self.page}.{a}")
        if kind in ("h1", "h2"):
            return f'<{kind} class="{cls} h2" style="{css}">{html.escape(s, quote=False).replace(chr(10), "<br>")}</{kind}>'
        return f'<div class="{cls} text" style="{css}">{self.rich(s)}</div>'

    def block_y(self, b):
        k = b[0]
        name = b[1] if k in ("text", "beside") else k
        if (self.page, name) in Y:
            return Y[self.page, name]
        if k == "group":
            return min(POS[self.page][it[2] if it[0] in ("text", "h1", "h2") else it[1]]["d"][1] for it in b[1])
        return POS[self.page][b[2] if k in ("text", "beside") else b[1]]["d"][1]

    def body(self):
        P = POS[self.page]
        blocks = [b for b in PAGES[self.page] if b[0] != "meta"]
        ys = [self.block_y(b) for b in blocks] + [END[self.page]]
        shift = 0
        out = []
        for k, b in enumerate(blocks):
            y, slot = ys[k], round(ys[k + 1] - ys[k], 1)
            slot = SLOT.get((self.page, b[1]), slot) if b[0] == "text" else slot
            kind = b[0]
            opts = b[-1] if kind in ("group", "text") and isinstance(b[-1], str) else ""
            opts = opts if kind == "group" or opts in ("after", "before") else ""
            if kind == "title":
                x, w = P[b[1]]["d"][0], P[b[1]]["d"][2]
                s = self.t(self.page + ".title").replace("\n", "<br>")
                out.append(f'<h1 class="b title" style="--x:{x};--w:{w};--s:{slot}">{s}</h1>')
                for m in PAGES[self.page]:
                    if m[0] == "meta":
                        q = P[m[1]]["d"]
                        out.append(f'<div class="meta" style="--y:{q[1]};--w:{318}">{self.rich(self.t(self.page + ".meta"))}</div>')
            elif kind == "text":
                q = P[b[2]]["d"]
                w = min(q[2], 565)
                out.append(f'<div class="b text {opts}" style="--x:{q[0]};--w:{w};--s:{slot}">{self.rich(self.t(f"{self.page}.{b[1]}"))}</div>')
            elif kind == "beside":
                q, r = P[b[2]]["d"], P[b[3]]["d"]
                out.append(f'<div class="b beside" style="--x:{q[0]};--w:{round(r[0] - q[0] - 16, 1)};--s:{slot}">'
                           f'<div class="text">{self.rich(self.t(f"{self.page}.{b[1]}"))}</div>'
                           + self.pic(b[3], "f", f"--x:{round(r[0] - q[0], 1)};--y:0;--w:{r[2]};--h:{r[3]}") + "</div>")
            elif kind in ("pic", "video", "slides"):
                q = P[b[1]]["d"]
                css = f"--x:{q[0]};--w:{q[2]};--h:{q[3]}"
                inner = (self.pic(b[1]) if kind == "pic" else self.video(b[2]) if kind == "video" else self.slides(b[1], b[2]))
                out.append(f'<div class="b media" style="{css};--s:{slot}">{inner}</div>')
            else:
                stack = "stack" in opts
                ids = [it[2] if it[0] in ("text", "h1", "h2") else it[1] for it in b[1]]
                ms = [P[i]["m"] for i in ids if P[i]["m"] and P[i]["m"][0] > -300]
                my0 = min((m[1] for m in ms), default=0)
                mh = max((m[1] + m[3] for m in ms), default=0) - my0
                h = max(P[i]["d"][1] + P[i]["d"][3] for i in ids) - y
                kids = "".join(self.free(it, y, my0, stack) for it in b[1])
                foc = ' tabindex="0"' if "flip" in opts else ""
                out.append(f'<div class="g {opts}"{foc} style="--s:{max(slot, round(h, 1))};--gh:{round(mh, 1)}">{kids}</div>')
        if self.page == "permissiontoact":  # le buste en haut à droite
            out.insert(0, self.free(("pic", "1d8941"), 0, 0, False).replace('class="f"', 'class="f bust"'))
        out.append(f'<a class="totop" href="#top">{self.t("ui.top")}</a>')
        return f'<main class="page" style="--y0:{ys[0]}">\n' + "\n".join(out) + "\n</main>"

    def sections(self):
        ratio = lambda i: round(SIZES[f"other-{i}"][0] / SIZES[f"other-{i}"][1], 4)
        t = lambda k: self.t(f"{self.page}.{k}")

        def row(ids, cap, cls=""):
            ims = "".join(self.pic(i, "", f"--r:{ratio(i)}") for i in ids)
            return f'<div class="row {cls}" style="--max:{round(cap * sum(map(ratio, ids)) + 9 * (len(ids) - 1))}">{ims}</div>'

        def block(b):
            kind = b[0]
            if kind == "row":
                return row(b[2], b[1])
            if kind == "making":
                return f'<h3 class="sc">{self.t("ui.making")}</h3>' + row(b[1], 185, "small")
            if kind == "figs":
                cap = round(300 * sum(ratio(i) for i, _ in b[1]) + 9 * (len(b[1]) - 1))
                return f'<div class="row figs" style="--max:{cap}">' + "".join(
                    f'<figure style="--r:{ratio(i)}">{self.pic(i)}<figcaption>{self.rich(t(k))}</figcaption></figure>' for i, k in b[1]) + "</div>"
            if kind == "over":
                ims = "".join(self.pic(i, "f", "--x:{};--y:{};--w:{};--h:{};--mx:{};--my:{};--mw:{};--mh:{}".format(*d, *m)) for i, d, m in b[3])
                return f'<div class="over" style="--s:{b[1]};--gh:{b[2]}">{ims}</div>'
            if kind == "mosaic":
                return '<div class="mosaic">' + "".join(self.pic(j) for j in b[1]) + "</div>"
            if kind == "carnets":
                texts = {k: t(f"carnets.{k}") for k in ("carnet", "numero", "bientot", "ouvrir", "tous", "precedente", "suivante", "couverture", "fin",
                                                         "et", "sur", "aide", "aideMobile", "aidePages", "aidePagesMobile")}
                books = [{"period": c["periode"], "no": c.get("numero"), "sign": c["nom"], "deep": c["epaisseur"], "ratio": c["format"],
                          "size": c["taille"], "cloth": c.get("toile", False),
                          "look": f'--c:{c["couleur"]};--b:{c["dos"]};--t:{c.get("texte", "#14213d")};--s:{c.get("texte_dos", "#14213d")};--n:{c["encre"]}',
                          "images": [{"src": f"{self.up}assets/img/other-{i}.webp", "alt": t(i)} for i in c["pages"]]} for c in CARNETS]
                data = lambda v: html.escape(json.dumps(v, ensure_ascii=False))
                return (f'<div class="carnets"><ul class="shelf" data-textes="{data(texts)}" data-carnets="{data(books)}"></ul>'
                        f'<p class="aide-carnets"></p></div>{(ROOT / "source/signatures.svg").read_text().strip()}')
            if kind == "objets":
                return '<div class="objets">' + "".join(self.pic(i) for i in b[1]) + "</div>"
            if kind == "mug":
                return f'<div class="mug">{self.pic("mug-fixe", alt="")}<canvas tabindex="0" role="img" aria-label="{html.escape(t("mug"))}"></canvas></div>'
            if kind == "tirages":
                out = []
                for key, ids in b[1]:
                    name = html.escape(t(key))
                    thumbs = "".join(f'<button type="button" aria-label="{name} {n}/{len(ids)}" aria-pressed="{"true" if n == 1 else "false"}">{self.pic(i, alt="")}</button>'
                                     for n, i in enumerate(ids, 1))
                    out.append(f'<div class="tirage">{self.pic(ids[0], alt=t(key))}<div>{thumbs}</div></div>')
                return '<div class="tirages">' + "".join(out) + "</div>"
            if kind == "carton":
                texts = {k: t(f"{b[1]}.{k}") for k in ("nom", "fermer", "precedent", "suivant", "sur", "aide", "aideMobile")}
                sheets = [{"src": f"{self.up}assets/img/other-{i}.webp", "w": SIZES[f"other-{i}"][0], "h": SIZES[f"other-{i}"][1], "alt": t(i)} for i in b[2]]
                data = lambda v: html.escape(json.dumps(v, ensure_ascii=False))
                bands = "".join(f'<svg class="elastique {c}" viewBox="0 0 100 100"><path vector-effect="non-scaling-stroke" d="{d}"/></svg>'
                                for c, d in (("haut", "M0 1 99 100"), ("bas", "M0 99 99 0")))
                return (f'<button class="carton chemise" type="button" aria-label="{html.escape(t(b[1] + ".ouvrir"))}" data-textes="{data(texts)}" data-dessins="{data(sheets)}">'
                        f'<span class="feuille"></span><span class="plat"><span>{t(b[1] + ".plat").replace(chr(10), "<br>")}</span></span>{bands}</button>')
            return f'<div class="note">{self.rich(t(b[1]))}</div>'

        out = [f'<h1 class="b title" style="--x:352;--w:648;--s:0">{html.escape(self.t("perso." + self.page))}</h1>',
               f'<div class="meta" style="--y:128;--w:318"><p class="sc">{self.t("perso.sub")}</p></div>']
        for key, blocks in SECTIONS[self.page]:
            # le carton porte déjà son titre : celui de gauche n'est gardé que pour les lecteurs d'écran
            hidden = ' class="cache"' if blocks[0][0] == "carton" else ""
            head, _, sub = html.escape(t(key), quote=False).partition("\n")
            sub = f"<p>{sub.replace(chr(10), ' ')}</p>" if sub else ""
            large = " large" if blocks[0][0] == "carnets" else ""  # les carnets prennent toute la largeur
            out.append(f'<section class="sec{large}"><header{hidden}><h2 class="h2">{head}</h2>{sub}</header><div>' + "".join(map(block, blocks)) + "</div></section>")
        out.append(f'<a class="totop" href="#top">{self.t("ui.top")}</a>')
        return '<main class="page" style="--y0:100">\n' + "\n".join(out) + "\n</main>"

    def home(self):
        P = POS["hi"]
        out = [f'<h1 class="welcome">{self.t("hi.welcome")}</h1>\n<p class="phrase">{self.t("hi.phrase")}</p>']
        for page, i, c in HOME:
            q, m, z = P[i]["d"], P[i]["m"], P[i]["z"] - 300
            r, n = P[c]["d"], P[c]["m"]
            img = self.pic(i, "f", f"--x:{q[0]};--y:{q[1]};--w:{q[2]};--h:{q[3]};--mx:{m[0]};--my:{m[1]};--mw:{m[2]};--mh:{m[3]};z-index:{z + 1}",
                           lazy=False, alt="")
            title = html.escape(self.t(f"hi.{page}.t"), quote=False)
            sub = self.rich(self.t(f"hi.{page}"), "span") if f"hi.{page}" in T else ""
            kind = html.escape(self.t(f"hi.{page}.type"), quote=False)
            name = html.escape(self.t(f"hi.{page}.nom"), quote=False) if f"hi.{page}.nom" in T else title
            expo = f'<em>{html.escape(self.t(f"hi.{page}.expo"), quote=False)}</em>' if f"hi.{page}.expo" in T else ""
            under = f'<span class="nom" aria-hidden="true" style="--x:{q[0]};--y:{round(q[1] + q[3], 1)};--w:{q[2]}"><b>{name}</b><i>{kind}</i>{expo}</span>'  # sous l'image, sur ordinateur
            out.append(f'<a class="card c-{page}" href="{self.url(page)}">{img}'
                       f'<span class="f cap" style="--x:{r[0]};--y:{r[1]};--w:{r[2]};--h:{r[3]};--mx:{n[0]};--my:{n[1]};--mw:{min(n[2], 316 - n[0])};--mh:{n[3]};z-index:{z}">'
                       f'<b>{title}</b><i>{kind}</i>{expo}{sub}</span>{under}</a>')
        polaroids = []
        for page, img, crop in PERSO:
            w, h = SIZES[img]
            polaroids.append(f'<a class="polaroid" href="{self.url(page)}"><img src="{self.up}assets/img/{img}.webp" '
                             f'width="{w}" height="{h}" style="object-position:{crop}" alt="" decoding="async"><b>{self.t("perso." + page)}</b></a>')
        band = (f'<section class="perso"><div><h2>{self.t("perso.title")}</h2><p class="sc">{self.t("perso.sub")}</p></div>'
                f'<div class="polaroids">\n' + "\n".join(polaroids) + "\n</div></section>")
        return '<main class="home"><div class="g">\n' + "\n".join(out) + f"\n</div>\n{band}\n</main>"

    def render(self):
        home = self.page == "hi"
        title_key = f"perso.{self.page}" if self.page in SECTIONS else f"{self.page}.title"
        plain = re.sub(r"<[^>]+>", "", T[title_key][self.n]).replace("\n", " ") if not home else ""
        plain = {"abracadabra": "Abracadabra", "koi": "Ballad of a Frog"}.get(self.page, plain)
        self.name = plain or "Flavia Luna"
        title = f"{plain} – Flavia Luna" if plain else "Flavia Luna – " + ("Portfoli" if self.lang == "ca" else "Portfolio")
        body = self.home() if home else self.sections() if self.page in SECTIONS else self.body()
        desc = self.t("ui.desc")
        if f"{self.page}.a" in T or self.page == "koi":
            s = T.get(f"{self.page}.a", T["koi.intro"])[self.n].split("\n\n")
            desc = (s[1] if self.page == "koi" else s[0]).split("\n")[0]
            desc = desc if len(desc) < 200 else desc[:197].rsplit(" ", 1)[0] + "…"
        path = lambda l: SITE + ("" if l == "en" else l + "/") + ("" if home else self.page + "/")
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{path(l)}">' for l in LANGS)
        cur = lambda c: ' aria-current="page"' if c else ""
        langs = "".join(f'<a href="{self.url(self.page, l)}" hreflang="{l}" lang="{l}"{cur(l == self.lang)}>{l}</a>' for l in LANGS)
        extra = "".join(f'<link rel="stylesheet" href="{self.up}assets/{f}.css?v={VERSION}">\n<script src="{self.up}assets/{f}.js?v={VERSION}" defer></script>\n'
                        for f, mark in (("carton", 'class="carton '), ("carnets", 'class="carnets"'), ("mug", 'class="mug"')) if mark in body)
        e = html.escape
        og = "koi-e68ed7" if self.page == "koi" else "hi-a2dc0a"
        return f"""<!doctype html>
<html lang="{self.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{path(self.lang)}">
{alts}<link rel="alternate" hreflang="x-default" href="{path('en')}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{path(self.lang)}">
<meta property="og:image" content="{SITE}assets/img/{og}.webp">
<link rel="icon" href="{self.up}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{self.up}assets/fonts/baskervville.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{self.up}assets/style.css?v={VERSION}">
<script src="{self.up}assets/site.js?v={VERSION}" defer></script>
{extra}</head>
<body id="top" class="p-{self.page}">
<header class="head">
<nav class="langs" aria-label="{self.t('ui.lang')}">{langs}</nav>
<a class="logo" href="{self.url('hi')}"{cur(home)}><span>Flavia</span> Luna</a>
<nav class="nav"><a href="{self.url('aboutme')}"{cur(self.page == 'aboutme')}>{self.t('nav.about')}</a></nav>
</header>
{body}
</body>
</html>
"""


def webp_size(f):
    b = f.read_bytes()[:30]
    if b[12:16] == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if b[12:16] == b"VP8L":
        v = int.from_bytes(b[21:25], "little")
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF


SIZES = {f.stem: webp_size(f) for f in (ROOT / "assets/img").glob("*.webp")}

# Change avec le style ou le script, pour que les navigateurs ne gardent pas l'ancienne version
VERSION = hashlib.md5(b"".join((ROOT / "assets" / f).read_bytes() for f in ("style.css", "site.js", "carton.css", "carton.js", "carnets.css", "carnets.js", "mug.css", "mug.js"))).hexdigest()[:8]

if __name__ == "__main__":
    n = 0
    for lang in LANGS:
        for page in ["hi", *PAGES, *SECTIONS]:
            p = Page(page, lang)
            d = ROOT / ("" if lang == "en" else lang) / ("" if page == "hi" else page)
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(p.render())
            n += 1
    urls = "".join(f"<url><loc>{SITE}{'' if l == 'en' else l + '/'}{'' if p == 'hi' else p + '/'}</loc></url>\n" for l in LANGS for p in ["hi", *PAGES, *SECTIONS])
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print(n, "pages")
