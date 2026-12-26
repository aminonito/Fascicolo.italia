# Elementi grafici del caso 088 (Thérèse Humbert e la cassaforte vuota, Parigi 1879-1903).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "087-dome"))
from g87 import *
import g87, fx, fi

WPL.update({"Aussonne": (1.32, 43.68), "Melun": (2.66, 48.54), "Dammarie-les-Lys": (2.64, 48.51), "Gers": (0.59, 43.65),
            "Seine-et-Marne": (2.95, 48.6), "Versailles": (2.13, 48.80), "Bordeaux": (-0.58, 44.84), "Irun": (-1.79, 43.34)})

_c88 = {}
SAFEG = (70, 82, 74, 255); SAFED = (46, 54, 50, 255); BRASS = (214, 176, 80, 255); WAX = (180, 30, 30, 255)
BRICK = (170, 74, 50, 255); NOTE = (226, 214, 180, 255); DRESS = (90, 40, 70, 255); TRAINC = (60, 80, 60, 255)

def _safe(d, P, lw, f, open_=False, seal=False):
    d.rectangle([P(.2, .14), P(.8, .86)], fill=SAFEG, outline=INK, width=lw)
    d.rectangle([P(.24, .18), P(.76, .82)], fill=SAFED, outline=INK, width=lw)
    for x in (.26, .74):
        d.rectangle([P(x - .03, .86), P(x + .03, .92)], fill=INK)
    if not open_:
        d.ellipse([P(.38, .36), P(.62, .6)], fill=STEEL, outline=INK, width=lw)
        for q in range(12):
            a = 2 * math.pi * q / 12
            d.line([P(.5 + .1 * math.cos(a), .48 + .1 * math.sin(a)), P(.5 + .118 * math.cos(a), .48 + .118 * math.sin(a))], fill=INK, width=lw)
        d.ellipse([P(.47, .45), P(.53, .51)], fill=INK)
        d.rectangle([P(.66, .44), P(.72, .56)], fill=BRASS, outline=INK, width=lw)
        if seal:
            d.line([P(.24, .7), P(.76, .7)], fill=(230, 220, 190, 255), width=lw * 2)
            d.ellipse([P(.42, .64), P(.58, .78)], fill=WAX, outline=INK, width=lw)
            d.text(P(.5, .71), "S", font=f(.07), fill=(250, 220, 200, 255), anchor="mm")
    else:
        d.rectangle([P(.27, .21), P(.73, .79)], fill=(30, 30, 30, 255))
        d.line([P(.27, .5), P(.73, .5)], fill=(90, 90, 90, 255), width=lw)
        d.polygon([P(.76, .18), P(.97, .1), P(.97, .9), P(.76, .82)], fill=SAFEG, outline=INK)

