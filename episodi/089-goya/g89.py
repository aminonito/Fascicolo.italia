# Elementi grafici del caso 089 (il Goya della National Gallery e Kempton Bunton, Londra 1961-1969).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessuna riproduzione del dipinto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "088-humbert"))
from g88 import *
import g88, fx, fi

WPL.update({"Londra": (-0.13, 51.51), "Newcastle": (-1.61, 54.98), "Birmingham": (-1.90, 52.48), "Leeds": (-1.55, 53.80), "Durham": (-1.57, 54.78),
            "Madrid": (-3.70, 40.42), "Salamanca": (-5.66, 40.97), "New York": (-74.0, 40.71), "Parigi": (2.35, 48.86), "Venezia": (12.33, 45.44)})

_c89 = {}
GILT = (196, 150, 70, 255); GILTD = (140, 100, 44, 255); CANV = (54, 44, 36, 255); REDC = (170, 40, 36, 255)
TVW = (110, 74, 44, 255); SCR = (150, 170, 160, 255); CARD = (186, 150, 100, 255)

def _frame(d, P, lw, empty=False, bust=True):
    d.rectangle([P(.18, .06), P(.82, .9)], fill=GILT, outline=INK, width=lw)
    d.rectangle([P(.24, .12), P(.76, .84)], fill=GILTD, outline=INK, width=lw)
    for (x, y) in ((.21, .09), (.79, .09), (.21, .87), (.79, .87)):
        d.ellipse([P(x - .03, y - .03), P(x + .03, y + .03)], fill=(230, 196, 110, 255))
    if empty:
        d.rectangle([P(.27, .15), P(.73, .81)], fill=(30, 30, 32, 255))
        return
    d.rectangle([P(.27, .15), P(.73, .81)], fill=CANV)
    if bust:
        # busto generico: sagoma senza volto, giubba rossa, decorazioni come semplici dischi (schema, non il dipinto)
        d.ellipse([P(.42, .26), P(.58, .46)], fill=(120, 100, 84, 255), outline=INK, width=lw)
        d.polygon([P(.32, .81), P(.36, .54), P(.5, .48), P(.64, .54), P(.68, .81)], fill=REDC, outline=INK)
        for q, (x, y) in enumerate(((.44, .6), (.5, .62), (.56, .6))):
            d.ellipse([P(x - .022, y - .022), P(x + .022, y + .022)], fill=(220, 190, 90, 255), outline=INK)
        d.line([P(.4, .52), P(.6, .7)], fill=(60, 80, 140, 255), width=lw * 3)

