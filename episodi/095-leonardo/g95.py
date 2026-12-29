# Elementi grafici del caso 095 (la Madonna dei fusi di Leonardo rubata a Drumlanrig, 27/8/2003 - Glasgow 4/10/2007).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessuna riproduzione del dipinto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("094-leprince", "093-law", "092-bakerstreet", "091-tiara", "090-edalji", "089-goya", "088-humbert", "087-dome", "086-codice", "085-demara",
           "084-christie", "083-gand", "082-madoff", "081-corona", "080-diari", "079-hatton", "078-gardner", "077-barings", "076-beck", "075-alcatraz",
           "074-poyais", "073-urlo", "072-tichborne", "071-db-cooper", "070-oro-troia", "069-alves-reis", "068-treno-postale", "049-donazione", "048-rimet",
           "055-cavalli", "064-tavola-doria", "065-mary-celeste", "042-cupido"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g94 import *
import g94, fx, fi

WPL.update({"Drumlanrig": (-3.82, 55.27), "Thornhill": (-3.77, 55.24), "Carronbridge": (-3.79, 55.28), "Glasgow": (-4.25, 55.86), "Edimburgo": (-3.19, 55.95),
            "Dumfries": (-3.61, 55.07), "Firenze": (11.25, 43.77), "Mantova": (10.79, 45.16), "Milano": (9.19, 45.46), "Blois": (1.33, 47.59),
            "Parigi": (2.35, 48.86), "Londra": (-0.13, 51.51), "New York": (-74.0, 40.71), "Amboise": (0.98, 47.41)})

_c95 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
NAVY = (36, 44, 78, 255); SKIN = (214, 178, 150, 255); COAT = (52, 50, 56, 255); BLUE = (52, 84, 150, 255); RDR = (160, 50, 50, 255)
DARK = (34, 36, 42, 255); STONE = (196, 120, 104, 255); STONE2 = (170, 98, 86, 255); BRN = (110, 80, 56, 255); WOOD = (150, 104, 62, 255)
GILT = (196, 160, 70, 255); SKY = (120, 150, 170, 255); GRASS = (70, 110, 70, 255)


def _person(d, P, lw, x, y, s, coat=COAT, hair=(70, 54, 40, 255), dress=False, beard=False, cap=False, q=False, f=None):
    if dress:
        d.polygon([P(x - .2 * s, y + .98 * s), P(x - .08 * s, y + .4 * s), P(x + .08 * s, y + .4 * s), P(x + .2 * s, y + .98 * s)], fill=coat, outline=INK)
    else:
        d.polygon([P(x - .15 * s, y + .98 * s), P(x - .13 * s, y + .4 * s), P(x + .13 * s, y + .4 * s), P(x + .15 * s, y + .98 * s)], fill=coat, outline=INK)
        d.line([P(x, y + .5 * s), P(x, y + .98 * s)], fill=INK, width=lw)
    d.ellipse([P(x - .085 * s, y + .14 * s), P(x + .085 * s, y + .38 * s)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(x - .09 * s, y + .12 * s), P(x + .09 * s, y + .3 * s)], 180, 360, fill=hair, outline=INK)
    if beard:
        d.polygon([P(x - .08 * s, y + .3 * s), P(x + .08 * s, y + .3 * s), P(x + .05 * s, y + .5 * s), P(x, y + .58 * s), P(x - .05 * s, y + .5 * s)], fill=(210, 206, 196, 255), outline=INK)
    if cap:
        d.rectangle([P(x - .1 * s, y + .1 * s), P(x + .1 * s, y + .17 * s)], fill=coat, outline=INK, width=lw)
    if q and f is not None:
        d.text(P(x + .2 * s, y + .14 * s), "?", font=f, fill=RD, anchor="mm")


