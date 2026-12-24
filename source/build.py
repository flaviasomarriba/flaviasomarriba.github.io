#!/usr/bin/env python3
"""Fabrique toutes les pages HTML du site (10 pages x 4 langues).

    python3 source/build.py

Textes      : source/textes.py
Positions   : source/positions.json (d = ordinateur, sur une page large de 1024 ; m = mobile, sur 320)
Mise en page: la variable PAGES ci-dessous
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
    "other": [
        ("group", [("h1", "title", "a111bc"), ("pic", "b39feb"), ("pic", "d12e70"), ("pic", "fd4386"), ("pic", "cff2bd"),
                   ("text", "crochet", "91fc34"), ("pic", "142513"), ("pic", "ad21f6"), ("pic", "bc650a"),
                   ("pic", "984c4b"), ("pic", "0697be")]),
        ("group", [("h2", "h2", "544c28"), ("pic", "544c2a"), ("text", "pierrot", "5c3985"), ("pic", "d2b1cc"),
                   ("pic", "0953bd"), ("pic", "d0c3fa"), ("pic", "1a71f5")]),
        ("group", [("text", "carnaval", "e442ff"), ("pic", "705b1b"), ("pic", "d951d7"), ("pic", "347fe8"),
                   ("box", "4b7412"), ("pic", "7700c6"), ("pic", "fd9809")]),
        ("group", [("text", "h26", "4aac2a"), ("pic", "528155"), ("pic", "d8f68f"), ("pic", "e80fdc"), ("pic", "a92314"),
                   ("pic", "56c657"), ("pic", "89ef37")]),
        ("group", [("text", "h24", "113c09"), ("pic", "6ab371"), ("pic", "c93034"), ("pic", "91f9f3"), ("pic", "df748f"),
                   ("text", "h24b", "571204")]),
        ("group", [("text", "h22", "74aa58"), ("pic", "256456"), ("pic", "08916b"), ("pic", "564767"), ("pic", "fd2f7a")]),
        ("group", [("text", "hatter", "107c80"), ("pic", "a6e6f4"), ("pic", "4fe185"), ("pic", "8c8193"), ("pic", "1dc161"),
                   ("pic", "0cd13d")]),
        ("group", [("h2", "h3", "50d6e4"), ("pic", "cca8ec"), ("text", "p1", "21a637"), ("pic", "f3768c"),
                   ("text", "p2", "0a9a47"), ("pic", "2c615d"), ("text", "p3", "d1b1d7")], "stack"),
        ("group", [("pic", "766850"), ("text", "p4", "6d3348"), ("pic", "65a015"), ("text", "p5", "75d597"),
                   ("pic", "c0d012"), ("text", "p6", "01eef4")], "stack"),
        ("group", [("pic", "20ec58"), ("text", "p7", "01dc89"), ("pic", "cc6e7b"), ("text", "p8", "aa8c45"),
                   ("pic", "39d561"), ("text", "p9", "7ad0c9")], "stack"),
        ("group", [("pic", "ce4bb9"), ("text", "p10", "cf8893"), ("pic", "931696"), ("text", "p11", "81d0bf"),
                   ("pic", "533c2f"), ("text", "p12", "3619d2")], "stack"),
        ("text", "more", "1df334"),
    ],
}
# Accueil : (page, id de l'image, id du texte)
HOME = [("koi", "a2dc0a", "a6f0d4"), ("melissa", "2941f4", "185dc4"), ("whisphair", "bd8102", "ed9a67"),
        ("permissiontoact", "b32b8e", "bf2aec"), ("woodlight", "fa87a3", "ed9746"), ("abracadabra", "882b3b", "8a5c6e"),
        ("tu_heal", "78272d", "35de85")]
# Ruban jaune de l'accueil, projets hors études : (clé du titre, page, ancre, image, cadrage)
# Pour en ajouter un : une ligne ici et son titre "perso.<clé>" dans textes.py.
# "textile" mène aux costumes de la page maquillage tant que sa propre page n'existe pas.
PERSO = [("makeup", "other", "", "hi-be9b43", "22% 50%"),
         ("textile", "other", "#costumes", "other-705b1b", "50% 30%")]
# Hauteurs de départ corrigées à la main (le reste vient de positions.json)
Y = {("aboutme", "b"): 296, ("aboutme", "c"): 535, ("aboutme", "title"): 91, ("tu_heal", "d"): 2154}
# Largeurs maximales de quelques légendes (ordinateur, mobile)
WMAX = {"0a9a47": (196, 280), "75d597": (212, 280), "21a637": (228, 280), "91fc34": (195, 152), "571204": (238, 280)}
POS["permissiontoact"]["1d8941"]["m"] = [122, 112, 220, 124]
# Hauteur réservée à un texte, quand il est plus court que dans la version d'origine
SLOT = {("permissiontoact", "e"): 112}
END = {"koi": 4551, "tu_heal": 2480, "woodlight": 3644, "melissa": 2629, "permissiontoact": 3215, "abracadabra": 3253,
       "whisphair": 2460, "aboutme": 1327, "other": 7120}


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
            ext = "" if u.startswith("mailto:") else ' target="_blank" rel="noopener"'
            return f'<a href="{u}"{ext}>{m[1]}</a>'

        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"~(.+?)~", r'<span class="sc">\1</span>', s)
        return "".join(f"<{tag}>{p.replace(chr(10), '<br>')}</{tag}>" for p in s.split("\n\n"))

    # --- éléments
    def pic(self, i, cls="", style="", link=None, lazy=True, alt=None):
        self.img_no += 1
        w, h = SIZES[f"{self.page}-{i}"]
        alt = alt if alt is not None else f"{self.name} – {self.img_no}"
        lz = ' loading="lazy"' if lazy else ""
        if i == "08916b":
            style += ";object-position:50% 22%"
        im = (f'<img class="{cls}" style="{style}" src="{self.up}assets/img/{self.page}-{i}.webp" '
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
            anchor = ' id="costumes"' if (self.page, a) == ("other", "h2") else ""
            return f'<{kind}{anchor} class="{cls} h2" style="{css}">{html.escape(s, quote=False).replace(chr(10), "<br>")}</{kind}>'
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

    def home(self):
        P = POS["hi"]
        out = [f'<h1 class="welcome">{self.t("hi.welcome")}</h1>']
        for page, i, c in HOME:
            q, m, z = P[i]["d"], P[i]["m"], P[i]["z"] - 300
            r, n = P[c]["d"], P[c]["m"]
            img = self.pic(i, "f", f"--x:{q[0]};--y:{q[1]};--w:{q[2]};--h:{q[3]};--mx:{m[0]};--my:{m[1]};--mw:{m[2]};--mh:{m[3]};z-index:{z + 1}",
                           lazy=False, alt="")
            title = html.escape(self.t(f"hi.{page}.t"), quote=False)
            sub = self.rich(self.t(f"hi.{page}"), "span") if f"hi.{page}" in T else ""
            out.append(f'<a class="card c-{page}" href="{self.url(page)}">{img}'
                       f'<span class="f cap" style="--x:{r[0]};--y:{r[1]};--w:{r[2]};--h:{r[3]};--mx:{n[0]};--my:{n[1]};--mw:{min(n[2], 316 - n[0])};--mh:{n[3]};z-index:{z}">'
                       f'<b>{title}</b>{sub}</span></a>')
        polaroids = []
        for key, page, anchor, img, crop in PERSO:
            w, h = SIZES[img]
            polaroids.append(f'<a class="polaroid" href="{self.url(page)}{anchor}"><img src="{self.up}assets/img/{img}.webp" width="{w}" height="{h}" '
                             f'style="object-position:{crop}" alt="" decoding="async"><b>{self.t("perso." + key)}</b></a>')
        band = (f'<section class="perso"><div><h2>{self.t("perso.title")}</h2><p class="sc">{self.t("perso.sub")}</p></div>'
                f'<div class="polaroids">\n' + "\n".join(polaroids) + "\n</div></section>")
        return '<main class="home"><div class="g">\n' + "\n".join(out) + f"\n</div>\n{band}\n</main>"

    def render(self):
        home = self.page == "hi"
        plain = re.sub(r"<[^>]+>", "", T[("other" if self.page == "other" else self.page) + ".title"][self.n]).replace("\n", " ") if not home else ""
        plain = {"abracadabra": "Abracadabra", "koi": "Ballad of a Frog", "other": T["hi.other.t"][self.n]}.get(self.page, plain)
        self.name = plain or "Flavia Luna"
        title = f"{plain} – Flavia Luna" if plain else "Flavia Luna – Portfolio"
        body = self.home() if home else self.body()
        desc = self.t("ui.desc")
        if f"{self.page}.a" in T or self.page == "koi":
            s = T.get(f"{self.page}.a", T["koi.intro"])[self.n].split("\n\n")
            desc = (s[1] if self.page == "koi" else s[0]).split("\n")[0]
            desc = desc if len(desc) < 200 else desc[:197].rsplit(" ", 1)[0] + "…"
        path = lambda l: SITE + ("" if l == "en" else l + "/") + ("" if home else self.page + "/")
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{path(l)}">' for l in LANGS)
        cur = lambda c: ' aria-current="page"' if c else ""
        langs = "".join(f'<a href="{self.url(self.page, l)}" hreflang="{l}" lang="{l}"{cur(l == self.lang)}>{l}</a>' for l in LANGS)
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
</head>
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
VERSION = hashlib.md5((ROOT / "assets/style.css").read_bytes() + (ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]

if __name__ == "__main__":
    n = 0
    for lang in LANGS:
        for page in ["hi", *PAGES]:
            p = Page(page, lang)
            d = ROOT / ("" if lang == "en" else lang) / ("" if page == "hi" else page)
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(p.render())
            n += 1
    urls = "".join(f"<url><loc>{SITE}{'' if l == 'en' else l + '/'}{'' if p == 'hi' else p + '/'}</loc></url>\n" for l in LANGS for p in ["hi", *PAGES])
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print(n, "pages")
