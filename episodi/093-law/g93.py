# Elementi grafici del caso 093 (John Law e la bolla del Mississippi, Parigi 1716-1720).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("092-bakerstreet", "091-tiara", "090-edalji", "079-hatton", "049-donazione", "048-rimet", "055-cavalli", "064-tavola-doria", "070-oro-troia"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g92 import *
import g92, fx, fi

WPL.update({"Edimburgo": (-3.19, 55.95), "Londra": (-0.13, 51.51), "Amsterdam": (4.90, 52.37), "Parigi": (2.35, 48.86),
            "Venezia": (12.34, 45.44), "Bruxelles": (4.35, 50.85), "New Orleans": (-90.07, 29.95), "Genova": (8.93, 44.41),
            "Roma": (12.5, 41.9), "Torino": (7.68, 45.07), "Louisiana": (-91.5, 31.0), "Melun": (2.66, 48.54)})

_c93 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
NAVY = (36, 44, 78, 255); SKIN = (214, 178, 150, 255); WIG = (226, 220, 206, 255); COAT = (128, 52, 44, 255); GRN = (60, 110, 76, 255)
DARK = (34, 36, 42, 255); STONE = (196, 186, 166, 255); WATER = (60, 100, 130, 255); BRN = (110, 80, 56, 255)


def _gent(d, P, lw, x, y, s, coat=COAT, wig=WIG, sash=False, q=False, f=None):
    # sagoma settecentesca: parrucca lunga, giacca lunga
    d.polygon([P(x - .16 * s, y + .95 * s), P(x - .12 * s, y + .38 * s), P(x + .12 * s, y + .38 * s), P(x + .16 * s, y + .95 * s)], fill=coat, outline=INK)
    d.ellipse([P(x - .14 * s, y + .02 * s), P(x + .14 * s, y + .34 * s)], fill=wig, outline=INK, width=lw)
    d.rectangle([P(x - .15 * s, y + .14 * s), P(x - .07 * s, y + .46 * s)], fill=wig, outline=INK)
    d.rectangle([P(x + .07 * s, y + .14 * s), P(x + .15 * s, y + .46 * s)], fill=wig, outline=INK)
    d.ellipse([P(x - .08 * s, y + .08 * s), P(x + .08 * s, y + .3 * s)], fill=SKIN, outline=INK, width=lw)
    d.polygon([P(x - .03 * s, y + .4 * s), P(x + .03 * s, y + .4 * s), P(x, y + .5 * s)], fill=PAP, outline=INK)
    if sash:
        d.line([P(x - .1 * s, y + .45 * s), P(x + .12 * s, y + .8 * s)], fill=(60, 90, 170, 255), width=lw * 4)
    if q and f is not None:
        d.text(P(x + .26 * s, y + .2 * s), "?", font=f, fill=GD, anchor="mm")


def _note(d, P, lw, x0, y0, x1, y1, f1, f2, val="1000"):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=(232, 224, 196, 255), outline=INK, width=lw)
    d.rectangle([P(x0 + .02, y0 + .02), P(x1 - .02, y1 - .02)], outline=BRN, width=lw)
    cx = (x0 + x1) / 2
    d.text(P(cx, y0 + (y1 - y0) * .2), "BANQUE ROYALE", font=f1, fill=INK, anchor="mm")
    d.text(P(cx, y0 + (y1 - y0) * .52), val, font=f2, fill=RD, anchor="mm")
    d.text(P(cx, y0 + (y1 - y0) * .8), "LIVRES TOURNOIS", font=f1, fill=INK, anchor="mm")