def _madonna(d, P, lw, x0, y0, x1, y1, gilt=True):
    """quadro stilizzato: figura seduta in rosso e blu, bambino, la croce dell'aspo, paesaggio. Schema, non riproduzione."""
    if gilt:
        d.rectangle([P(x0 - .04, y0 - .04), P(x1 + .04, y1 + .04)], fill=GILT, outline=INK, width=lw)
    d.rectangle([P(x0, y0), P(x1, y1)], fill=SKY, outline=INK, width=lw)
    w, h = x1 - x0, y1 - y0
    d.polygon([P(x0, y0 + h * .55), P(x0 + w * .3, y0 + h * .42), P(x0 + w * .6, y0 + h * .5), P(x1, y0 + h * .4), P(x1, y1), P(x0, y1)], fill=(110, 130, 120, 255))
    d.polygon([P(x0, y0 + h * .8), P(x1, y0 + h * .75), P(x1, y1), P(x0, y1)], fill=(96, 84, 60, 255))
    cx = x0 + w * .45
    d.polygon([P(cx - w * .28, y1 - h * .04), P(cx - w * .12, y0 + h * .42), P(cx + w * .14, y0 + h * .42), P(cx + w * .3, y1 - h * .04)], fill=BLUE, outline=INK)
    d.polygon([P(cx - w * .12, y0 + h * .42), P(cx + w * .1, y0 + h * .42), P(cx + w * .06, y0 + h * .64), P(cx - w * .1, y0 + h * .64)], fill=RDR, outline=INK)
    d.ellipse([P(cx - w * .08, y0 + h * .22), P(cx + w * .08, y0 + h * .42)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(cx - w * .1, y0 + h * .2), P(cx + w * .1, y0 + h * .36)], 180, 360, fill=(90, 70, 50, 255), outline=INK)
    bx = cx + w * .2
    d.ellipse([P(bx - w * .06, y0 + h * .5), P(bx + w * .06, y0 + h * .62)], fill=SKIN, outline=INK, width=lw)
    d.ellipse([P(bx - w * .08, y0 + h * .6), P(bx + w * .08, y0 + h * .8)], fill=SKIN, outline=INK, width=lw)
    ax = bx + w * .08
    d.line([P(ax, y0 + h * .2), P(ax, y0 + h * .72)], fill=BRN, width=lw * 2)
    d.line([P(ax - w * .08, y0 + h * .3), P(ax + w * .08, y0 + h * .3)], fill=BRN, width=lw * 2)