def spic88(name, size):
    k = (name, size)
    if k in _c88: return _c88[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    lab = None
    if name == "safe88":
        _safe(d, P, lw, f); lab = "LA CASSAFORTE · SCHEMA"
    elif name == "safe88_seal":
        _safe(d, P, lw, f, seal=True); lab = "SIGILLATA · SCHEMA"
    elif name == "safe88_open":
        _safe(d, P, lw, f, open_=True); lab = "VUOTA · SCHEMA"
    elif name == "safe88_brick":
        _safe(d, P, lw, f, open_=True)
        d.rectangle([P(.34, .6), P(.62, .74)], fill=BRICK, outline=INK, width=lw)
        d.ellipse([P(.4, .38), P(.5, .48)], fill=BRASS, outline=INK, width=lw)
        lab = "UNA VERSIONE: UN MATTONE E UNA MONETA"
    elif name == "safe88_q":
        _safe(d, P, lw, f)
        d.text(P(.5, .3), "?", font=f(.3), fill=GD, anchor="mm"); lab = "COSA C'È DENTRO?"
    elif name == "brick88":
        d.polygon([P(.14, .5), P(.66, .5), P(.86, .38), P(.34, .38)], fill=(200, 100, 70, 255), outline=INK)
        d.rectangle([P(.14, .5), P(.66, .72)], fill=BRICK, outline=INK, width=lw)
        d.polygon([P(.66, .5), P(.86, .38), P(.86, .6), P(.66, .72)], fill=(130, 55, 40, 255), outline=INK)
        lab = "UN MATTONE · SCHEMA"
    elif name == "coin88":
        d.ellipse([P(.22, .22), P(.78, .78)], fill=BRASS, outline=INK, width=lw * 2)
        d.ellipse([P(.3, .3), P(.7, .7)], outline=(150, 120, 50, 255), width=lw)
        d.text(P(.5, .5), "1", font=f(.2), fill=INK, anchor="mm"); lab = "UNA MONETA · SCHEMA"
    elif name in ("therese88", "therese88_q"):
        d.ellipse([P(.4, .14), P(.6, .34)], fill=SKIN, outline=INK, width=lw)
        d.ellipse([P(.36, .08), P(.64, .2)], fill=(60, 40, 30, 255), outline=INK, width=lw)
        d.polygon([P(.3, .08), P(.7, .08), P(.66, .02), P(.34, .02)], fill=(40, 30, 40, 255), outline=INK)
        d.polygon([P(.4, .36), P(.6, .36), P(.78, .9), P(.22, .9)], fill=DRESS, outline=INK)
        d.polygon([P(.44, .36), P(.56, .36), P(.5, .5)], fill=(240, 230, 220, 255), outline=INK)
        if name == "therese88_q": d.text(P(.82, .24), "?", font=f(.22), fill=GD, anchor="mm")
        lab = "THÉRÈSE · SAGOMA"
    elif name == "train88":
        d.rectangle([P(.06, .3), P(.94, .7)], fill=TRAINC, outline=INK, width=lw)
        for x in (.12, .34, .56, .78):
            d.rectangle([P(x, .36), P(x + .14, .5)], fill=(240, 220, 150, 255), outline=INK, width=lw)
        d.line([P(.45, .3), P(.45, .7)], fill=INK, width=lw)
        for x in (.2, .4, .6, .8):
            d.ellipse([P(x - .06, .64), P(x + .06, .76)], fill=BLK, outline=INK, width=lw)
        d.line([P(0, .77), P(1, .77)], fill=STEEL, width=lw * 2)
        lab = "IL TRENO · 1879 · SCHEMA"
    elif name in ("crawford88", "nephews88"):
        xs = [.5] if name == "crawford88" else [.32, .68]
        for x in xs:
            d.ellipse([P(x - .09, .2), P(x + .09, .38)], fill=(200, 200, 200, 120), outline=INK, width=lw)
            d.rectangle([P(x - .13, .1), P(x + .13, .14)], fill=INK); d.rectangle([P(x - .07, .02), P(x + .07, .12)], fill=INK)
            d.polygon([P(x - .14, .4), P(x + .14, .4), P(x + .17, .88), P(x - .17, .88)], fill=(70, 70, 80, 160), outline=INK)
            d.text(P(x, .28), "?", font=f(.12), fill=GD, anchor="mm")
        lab = "«ROBERT HENRY CRAWFORD»" if name == "crawford88" else "I «NIPOTI» CRAWFORD"
    elif name in ("will88", "will88_two"):
        n = 1 if name == "will88" else 2
        for j in range(n):
            ox = (.0 if n == 1 else -.14 + .28 * j)
            d.rectangle([P(.28 + ox, .12 + .04 * j), P(.72 + ox, .84 + .04 * j)], fill=NOTE, outline=INK, width=lw)
            d.text(P(.5 + ox, .2 + .04 * j), "TESTAMENTO", font=f(.05), fill=INK, anchor="mm")
            for q in range(7):
                d.line([P(.33 + ox, .3 + .07 * q + .04 * j), P(.67 + ox, .3 + .07 * q + .04 * j)], fill=(120, 110, 90, 255), width=lw)
            d.ellipse([P(.56 + ox, .7 + .04 * j), P(.68 + ox, .82 + .04 * j)], fill=WAX, outline=INK)
        lab = "IL TESTAMENTO · RICOSTRUZIONE" if n == 1 else "DUE TESTAMENTI · STESSO GIORNO"
    elif name == "rente88":
        d.rectangle([P(.12, .2), P(.88, .8)], fill=NOTE, outline=INK, width=lw)
        d.rectangle([P(.16, .24), P(.84, .76)], outline=(140, 110, 60, 255), width=lw)
        d.text(P(.5, .34), "RENDITA FRANCESE", font=f(.06), fill=INK, anchor="mm")
        d.text(P(.5, .52), "F", font=f(.16), fill=(140, 40, 30, 255), anchor="mm")
        d.text(P(.5, .68), "TITOLO DI STATO", font=f(.045, 400), fill=INK, anchor="mm")
        lab = "UN TITOLO DI STATO · SCHEMA"
    elif name == "chateau88":
        d.rectangle([P(.2, .4), P(.8, .82)], fill=(196, 90, 70, 255), outline=INK, width=lw)
        for x in (.12, .78):
            d.rectangle([P(x, .3), P(x + .12, .82)], fill=(180, 80, 62, 255), outline=INK, width=lw)
            d.polygon([P(x - .02, .3), P(x + .14, .3), P(x + .06, .14)], fill=(60, 70, 90, 255), outline=INK)
        d.polygon([P(.18, .4), P(.82, .4), P(.5, .22)], fill=(60, 70, 90, 255), outline=INK)
        for x in (.28, .42, .56, .68):
            d.rectangle([P(x, .5), P(x + .07, .62)], fill=(240, 220, 150, 255), outline=INK, width=lw)
        d.rectangle([P(.45, .68), P(.55, .82)], fill=(90, 60, 40, 255), outline=INK)
        d.rectangle([P(0, .82), P(1, .88)], fill=(80, 120, 60, 255))
        lab = "IL CASTELLO · SCHEMA"
    elif name == "hotel88":
        d.rectangle([P(.14, .22), P(.86, .84)], fill=(220, 206, 170, 255), outline=INK, width=lw)
        d.polygon([P(.1, .22), P(.9, .22), P(.82, .12), P(.18, .12)], fill=(70, 80, 100, 255), outline=INK)
        for r in range(3):
            for c in range(5):
                x = .2 + c * .13; y = .3 + r * .17
                d.rectangle([P(x, y), P(x + .07, y + .11)], fill=(90, 110, 140, 255), outline=INK)
        d.rectangle([P(.45, .74), P(.55, .84)], fill=(80, 50, 30, 255), outline=INK)
        lab = "AVENUE DE LA GRANDE-ARMÉE"
    elif name == "francs88":
        for j in range(3):
            o = .05 * j
            d.rectangle([P(.14 + o, .26 + o), P(.78 + o, .62 + o)], fill=(200, 180, 210, 255), outline=INK, width=lw)
            d.ellipse([P(.38 + o, .32 + o), P(.54 + o, .56 + o)], outline=INK, width=lw)
            d.text(P(.66 + o, .44 + o), "F", font=f(.1), fill=INK, anchor="mm")
        lab = "FRANCHI · SCHEMA"
    elif name == "lenders88":
        for j in range(5):
            x = .14 + .18 * j
            d.ellipse([P(x - .05, .36), P(x + .05, .46)], fill=SKIN, outline=INK, width=lw)
            d.rectangle([P(x - .065, .47), P(x + .065, .72)], fill=[(50, 50, 60, 255), (90, 60, 40, 255), (40, 60, 90, 255), (70, 70, 70, 255), (60, 40, 50, 255)][j], outline=INK, width=lw)
            d.rectangle([P(x - .05, .28), P(x + .05, .34)], fill=INK)
        d.text(P(.5, .14), "F F F", font=f(.09), fill=GD, anchor="mm")
        lab = "I CREDITORI · SAGOME"
    elif name == "song88":
        d.rectangle([P(.24, .1), P(.76, .9)], fill=NOTE, outline=INK, width=lw)
        d.text(P(.5, .18), "COMPLAINTE", font=f(.06), fill=INK, anchor="mm")
        for q in range(5):
            y = .3 + q * .05; d.line([P(.3, y), P(.7, y)], fill=INK, width=max(1, lw // 2))
        for (x, y) in [(.36, .32), (.46, .36), (.56, .3), (.64, .38)]:
            d.ellipse([P(x - .025, y - .018), P(x + .025, y + .018)], fill=INK)
        for q in range(5):
            d.line([P(.3, .6 + q * .05), P(.7, .6 + q * .05)], fill=(120, 110, 90, 255), width=lw)
        lab = "LE CANZONI DI STRADA · 1903"
    elif name == "matin88":
        d.rectangle([P(.14, .12), P(.86, .88)], fill=(236, 230, 214, 255), outline=INK, width=lw)
        d.text(P(.5, .22), "LE MATIN", font=f(.11), fill=INK, anchor="mm")
        d.line([P(.18, .32), P(.82, .32)], fill=INK, width=lw)
        d.text(P(.5, .42), "E SE CRAWFORD", font=f(.055), fill=(150, 30, 30, 255), anchor="mm")
        d.text(P(.5, .5), "NON ESISTESSE?", font=f(.055), fill=(150, 30, 30, 255), anchor="mm")
        for q in range(6):
            d.line([P(.2, .6 + .045 * q), P(.8, .6 + .045 * q)], fill=(120, 110, 90, 255), width=lw)
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "map_broadway88":
        d.rectangle([P(.1, .2), P(.9, .8)], fill=(230, 222, 200, 255), outline=INK, width=lw)
        d.text(P(.5, .36), "1302", font=f(.16), fill=INK, anchor="mm")
        d.text(P(.5, .56), "BROADWAY", font=f(.1), fill=INK, anchor="mm")
        d.text(P(.5, .7), "NEW YORK", font=f(.06, 400), fill=(100, 90, 70, 255), anchor="mm")
        lab = "L'INDIRIZZO DATO DA THÉRÈSE"
    elif name == "parl88":
        d.rectangle([P(.12, .4), P(.88, .8)], fill=(222, 214, 190, 255), outline=INK, width=lw)
        d.polygon([P(.08, .4), P(.92, .4), P(.5, .2)], fill=(200, 190, 166, 255), outline=INK)
        for x in (.2, .32, .44, .56, .68, .8):
            d.rectangle([P(x - .025, .44), P(x + .025, .78)], fill=(240, 234, 214, 255), outline=INK)
        d.line([P(.5, .2), P(.5, .06)], fill=INK, width=lw)
        for q, c in enumerate([(40, 70, 160, 255), (240, 240, 240, 255), (200, 40, 40, 255)]):
            d.rectangle([P(.5 + q * .05, .06), P(.55 + q * .05, .13)], fill=c, outline=INK)
        d.rectangle([P(.06, .8), P(.94, .86)], fill=(170, 160, 140, 255), outline=INK)
        lab = "IL PARLAMENTO · SCHEMA"
    elif name == "court88":
        d.rectangle([P(.14, .42), P(.86, .82)], fill=(214, 206, 186, 255), outline=INK, width=lw)
        d.polygon([P(.1, .42), P(.9, .42), P(.5, .22)], fill=(190, 180, 160, 255), outline=INK)
        for x in (.24, .38, .62, .76):
            d.rectangle([P(x - .03, .46), P(x + .03, .8)], fill=(236, 230, 210, 255), outline=INK)
        d.rectangle([P(.44, .58), P(.56, .82)], fill=(90, 60, 40, 255), outline=INK)
        d.text(P(.5, .34), "TRIBUNALE", font=f(.045), fill=INK, anchor="mm")
        lab = "IL TRIBUNALE · SCHEMA"
    elif name == "couple88":
        for x, col, hat in ((.38, (50, 50, 60, 255), True), (.62, DRESS, False)):
            d.ellipse([P(x - .07, .22), P(x + .07, .36)], fill=SKIN, outline=INK, width=lw)
            if hat: d.rectangle([P(x - .06, .14), P(x + .06, .23)], fill=INK)
            else: d.ellipse([P(x - .08, .16), P(x + .08, .26)], fill=(60, 40, 30, 255))
            d.polygon([P(x - .07, .38), P(x + .07, .38), P(x + .12 + (.04 if not hat else 0), .86), P(x - .12 - (.04 if not hat else 0), .86)], fill=col, outline=INK)
        lab = "IL MATRIMONIO · SAGOME"
    elif name == "tv88":
        d.rectangle([P(.16, .2), P(.84, .72)], fill=(60, 50, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.22, .26), P(.7, .66)], fill=(140, 170, 180, 255), outline=INK, width=lw)
        d.line([P(.4, .2), P(.3, .06)], fill=INK, width=lw); d.line([P(.6, .2), P(.7, .06)], fill=INK, width=lw)
        d.ellipse([P(.74, .34), P(.8, .4)], fill=GD); d.ellipse([P(.74, .48), P(.8, .54)], fill=GD)
        lab = "LA TELEVISIONE · SCHEMA"
    elif name == "film88":
        d.rectangle([P(.1, .3), P(.9, .7)], fill=(30, 30, 30, 255), outline=INK, width=lw)
        for x in range(9):
            d.rectangle([P(.13 + x * .085, .33), P(.17 + x * .085, .37)], fill=PAP)
            d.rectangle([P(.13 + x * .085, .63), P(.17 + x * .085, .67)], fill=PAP)
        d.rectangle([P(.3, .4), P(.7, .6)], fill=(90, 110, 140, 255))
        d.text(P(.5, .5), "1983", font=f(.07), fill=WHT, anchor="mm")
        lab = "IL FILM · SCHEMA"
    elif name == "desk88":
        d.rectangle([P(.1, .5), P(.9, .58)], fill=(120, 80, 50, 255), outline=INK, width=lw)
        for x in (.14, .8): d.rectangle([P(x, .58), P(x + .06, .86)], fill=(100, 66, 40, 255), outline=INK)
        d.rectangle([P(.3, .4), P(.55, .5)], fill=NOTE, outline=INK)
        d.line([P(.6, .48), P(.72, .36)], fill=INK, width=lw * 2)
        lab = "LO STUDIO DEL MINISTRO · SCHEMA"
    elif name == "suitcase88":
        d.rectangle([P(.16, .34), P(.84, .8)], fill=(120, 80, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.4, .24), P(.6, .34)], outline=INK, width=lw * 2)
        for x in (.3, .7): d.rectangle([P(x - .03, .34), P(x + .03, .8)], fill=(80, 50, 30, 255))
        lab = "LA FUGA · SCHEMA"
    elif name == "book88":
        d.rectangle([P(.26, .14), P(.74, .86)], fill=(110, 40, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .14), P(.34, .86)], fill=(80, 30, 30, 255))
        d.rectangle([P(.4, .3), P(.68, .44)], outline=GD, width=lw)
        lab = "UN LIBRO · SCHEMA"
    elif name == "yacht88":
        d.polygon([P(.1, .6), P(.9, .6), P(.78, .74), P(.22, .74)], fill=(240, 240, 236, 255), outline=INK)
        d.rectangle([P(.34, .5), P(.6, .6)], fill=(230, 226, 214, 255), outline=INK)
        d.line([P(.5, .5), P(.5, .14)], fill=INK, width=lw)
        d.polygon([P(.52, .16), P(.52, .48), P(.76, .48)], fill=(240, 234, 214, 255), outline=INK)
        d.rectangle([P(0, .74), P(1, .8)], fill=(50, 80, 120, 255))
        lab = "LO YACHT · SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .96), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c88[k] = out
    return out

_prev_icon_88 = fx.icon
def _icon_88(name, size, color=None):
    if isinstance(name, str):
        m = spic88(name, size)
        if m is not None: return m
    return _prev_icon_88(name, size, color)
fx.icon = _icon_88
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_88
        except Exception: pass