def spic93(name, size):
    k = (name, size)
    if k in _c93: return _c93[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name in ("law93", "law93_q"):
        _gent(d, P, lw, .5, .05, .9, q=(name == "law93_q"), f=f(.3))
        lab = "JOHN LAW · SAGOMA"
    elif name == "regent93":
        _gent(d, P, lw, .5, .12, .82, coat=NAVY, sash=True)
        d.polygon([P(.38, .14), P(.4, .04), P(.45, .1), P(.5, .02), P(.55, .1), P(.6, .04), P(.62, .14)], fill=GD, outline=INK)
        lab = "IL REGGENTE · SAGOMA"
    elif name == "louis93":
        d.polygon([P(.22, .62), P(.26, .28), P(.38, .46), P(.5, .22), P(.62, .46), P(.74, .28), P(.78, .62)], fill=GD, outline=INK, width=lw)
        d.rectangle([P(.22, .62), P(.78, .72)], fill=GD, outline=INK, width=lw)
        for x in (.3, .5, .7): d.ellipse([P(x - .03, .64), P(x + .03, .7)], fill=RD)
        lab = "1 SETTEMBRE 1715"
    elif name in ("note93", "note93_half", "note93_x"):
        _note(d, P, lw, .08, .25, .92, .72, f(.06), f(.2))
        if name == "note93_half":
            d.line([P(.5, .2), P(.5, .78)], fill=RD, width=lw * 3); d.text(P(.75, .82), "50%", font=f(.1), fill=RD, anchor="mm")
        if name == "note93_x":
            d.line([P(.1, .26), P(.9, .7)], fill=RD, width=lw * 5); d.line([P(.1, .7), P(.9, .26)], fill=RD, width=lw * 5)
        lab = "BIGLIETTO · RICOSTRUZIONE"
    elif name == "notes93":
        for j in range(5):
            o = j * .04
            _note(d, P, lw, .1 + o, .2 + o, .78 + o, .58 + o, f(.045), f(.14))
        lab = "BIGLIETTI · RICOSTRUZIONE"
    elif name in ("share93", "share93_q"):
        d.rectangle([P(.14, .12), P(.86, .86)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.18, .16), P(.82, .82)], outline=GD, width=lw * 2)
        d.text(P(.5, .26), "COMPAGNIE", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .35), "DES INDES", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .5), "AZIONE", font=f(.1), fill=RD, anchor="mm")
        d.text(P(.5, .63), "500 LIVRES", font=f(.06), fill=INK, anchor="mm")
        d.ellipse([P(.6, .66), P(.76, .8)], fill=RD, outline=INK)
        if name == "share93_q": d.text(P(.3, .72), "?", font=f(.16), fill=RD, anchor="mm")
        lab = "AZIONE · RICOSTRUZIONE"
    elif name in ("chart93", "crash93"):
        d.rectangle([P(.08, .1), P(.92, .82)], fill=(30, 34, 40, 255), outline=INK, width=lw)
        for gy in (.25, .4, .55, .7): d.line([P(.1, gy), P(.9, gy)], fill=(60, 64, 72, 255), width=lw)
        if name == "chart93":
            pts = [(.12, .76), (.3, .73), (.45, .66), (.58, .5), (.7, .3), (.86, .14)]
            d.text(P(.14, .68), "500", font=f(.06), fill=PAP, anchor="lm"); d.text(P(.62, .14), "10.000", font=f(.07), fill=GD, anchor="rm")
            lab = "1719 · SCHEMA"
        else:
            pts = [(.12, .76), (.28, .6), (.42, .16), (.55, .3), (.68, .55), (.8, .68), (.88, .74)]
            d.text(P(.42, .12), "PICCO", font=f(.06), fill=GD, anchor="mm"); d.text(P(.88, .66), "CROLLO", font=f(.06), fill=RD, anchor="rm")
            lab = "1719-1720 · SCHEMA"
        d.line([P(*p) for p in pts], fill=(RD if name == "crash93" else GD), width=lw * 4, joint="curve")
    elif name == "street93":
        d.polygon([P(.05, .1), P(.32, .3), P(.32, .9), P(.05, .95)], fill=STONE, outline=INK)
        d.polygon([P(.95, .1), P(.68, .3), P(.68, .9), P(.95, .95)], fill=STONE, outline=INK)
        for y in (.35, .5, .65):
            d.rectangle([P(.12, y), P(.2, y + .08)], fill=(80, 90, 110, 255), outline=INK)
            d.rectangle([P(.8, y), P(.88, y + .08)], fill=(80, 90, 110, 255), outline=INK)
        import random; r = random.Random(4)
        for j in range(26):
            x = .34 + r.random() * .32; y = .55 + r.random() * .32
            d.ellipse([P(x - .025, y - .03), P(x + .025, y + .02)], fill=SKIN, outline=INK)
            d.rectangle([P(x - .03, y + .02), P(x + .03, y + .08)], fill=[COAT, NAVY, GRN, BRN][j % 4], outline=INK)
        lab = "RUE QUINCAMPOIX · SCHEMA"
    elif name == "dice93":
        for (x, y, n) in ((.3, .45, 5), (.6, .55, 3)):
            d.rounded_rectangle([P(x - .14, y - .14), P(x + .14, y + .14)], radius=int(S * .03), fill=PAP, outline=INK, width=lw)
            pos = {5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)]}[n]
            for (a_, b_) in pos: d.ellipse([P(x + a_ * .07 - .022, y + b_ * .07 - .022), P(x + a_ * .07 + .022, y + b_ * .07 + .022)], fill=INK)
        d.rectangle([P(.66, .14), P(.86, .44)], fill=PAP, outline=INK, width=lw); d.text(P(.76, .29), "A", font=f(.12), fill=RD, anchor="mm")
        lab = "IL GIOCO · SCHEMA"
    elif name == "coins93":
        for j, (x, y) in enumerate([(.3, .7), (.5, .7), (.7, .7), (.4, .58), (.6, .58), (.5, .46)]):
            d.ellipse([P(x - .12, y - .07), P(x + .12, y + .07)], fill=GD, outline=INK, width=lw)
            d.ellipse([P(x - .08, y - .045), P(x + .08, y + .045)], outline=(170, 130, 40, 255), width=lw)
        lab = "ORO E ARGENTO"
    elif name in ("bank93", "bank93_closed"):
        d.polygon([P(.1, .32), P(.5, .1), P(.9, .32)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.12, .32), P(.88, .4)], fill=STONE, outline=INK, width=lw)
        d.text(P(.5, .36), "BANQUE", font=f(.06), fill=INK, anchor="mm")
        for x in (.2, .35, .5, .65, .8): d.rectangle([P(x - .035, .42), P(x + .035, .78)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.08, .78), P(.92, .86)], fill=STONE, outline=INK, width=lw)
        if name == "bank93_closed":
            d.rectangle([P(.25, .5), P(.75, .64)], fill=PAP, outline=INK); d.text(P(.5, .57), "CHIUSA", font=f(.08), fill=RD, anchor="mm")
        lab = "LA BANCA · SCHEMA"
    elif name == "book93":
        d.rectangle([P(.24, .12), P(.76, .86)], fill=(90, 60, 44, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .2), P(.7, .5)], fill=PAP, outline=INK)
        for j, t in enumerate(["MONEY", "AND TRADE", "CONSIDERED"]): d.text(P(.5, .26 + j * .08), t, font=f(.045), fill=INK, anchor="mm")
        d.text(P(.5, .7), "1705", font=f(.1), fill=GD, anchor="mm")
        lab = "IL LIBRO · RICOSTRUZIONE"
    elif name == "ship93":
        d.polygon([P(.12, .62), P(.88, .62), P(.76, .78), P(.24, .78)], fill=BRN, outline=INK, width=lw)
        for x, h in ((.35, .2), (.52, .12), (.68, .22)):
            d.line([P(x, .62), P(x, h)], fill=INK, width=lw * 2)
            d.polygon([P(x - .1, h + .06), P(x + .1, h + .06), P(x + .08, .56), P(x - .08, .56)], fill=PAP, outline=INK)
        d.rectangle([P(.52, .06), P(.62, .12)], fill=PAP, outline=INK)
        for j in range(4): d.arc([P(.05 + j * .23, .76), P(.28 + j * .23, .9)], 200, 340, fill=WATER, width=lw * 2)
        lab = "VERSO LA LOUISIANA"
    elif name == "swamp93":
        d.rectangle([P(.05, .6), P(.95, .9)], fill=WATER, outline=INK)
        for x in (.18, .45, .72):
            d.polygon([P(x - .1, .55), P(x, .4), P(x + .1, .55)], fill=BRN, outline=INK)
            d.rectangle([P(x - .08, .55), P(x + .08, .66)], fill=(150, 120, 80, 255), outline=INK)
        for x in (.1, .32, .6, .88):
            d.line([P(x, .62), P(x, .25)], fill=(70, 60, 40, 255), width=lw * 2)
            d.ellipse([P(x - .07, .18), P(x + .07, .32)], fill=GRN, outline=INK)
        lab = "NOUVELLE-ORLÉANS · SCHEMA"
    elif name == "edict93":
        d.rectangle([P(.2, .1), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "EDITTO", font=f(.08), fill=INK, anchor="mm")
        for j in range(7): d.line([P(.28, .32 + j * .06), P(.72, .32 + j * .06)], fill=GRY, width=lw)
        d.ellipse([P(.56, .68), P(.74, .86)], fill=RD, outline=INK)
        lab = "EDITTO · RICOSTRUZIONE"
    elif name == "mill93":
        d.rectangle([P(.06, .34), P(.94, .64)], fill=PAP, outline=GD, width=lw * 3)
        d.text(P(.5, .49), "MILLIONNAIRE", font=f(.095), fill=INK, anchor="mm")
        lab = "UNA PAROLA NUOVA"
    elif name in ("chest93", "chest93_empty"):
        d.rectangle([P(.16, .4), P(.84, .8)], fill=BRN, outline=INK, width=lw)
        d.rectangle([P(.16, .3), P(.84, .4)], fill=(90, 64, 44, 255), outline=INK, width=lw)
        d.rectangle([P(.46, .4), P(.54, .5)], fill=GD, outline=INK)
        d.text(P(.5, .64), ("VUOTE" if name == "chest93_empty" else "DEBITI"), font=f(.1), fill=RD, anchor="mm")
        lab = "LE CASSE DEL REGNO"
    elif name == "venice93":
        d.rectangle([P(.05, .78), P(.95, .92)], fill=WATER)
        d.rectangle([P(.22, .3), P(.78, .78)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.2, .3), P(.5, .1), P(.8, .3)], fill=STONE, outline=INK, width=lw)
        for x in (.3, .43, .57, .7): d.rectangle([P(x - .025, .38), P(x + .025, .7)], fill=PAP, outline=INK)
        d.rectangle([P(.45, .6), P(.55, .78)], fill=(80, 60, 44, 255), outline=INK, width=lw)
        lab = "VENEZIA · SAN MOISÈ · SCHEMA"
    elif name == "grave93":
        d.rectangle([P(.14, .3), P(.86, .78)], fill=STONE, outline=INK, width=lw)
        d.text(P(.5, .44), "JOHN LAW", font=f(.1), fill=INK, anchor="mm")
        d.text(P(.5, .6), "1671 · 1729", font=f(.08), fill=INK, anchor="mm")
        lab = "LA LAPIDE · SCHEMA"
    elif name == "scot93":
        d.rectangle([P(.12, .55), P(.88, .82)], fill=(70, 80, 90, 255), outline=INK)
        d.polygon([P(.3, .55), P(.36, .2), P(.42, .55)], fill=GRY, outline=INK)
        d.rectangle([P(.5, .32), P(.8, .55)], fill=STONE, outline=INK)
        for x in (.55, .65, .75): d.rectangle([P(x - .02, .26), P(x + .02, .32)], fill=STONE, outline=INK)
        lab = "EDIMBURGO · SCHEMA"
    elif name == "court93":
        d.rectangle([P(.15, .35), P(.85, .8)], fill=(110, 84, 60, 255), outline=INK, width=lw)
        d.text(P(.5, .5), "CONDANNATO", font=f(.08), fill=PAP, anchor="mm")
        d.text(P(.5, .64), "A MORTE · 1694", font=f(.07), fill=GD, anchor="mm")
        lab = "OLD BAILEY · SCHEMA"
    elif name == "tax93":
        d.rectangle([P(.18, .14), P(.82, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .24), "IMPOSTE", font=f(.08), fill=INK, anchor="mm")
        for j in range(5):
            d.line([P(.26, .36 + j * .08), P(.62, .36 + j * .08)], fill=GRY, width=lw)
            y = .36 + j * .08
            d.line([P(.7, y), P(.73, y + .025), P(.78, y - .03)], fill=GRN, width=lw * 2)
        lab = "LE TASSE · SCHEMA"
    elif name == "bubble93":
        d.ellipse([P(.18, .12), P(.82, .76)], fill=(180, 210, 230, 120), outline=(200, 230, 250, 255), width=lw * 2)
        d.ellipse([P(.3, .22), P(.42, .32)], fill=(255, 255, 255, 200))
        d.text(P(.5, .46), "BOLLA", font=f(.12), fill=PAP, anchor="mm")
        lab = "SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c93[k] = out
    return out


_prev_icon_93 = fx.icon
def _icon_93(name, size, color=None):
    if isinstance(name, str):
        m = spic93(name, size)
        if m is not None: return m
    return _prev_icon_93(name, size, color)
fx.icon = _icon_93
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_93
        except Exception: pass