def spic95(name, size):
    k = (name, size)
    if k in _c95: return _c95[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name in ("madonna95", "madonna95_q"):
        _madonna(d, P, lw, .2, .1, .8, .86)
        if name == "madonna95_q": d.text(P(.86, .16), "?", font=f(.3), fill=RD, anchor="mm")
        lab = "IL QUADRO · SCHEMA, NON RIPRODUZIONE"
    elif name == "madonna95_two":
        _madonna(d, P, lw, .06, .2, .44, .72); _madonna(d, P, lw, .56, .2, .94, .72)
        d.text(P(.25, .84), "BUCCLEUCH", font=f(.06), fill=PAP, anchor="mm"); d.text(P(.75, .84), "LANSDOWNE", font=f(.06), fill=PAP, anchor="mm")
        lab = "DUE VERSIONI · SCHEMA"
    elif name == "yarn95":
        d.line([P(.5, .06), P(.5, .94)], fill=WOOD, width=lw * 5)
        d.line([P(.22, .3), P(.78, .3)], fill=WOOD, width=lw * 5)
        for x in (.22, .78): d.ellipse([P(x - .03, .27), P(x + .03, .33)], fill=BRN, outline=INK)
        d.ellipse([P(.42, .7), P(.58, .9)], fill=(230, 220, 200, 255), outline=INK, width=lw)
        lab = "L'ASPO PER IL FILO · SCHEMA"
    elif name in ("drum95", "drum95_night"):
        night = name.endswith("night")
        if night: d.rectangle([P(0, 0), P(1, .9)], fill=(24, 28, 44, 255))
        d.rectangle([P(.04, .82), P(.96, .9)], fill=GRASS)
        d.rectangle([P(.18, .4), P(.82, .82)], fill=STONE, outline=INK, width=lw)
        for x in (.08, .74):
            d.rectangle([P(x, .3), P(x + .18, .82)], fill=STONE2, outline=INK, width=lw)
            d.polygon([P(x - .01, .3), P(x + .09, .16), P(x + .19, .3)], fill=(90, 96, 110, 255), outline=INK)
        d.rectangle([P(.42, .28), P(.58, .4)], fill=STONE2, outline=INK, width=lw)
        d.polygon([P(.41, .28), P(.5, .18), P(.59, .28)], fill=(90, 96, 110, 255), outline=INK)
        for x in (.24, .34, .6, .7):
            for y in (.48, .62): d.rectangle([P(x, y), P(x + .06, y + .08)], fill=((230, 200, 110, 255) if night else (60, 70, 90, 255)), outline=INK)
        d.polygon([P(.4, .82), P(.6, .82), P(.66, .9), P(.34, .9)], fill=(180, 170, 150, 255), outline=INK)
        d.rectangle([P(.45, .66), P(.55, .82)], fill=BRN, outline=INK)
        lab = "DRUMLANRIG CASTLE · SCHEMA"
    elif name == "stair95":
        d.rectangle([P(.06, .1), P(.94, .9)], fill=(90, 60, 50, 255), outline=INK, width=lw)
        for j in range(7):
            d.rectangle([P(.12 + j * .08, .82 - j * .08), P(.94, .9 - j * .08)], fill=(150, 110, 80, 255), outline=INK)
        d.rectangle([P(.16, .2), P(.36, .42)], fill=GILT, outline=INK, width=lw)
        d.rectangle([P(.19, .23), P(.33, .39)], fill=SKY)
        d.rectangle([P(.56, .16), P(.84, .4)], fill=GILT, outline=INK, width=lw)
        d.rectangle([P(.59, .19), P(.81, .37)], fill=(70, 60, 50, 255))
        lab = "LA SCALINATA DEI QUADRI · SCHEMA"
    elif name in ("guide95",):
        _person(d, P, lw, .5, .05, .9, coat=(40, 90, 80, 255), dress=True, hair=(150, 110, 60, 255))
        d.rectangle([P(.6, .42), P(.72, .48)], fill=PAP, outline=INK)
        lab = "LA GUIDA · SAGOMA"
    elif name in ("tourist95", "tourist95_q"):
        _person(d, P, lw, .32, .1, .8, coat=(110, 100, 80, 255), cap=True); _person(d, P, lw, .68, .1, .8, coat=(80, 90, 110, 255))
        if name == "tourist95_q": d.text(P(.5, .12), "?", font=f(.3), fill=RD, anchor="mm")
        lab = "2 FINTI TURISTI · SAGOME"
    elif name in ("leo95",):
        _person(d, P, lw, .5, .04, .92, coat=(120, 60, 50, 255), beard=True, hair=(200, 196, 186, 255))
        lab = "LEONARDO · SAGOMA"
    elif name == "isabella95":
        _person(d, P, lw, .5, .05, .9, coat=(70, 40, 80, 255), dress=True, hair=(170, 120, 60, 255))
        lab = "ISABELLA D'ESTE · SAGOMA"
    elif name == "friar95":
        _person(d, P, lw, .5, .05, .9, coat=(120, 90, 60, 255), hair=(120, 90, 60, 255))
        d.line([P(.44, .58), P(.56, .58)], fill=PAP, width=lw * 2)
        lab = "IL FRATE · SAGOMA"
    elif name == "duke95":
        _person(d, P, lw, .5, .05, .9, coat=(60, 80, 60, 255), hair=(200, 196, 186, 255))
        d.rectangle([P(.42, .9), P(.58, .98)], fill=GRY)
        lab = "IL DUCA · SAGOMA"
    elif name in ("golf95", "golf95_wood"):
        if name == "golf95_wood":
            for x in (.1, .24, .78, .9):
                d.polygon([P(x - .08, .62), P(x, .2), P(x + .08, .62)], fill=(40, 80, 50, 255), outline=INK)
        d.rectangle([P(.14, .5), P(.86, .7)], fill=(236, 236, 232, 255), outline=INK, width=lw)
        d.polygon([P(.24, .5), P(.32, .34), P(.66, .34), P(.76, .5)], fill=(236, 236, 232, 255), outline=INK)
        d.polygon([P(.3, .49), P(.35, .37), P(.48, .37), P(.48, .49)], fill=(120, 150, 170, 255), outline=INK)
        d.polygon([P(.52, .49), P(.52, .37), P(.64, .37), P(.7, .49)], fill=(120, 150, 170, 255), outline=INK)
        for x in (.28, .72): d.ellipse([P(x - .08, .62), P(x + .08, .78)], fill=DARK, outline=INK, width=lw)
        lab = "AUTO BIANCA · SCHEMA" if name == "golf95" else "L'AUTO NEL BOSCO · SCHEMA"
    elif name in ("office95", "office95_raid"):
        d.rectangle([P(.1, .14), P(.9, .86)], fill=(170, 160, 150, 255), outline=INK, width=lw)
        for x in (.18, .4, .62):
            for y in (.22, .42): d.rectangle([P(x, y), P(x + .16, y + .14)], fill=(120, 150, 170, 255), outline=INK)
        d.rectangle([P(.42, .64), P(.58, .86)], fill=BRN, outline=INK)
        d.rectangle([P(.2, .62), P(.38, .7)], fill=INK); d.text(P(.29, .66), "STUDIO", font=f(.035), fill=PAP, anchor="mm")
        if name == "office95_raid":
            for j, x in enumerate((.62, .74, .86)):
                d.ellipse([P(x - .04, .66), P(x + .04, .74)], fill=SKIN, outline=INK)
                d.rectangle([P(x - .05, .74), P(x + .05, .92)], fill=NAVY, outline=INK)
                d.rectangle([P(x - .045, .63), P(x + .045, .67)], fill=NAVY)
        lab = "STUDIO LEGALE · GLASGOW · SCHEMA"
    elif name == "letter95":
        d.rectangle([P(.16, .08), P(.84, .9)], fill=PAP, outline=INK, width=lw)
        for j in range(12):
            y = .16 + j * .055; d.line([P(.22, y), P(.78 - (.2 if j % 4 == 3 else 0), y)], fill=(110, 90, 70, 255), width=lw)
        d.ellipse([P(.6, .76), P(.76, .88)], fill=RD, outline=INK)
        lab = "LETTERA · 14 APRILE 1501 · SCHEMA"
    elif name == "crate95":
        d.rectangle([P(.14, .3), P(.86, .8)], fill=WOOD, outline=INK, width=lw)
        for x in (.14, .5): d.line([P(x + .04, .3), P(x + .32, .8)], fill=BRN, width=lw * 2)
        d.rectangle([P(.3, .46), P(.7, .62)], fill=PAP, outline=INK); d.text(P(.5, .54), "FRAGILE", font=f(.06), fill=RD, anchor="mm")
        lab = "IMBALLATO · SCHEMA"
    elif name == "geometry95":
        d.rectangle([P(.1, .1), P(.9, .9)], fill=PAP, outline=INK, width=lw)
        d.ellipse([P(.2, .2), P(.6, .6)], outline=INK, width=lw * 2)
        d.polygon([P(.4, .2), P(.6, .55), P(.2, .55)], outline=RD)
        d.rectangle([P(.5, .5), P(.8, .8)], outline=BLUE, width=lw * 2)
        d.line([P(.2, .8), P(.8, .2)], fill=GRY, width=lw)
        lab = "GEOMETRIA · SCHEMA"
    elif name == "gallery95":
        d.rectangle([P(.06, .2), P(.94, .86)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.polygon([P(.02, .2), P(.5, .06), P(.98, .2)], fill=(170, 160, 140, 255), outline=INK)
        for x in (.14, .3, .66, .82): d.rectangle([P(x, .26), P(x + .05, .86)], fill=(230, 222, 204, 255), outline=INK)
        d.rectangle([P(.42, .52), P(.58, .86)], fill=DARK, outline=INK)
        lab = "NATIONAL GALLERY · EDIMBURGO · SCHEMA"
    elif name == "pound95":
        d.text(P(.5, .44), "£", font=f(.6), fill=GD, anchor="mm")
        d.rectangle([P(.2, .74), P(.8, .86)], fill=INK); d.text(P(.5, .8), "MILIONI", font=f(.08), fill=PAP, anchor="mm")
        lab = "SOLDI · SCHEMA"
    elif name == "ticket95":
        d.rectangle([P(.14, .28), P(.86, .72)], fill=PAP, outline=INK, width=lw)
        d.line([P(.66, .28), P(.66, .72)], fill=GRY, width=lw)
        d.text(P(.4, .42), "VISITA", font=f(.1), fill=INK, anchor="mm"); d.text(P(.4, .58), "CASTELLO", font=f(.08), fill=RD, anchor="mm")
        d.text(P(.76, .5), "£", font=f(.16), fill=INK, anchor="mm")
        lab = "IL BIGLIETTO · SCHEMA"
    elif name == "hour95":
        d.polygon([P(.3, .12), P(.7, .12), P(.5, .5)], fill=PAP, outline=INK); d.polygon([P(.5, .5), P(.3, .88), P(.7, .88)], fill=PAP, outline=INK)
        d.polygon([P(.4, .3), P(.6, .3), P(.5, .5)], fill=GD); d.polygon([P(.5, .7), P(.38, .88), P(.62, .88)], fill=GD)
        d.rectangle([P(.26, .08), P(.74, .12)], fill=WOOD); d.rectangle([P(.26, .88), P(.74, .92)], fill=WOOD)
        lab = "L'ATTESA"
    elif name == "tv95":
        d.rectangle([P(.14, .2), P(.86, .74)], fill=(80, 60, 44, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .26), P(.7, .68)], fill=(150, 170, 160, 255), outline=INK)
        d.text(P(.45, .47), "APPELLO", font=f(.07), fill=RD, anchor="mm")
        for y in (.36, .52): d.ellipse([P(.74, y), P(.8, y + .06)], fill=GD)
        lab = "APPELLO IN TV · SCHEMA"
    elif name == "jury95":
        for r in range(2):
            for c in range(6):
                x = .14 + c * .144; y = .3 + r * .26
                d.ellipse([P(x - .04, y), P(x + .04, y + .08)], fill=SKIN, outline=INK)
                d.rectangle([P(x - .055, y + .08), P(x + .055, y + .2)], fill=(80 + 20 * c, 80, 100, 255), outline=INK)
        d.rectangle([P(.06, .78), P(.94, .84)], fill=WOOD, outline=INK)
        lab = "LA GIURIA · SAGOME"
    elif name == "insur95":
        d.polygon([P(.5, .1), P(.82, .22), P(.78, .62), P(.5, .86), P(.22, .62), P(.18, .22)], fill=(60, 90, 140, 255), outline=INK)
        d.text(P(.5, .46), "£", font=f(.32), fill=GD, anchor="mm")
        lab = "LE ASSICURAZIONI · SCHEMA"
    elif name == "ir95":
        d.rectangle([P(.16, .1), P(.84, .86)], fill=(30, 40, 60, 255), outline=INK, width=lw)
        _madonna(d, P, max(1, lw // 2), .24, .18, .76, .78, gilt=False)
        im2 = Image.new("RGBA", im.size, (40, 60, 120, 120)); im.alpha_composite(im2.crop((0, 0, int(S * .68), int(S * .76))), (int(S * .16), int(S * .1)))
        for j in range(6): d.line([P(.24, .2 + j * .1), P(.76, .26 + j * .1)], fill=(220, 220, 255, 255), width=max(1, lw // 2))
        lab = "INFRAROSSI · SCHEMA"
    elif name == "podcast95":
        d.ellipse([P(.32, .1), P(.68, .5)], fill=GRY, outline=INK, width=lw)
        for j in range(4): d.line([P(.36, .2 + j * .07), P(.64, .2 + j * .07)], fill=INK, width=lw)
        d.arc([P(.24, .2), P(.76, .64)], 0, 180, fill=INK, width=lw * 2); d.line([P(.5, .64), P(.5, .8)], fill=INK, width=lw * 2)
        d.rectangle([P(.36, .8), P(.64, .86)], fill=INK)
        lab = "IL PODCAST · 2023 · SCHEMA"
    elif name == "sting95":
        d.rectangle([P(.12, .42), P(.62, .8)], fill=(60, 44, 34, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .34), P(.44, .42)], outline=INK, width=lw * 2)
        d.rectangle([P(.5, .2), P(.9, .44)], fill=PAP, outline=INK, width=lw)
        d.text(P(.7, .28), "AGENTE", font=f(.06), fill=INK, anchor="mm"); d.text(P(.7, .37), "SOTTO COPERTURA", font=f(.035), fill=RD, anchor="mm")
        lab = "LA FINTA TRATTATIVA · SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c95[k] = out
    return out


_prev_icon_95 = fx.icon
def _icon_95(name, size, color=None):
    if isinstance(name, str):
        m = spic95(name, size)
        if m is not None: return m
    return _prev_icon_95(name, size, color)
fx.icon = _icon_95
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_95
        except Exception: pass