def spic89(name, size):
    k = (name, size)
    if k in _c89: return _c89[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    lab = None
    if name == "goya89":
        _frame(d, P, lw); lab = "IL RITRATTO · SCHEMA, NON IL DIPINTO"
    elif name == "goya89_bare":
        d.rectangle([P(.27, .15), P(.73, .81)], fill=CANV, outline=INK, width=lw)
        d.ellipse([P(.42, .26), P(.58, .46)], fill=(120, 100, 84, 255), outline=INK, width=lw)
        d.polygon([P(.32, .81), P(.36, .54), P(.5, .48), P(.64, .54), P(.68, .81)], fill=REDC, outline=INK)
        lab = "SENZA CORNICE · SCHEMA"
    elif name == "frame89":
        _frame(d, P, lw, empty=True); lab = "LA CORNICE · SCHEMA"
    elif name == "frame89_q":
        _frame(d, P, lw, empty=True); d.text(P(.5, .48), "?", font=f(.3), fill=GD, anchor="mm"); lab = "LA CORNICE: MAI RITROVATA"
    elif name == "ng89":
        d.rectangle([P(.04, .5), P(.96, .88)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.polygon([P(.3, .5), P(.5, .3), P(.7, .5)], fill=(214, 204, 184, 255), outline=INK)
        for q in range(6): d.rectangle([P(.33 + q * .066, .52), P(.36 + q * .066, .86)], fill=(232, 224, 206, 255), outline=INK)
        d.ellipse([P(.44, .12), P(.56, .3)], fill=(170, 176, 170, 255), outline=INK, width=lw)
        d.rectangle([P(.42, .26), P(.58, .32)], fill=(200, 190, 170, 255), outline=INK)
        for x in (.1, .2, .8, .9): d.rectangle([P(x - .03, .6), P(x + .03, .76)], fill=(60, 60, 70, 255))
        d.rectangle([P(0, .88), P(1, .92)], fill=(120, 116, 110, 255))
        lab = "NATIONAL GALLERY · SCHEMA"
    elif name in ("tv89", "tv89_x"):
        d.rounded_rectangle([P(.12, .2), P(.88, .78)], S // 30, fill=TVW, outline=INK, width=lw)
        d.rounded_rectangle([P(.18, .26), P(.66, .72)], S // 20, fill=SCR, outline=INK, width=lw)
        for y in (.34, .46, .58): d.line([P(.22, y), P(.62, y)], fill=(190, 210, 200, 255), width=lw)
        d.ellipse([P(.72, .32), P(.82, .42)], fill=(200, 180, 120, 255), outline=INK); d.ellipse([P(.72, .5), P(.82, .6)], fill=(200, 180, 120, 255), outline=INK)
        d.line([P(.4, .2), P(.3, .04)], fill=INK, width=lw); d.line([P(.5, .2), P(.62, .04)], fill=INK, width=lw)
        d.rectangle([P(.2, .78), P(.26, .86)], fill=INK); d.rectangle([P(.74, .78), P(.8, .86)], fill=INK)
        if name == "tv89_x":
            d.line([P(.1, .1), P(.9, .9)], fill=RD, width=lw * 5)
        lab = "LA TELEVISIONE · SCHEMA" if name == "tv89" else "NIENTE CANONE PER I PENSIONATI"
    elif name == "lic89":
        d.rectangle([P(.2, .1), P(.8, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "LICENZA TV", font=f(.06), fill=INK, anchor="mm")
        for q in range(6): d.line([P(.26, .32 + .07 * q), P(.74, .32 + .07 * q)], fill=(120, 110, 90, 255), width=lw)
        d.ellipse([P(.56, .7), P(.74, .86)], outline=RD, width=lw * 2); d.text(P(.65, .78), "£", font=f(.07), fill=RD, anchor="mm")
        lab = "IL CANONE · RICOSTRUZIONE"
    elif name == "bunton89" or name == "bunton89_q":
        d.ellipse([P(.38, .12), P(.62, .36)], fill=(160, 150, 140, 200), outline=INK, width=lw)
        d.chord([P(.34, .08), P(.66, .26)], 180, 360, fill=(70, 66, 60, 255), outline=INK)
        d.rectangle([P(.3, .16), P(.7, .2)], fill=(70, 66, 60, 255))
        d.polygon([P(.26, .9), P(.3, .44), P(.5, .38), P(.7, .44), P(.76, .9)], fill=(80, 84, 96, 255), outline=INK)
        d.polygon([P(.46, .4), P(.54, .4), P(.5, .58)], fill=(200, 196, 186, 255))
        if name == "bunton89_q": d.text(P(.84, .2), "?", font=f(.2), fill=GD, anchor="mm")
        lab = "KEMPTON BUNTON · SAGOMA"
    elif name == "son89":
        d.ellipse([P(.4, .14), P(.6, .34)], fill=(160, 150, 140, 200), outline=INK, width=lw)
        d.polygon([P(.32, .9), P(.36, .42), P(.5, .36), P(.64, .42), P(.68, .9)], fill=(60, 70, 60, 255), outline=INK)
        d.text(P(.82, .2), "?", font=f(.2), fill=GD, anchor="mm")
        lab = "IL FIGLIO · SAGOMA"
    elif name == "tube89":
        d.polygon([P(.14, .62), P(.76, .18), P(.86, .32), P(.24, .76)], fill=CARD, outline=INK)
        d.ellipse([P(.72, .15), P(.9, .35)], fill=(150, 116, 70, 255), outline=INK, width=lw)
        d.ellipse([P(.12, .6), P(.28, .78)], fill=(170, 136, 90, 255), outline=INK, width=lw)
        lab = "INCARTATO CON CURA · SCHEMA"
    elif name == "luggage89":
        d.rectangle([P(.06, .14), P(.94, .86)], fill=(90, 70, 50, 255), outline=INK, width=lw)
        for r in range(2):
            for c in range(3):
                d.rectangle([P(.1 + c * .28, .18 + r * .34), P(.34 + c * .28, .48 + r * .34)], fill=(130, 100, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.66, .26), P(.86, .44)], fill=CARD, outline=INK)
        d.rectangle([P(0, .86), P(1, .9)], fill=STEEL)
        lab = "DEPOSITO BAGAGLI · BIRMINGHAM NEW STREET"
    elif name == "ticket89":
        d.rectangle([P(.22, .2), P(.78, .8)], fill=(214, 196, 150, 255), outline=INK, width=lw)
        d.text(P(.5, .3), "LEFT LUGGAGE", font=f(.055), fill=INK, anchor="mm")
        d.text(P(.5, .46), "SCONTRINO", font=f(.08), fill=RD, anchor="mm")
        for q in range(3): d.line([P(.28, .58 + .07 * q), P(.72, .58 + .07 * q)], fill=(120, 110, 90, 255), width=lw)
        d.ellipse([P(.46, .72), P(.54, .78)], fill=(40, 30, 20, 255))
        lab = "LO SCONTRINO · RICOSTRUZIONE"
    elif name == "window89":
        d.rectangle([P(.2, .1), P(.8, .9)], fill=(170, 160, 146, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .2), P(.7, .7)], fill=(40, 52, 70, 255), outline=INK, width=lw)
        d.line([P(.5, .2), P(.5, .7)], fill=INK, width=lw); d.line([P(.3, .45), P(.7, .45)], fill=INK, width=lw)
        d.polygon([P(.3, .2), P(.5, .14), P(.5, .64), P(.3, .7)], fill=(120, 140, 160, 200), outline=INK)
        lab = "LA FINESTRA DEL BAGNO · SCHEMA"
    elif name == "ladder89":
        d.line([P(.34, .96), P(.5, .06)], fill=WOOD if 'WOOD' in globals() else (120, 84, 52, 255), width=lw * 4)
        d.line([P(.6, .96), P(.76, .06)], fill=(120, 84, 52, 255), width=lw * 4)
        for q in range(8):
            y = .14 + q * .11; x0 = .5 - (.16 * (y - .06) / .9); x1 = .76 - (.16 * (y - .06) / .9)
            d.line([P(x0, y), P(x1, y)], fill=(150, 110, 70, 255), width=lw * 3)
        lab = "UNA SCALA DA MURATORE · SCHEMA"
    elif name == "letter89":
        d.rectangle([P(.2, .1), P(.8, .9)], fill=PAP, outline=INK, width=lw)
        for q, t in enumerate(["IL DUCA", "È SALVO", "£ 140.000", "IN BENEFICENZA"]):
            d.text(P(.5, .24 + .14 * q), t, font=f(.07), fill=(INK if q != 2 else RD), anchor="mm")
        lab = "LETTERA ANONIMA · RICOSTRUZIONE"
    elif name == "pension89":
        d.rectangle([P(.14, .24), P(.86, .76)], fill=(150, 170, 140, 255), outline=INK, width=lw)
        d.text(P(.5, .5), "£ 8", font=f(.2), fill=INK, anchor="mm")
        lab = "LA SETTIMANA DI BUNTON · 1961"
    elif name == "drno89":
        d.rectangle([P(.06, .22), P(.94, .78)], fill=(30, 30, 34, 255), outline=INK, width=lw)
        for x in [.1 + .1 * q for q in range(9)]:
            d.rectangle([P(x, .26), P(x + .05, .32)], fill=(200, 200, 200, 255)); d.rectangle([P(x, .68), P(x + .05, .74)], fill=(200, 200, 200, 255))
        d.rectangle([P(.34, .36), P(.66, .64)], fill=GILT, outline=INK); d.rectangle([P(.38, .4), P(.62, .6)], fill=CANV)
        lab = "CINEMA 1962 · UNA COPIA SUL SET"
    elif name == "jury89":
        for r in range(2):
            for c in range(6):
                x = .12 + c * .15; y = .3 + r * .3
                d.ellipse([P(x - .04, y - .06), P(x + .04, y + .02)], fill=(140, 130, 120, 255), outline=INK)
                d.rectangle([P(x - .06, y + .02), P(x + .06, y + .16)], fill=(70, 70, 80, 255), outline=INK)
        d.rectangle([P(.04, .8), P(.96, .9)], fill=(110, 72, 40, 255))
        lab = "LA GIURIA: 12 CITTADINI · SCHEMA"
    elif name == "law89":
        d.rectangle([P(.2, .08), P(.8, .92)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .18), "THEFT ACT", font=f(.07), fill=INK, anchor="mm"); d.text(P(.5, .3), "1968", font=f(.1), fill=RD, anchor="mm")
        d.text(P(.5, .44), "SEZIONE 11", font=f(.07), fill=INK, anchor="mm")
        for q in range(4): d.line([P(.28, .56 + .08 * q), P(.72, .56 + .08 * q)], fill=(120, 110, 90, 255), width=lw)
        lab = "LA NUOVA LEGGE · RICOSTRUZIONE"
    elif name == "bus89":
        d.rounded_rectangle([P(.06, .26), P(.94, .74)], S // 30, fill=(170, 40, 36, 255), outline=INK, width=lw)
        for x in (.12, .3, .48, .66): d.rectangle([P(x, .34), P(x + .14, .48)], fill=(220, 230, 230, 255), outline=INK)
        d.rectangle([P(.8, .34), P(.9, .64)], fill=(220, 230, 230, 255), outline=INK)
        for x in (.24, .76): d.ellipse([P(x - .07, .66), P(x + .07, .8)], fill=BLK, outline=INK)
        lab = "AUTISTA · SCHEMA"
    elif name == "auction89":
        d.rectangle([P(.3, .5), P(.7, .9)], fill=(110, 72, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.22, .42), P(.78, .5)], fill=(140, 96, 56, 255), outline=INK)
        d.rectangle([P(.56, .12), P(.86, .26)], fill=(130, 84, 44, 255), outline=INK); d.line([P(.7, .26), P(.6, .42)], fill=(150, 100, 56, 255), width=lw * 4)
        d.text(P(.34, .26), "£", font=f(.2), fill=GD, anchor="mm")
        lab = "L'ASTA · GIUGNO 1961"
    elif name == "mirror89":
        d.rectangle([P(.12, .1), P(.88, .9)], fill=(226, 214, 186, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .1), P(.88, .26)], fill=RD)
        d.text(P(.5, .18), "QUOTIDIANO", font=f(.07), fill=(250, 240, 230, 255), anchor="mm")
        d.text(P(.5, .4), "IL DUCA", font=f(.1), fill=INK, anchor="mm")
        for q in range(4): d.line([P(.2, .56 + .08 * q), P(.8 if q % 2 else .6, .56 + .08 * q)], fill=(110, 100, 90, 255), width=lw)
        lab = "UN QUOTIDIANO POPOLARE · RICOSTRUZIONE"
    elif name == "wardrobe89":
        d.rectangle([P(.2, .06), P(.8, .94)], fill=(120, 84, 52, 255), outline=INK, width=lw)
        d.line([P(.5, .06), P(.5, .94)], fill=INK, width=lw)
        d.ellipse([P(.44, .46), P(.48, .5)], fill=GD); d.ellipse([P(.52, .46), P(.56, .5)], fill=GD)
        lab = "UN ARMADIO IN CAMERA · SCHEMA"
    elif name == "ir89":
        d.rectangle([P(.06, .3), P(.16, .7)], fill=(70, 70, 76, 255), outline=INK, width=lw)
        d.rectangle([P(.84, .3), P(.94, .7)], fill=(70, 70, 76, 255), outline=INK, width=lw)
        for y in (.4, .5, .6): d.line([P(.16, y), P(.84, y)], fill=(220, 50, 40, 200), width=lw * 2)
        d.ellipse([P(.09, .44), P(.13, .48)], fill=(230, 60, 50, 255))
        lab = "ALLARME A INFRAROSSI · SCHEMA"
    elif name == "film89":
        d.rectangle([P(.1, .4), P(.9, .86)], fill=(40, 40, 44, 255), outline=INK, width=lw)
        d.polygon([P(.1, .4), P(.9, .4), P(.86, .2), P(.06, .2)], fill=(230, 230, 230, 255), outline=INK)
        for q in range(4): d.polygon([P(.12 + q * .2, .2), P(.22 + q * .2, .2), P(.26 + q * .2, .4), P(.16 + q * .2, .4)], fill=(30, 30, 30, 255))
        d.text(P(.5, .63), "CINEMA", font=f(.1), fill=(230, 230, 230, 255), anchor="mm")
        lab = "IL FILM · SCHEMA"
    elif name == "pub89":
        d.polygon([P(.34, .2), P(.66, .2), P(.62, .86), P(.38, .86)], fill=(200, 140, 50, 255), outline=INK)
        d.rectangle([P(.34, .14), P(.66, .26)], fill=(245, 240, 225, 255), outline=INK)
        lab = "UNA BIRRA AL PUB · SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .033)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c89[k] = out
    return out

_prev_icon_89 = fx.icon
def _icon_89(name, size, color=None):
    if isinstance(name, str):
        m = spic89(name, size)
        if m is not None: return m
    return _prev_icon_89(name, size, color)
fx.icon = _icon_89
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_89
        except Exception: pass
