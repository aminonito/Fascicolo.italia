# Elementi grafici del caso 073 (il furto dell'Urlo di Munch, Oslo 1994).
# Tutto disegnato da codice: oggetti, luoghi e persone sono SCHEMI stilizzati. Nessuna foto, nessuna riproduzione fedele dell'opera.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "072-tichborne"))
sys.path.insert(0, os.path.join(HERE, "..", "042-cupido"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g72 import *
import g72, g71, g70, g69, g68, fx, fi
try:
    from cup import follow_card
except Exception:
    pass

WPL.update({"Oslo": (10.75, 59.91), "Lillehammer": (10.47, 61.11), "Åsgårdstrand": (10.47, 59.35), "Nittedal": (10.87, 60.05),
            "Løten": (11.35, 60.82), "Londra": (-0.13, 51.51), "Berlino": (13.40, 52.52), "Parigi": (2.35, 48.86),
            "Copenaghen": (12.57, 55.68), "Los Angeles": (-118.24, 34.05), "New York": (-74.0, 40.71), "Nizza": (7.26, 43.70)})

_c73 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
BRN = (120, 86, 56, 255); BRND = (80, 56, 36, 255); SKY1 = (220, 110, 50, 255); SKY2 = (240, 170, 60, 255); FJ = (40, 70, 120, 255)
GLASS = (150, 190, 210, 255); STONE = (190, 180, 160, 255); WOOD = (150, 110, 70, 255)

def _frame(d, P, lw, x0, y0, x1, y1):
    d.rectangle([P(x0 - .05, y0 - .05), P(x1 + .05, y1 + .05)], fill=(150, 115, 50, 255), outline=INK, width=lw)
    d.rectangle([P(x0, y0), P(x1, y1)], fill=(30, 30, 30, 255), outline=INK, width=lw)

def _scream(d, P, S, lw, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    X = lambda u: x0 + u * w; Y = lambda v: y0 + v * h
    for j, c in enumerate([SKY1, SKY2, SKY1, (200, 80, 50, 255)]):
        pts = [P(X(u / 20), Y(.06 + j * .1 + .04 * math.sin(u / 3 + j))) for u in range(21)]
        d.line(pts, fill=c, width=lw * 5)
    d.rectangle([P(x0, Y(.45)), P(x1, y1)], fill=(60, 70, 60, 255))
    for j in range(4):
        pts = [P(X(.35 + u / 40), Y(.42 + j * .06 + .04 * math.sin(u / 2 + j))) for u in range(26)]
        d.line(pts, fill=FJ, width=lw * 3)
    d.polygon([P(x0, Y(.62)), P(x1, Y(.36)), P(x1, Y(.46)), P(x0, y1)], fill=(140, 100, 60, 255))
    d.line([P(x0, Y(.6)), P(x1, Y(.34))], fill=INK, width=lw * 2)
    d.line([P(X(.38), Y(.76)), P(X(.62), Y(.98))], fill=(40, 40, 50, 255), width=lw * 9)
    d.ellipse([P(X(.38), Y(.56)), P(X(.56), Y(.8))], fill=(220, 200, 150, 255), outline=INK, width=lw)
    d.ellipse([P(X(.42), Y(.62)), P(X(.45), Y(.66))], fill=INK); d.ellipse([P(X(.49), Y(.62)), P(X(.52), Y(.66))], fill=INK)
    d.ellipse([P(X(.455), Y(.7)), P(X(.48), Y(.76))], fill=INK)
    d.line([P(X(.36), Y(.6)), P(X(.4), Y(.78))], fill=(220, 200, 150, 255), width=lw * 3)
    d.line([P(X(.58), Y(.6)), P(X(.54), Y(.78))], fill=(220, 200, 150, 255), width=lw * 3)

def spic73(name, size):
    k = (name, size)
    if k in _c73: return _c73[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    ft = lambda r: font(TYPE, int(S * r))
    if name in ("scream73", "scream73_nl"):              # il quadro, schema stilizzato (non riproduzione)
        _frame(d, P, lw, .2, .1, .8, .82)
        _scream(d, P, S, lw, .2, .1, .8, .82)
        if name == "scream73": d.text(P(.5, .95), "L'URLO · 1893 · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "wall73":                               # parete vuota, filo tagliato
        d.rectangle([P(.05, .05), P(.95, .85)], fill=(120, 60, 50, 255))
        d.rectangle([P(.25, .2), P(.75, .75)], outline=(170, 100, 90, 255), width=lw * 2)
        d.line([P(.4, .05), P(.47, .18)], fill=(200, 200, 200, 255), width=lw)
        d.line([P(.6, .05), P(.55, .16)], fill=(200, 200, 200, 255), width=lw)
        d.text(P(.5, .47), "?", font=f(.25), fill=(170, 100, 90, 255), anchor="mm")
        d.text(P(.5, .94), "LA PARETE VUOTA · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "ladder73":                             # la scala appoggiata al muro
        d.rectangle([P(.05, .05), P(.95, .9)], fill=STONE, outline=INK, width=lw)
        for yy in range(1, 9): d.line([P(.05, yy * .1), P(.95, yy * .1)], fill=(160, 150, 130, 255), width=lw)
        d.rectangle([P(.55, .12), P(.85, .42)], fill=GLASS, outline=INK, width=lw * 2)
        d.line([P(.2, .9), P(.58, .3)], fill=WOOD, width=lw * 4); d.line([P(.34, .9), P(.7, .34)], fill=WOOD, width=lw * 4)
        for j in range(1, 9):
            t = j / 9; a = (.2 + (.58 - .2) * t, .9 - .6 * t); b = (.34 + (.7 - .34) * t, .9 - .56 * t)
            d.line([P(*a), P(*b)], fill=WOOD, width=lw * 3)
        d.text(P(.5, .97), "LA SCALA · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "window73":                             # finestra rotta
        d.rectangle([P(.15, .08), P(.85, .82)], fill=(60, 50, 40, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.2, .13), P(.8, .77)], fill=GLASS)
        for a_, b_ in [((.5, .45), (.2, .2)), ((.5, .45), (.8, .3)), ((.5, .45), (.35, .77)), ((.5, .45), (.75, .7)), ((.5, .45), (.6, .13))]:
            d.line([P(*a_), P(*b_)], fill=INK, width=lw)
        d.polygon([P(.42, .38), P(.58, .36), P(.6, .52), P(.44, .55)], fill=(20, 20, 26, 255))
        d.text(P(.5, .93), "LA FINESTRA · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "note73":                               # il biglietto lasciato dai ladri
        d.rectangle([P(.1, .2), P(.9, .72)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .34), "«TUSEN TAKK", font=f(.085), fill=INK, anchor="mm")
        d.text(P(.5, .46), "FOR DÅRLIG", font=f(.085), fill=INK, anchor="mm")
        d.text(P(.5, .58), "SIKRING»", font=f(.085), fill=INK, anchor="mm")
        d.text(P(.5, .82), "«MILLE GRAZIE PER LA", font=f(.055), fill=GD, anchor="mm")
        d.text(P(.5, .9), "SCARSA SORVEGLIANZA»", font=f(.055), fill=GD, anchor="mm")
        d.text(P(.5, .1), "RICOSTRUZIONE GRAFICA", font=f(.045), fill=PAP, anchor="mm")
    elif name == "gallery73":                            # Galleria Nazionale di Oslo, schema
        d.rectangle([P(.08, .3), P(.92, .82)], fill=(200, 170, 140, 255), outline=INK, width=lw)
        d.polygon([P(.04, .3), P(.5, .14), P(.96, .3)], fill=(150, 120, 100, 255), outline=INK)
        for j in range(5):
            x = .16 + j * .16; d.rectangle([P(x, .4), P(x + .08, .54)], fill=GLASS, outline=INK, width=lw)
            d.rectangle([P(x, .62), P(x + .08, .76)], fill=GLASS, outline=INK, width=lw)
        d.text(P(.5, .93), "GALLERIA NAZIONALE · OSLO · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "table73":                              # tavolino con scomparto nascosto
        d.rectangle([P(.1, .38), P(.9, .48)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.16, .48), P(.84, .58)], fill=BRND, outline=INK, width=lw)
        d.rectangle([P(.3, .5), P(.7, .56)], outline=GD, width=lw * 2)
        for x in (.16, .78): d.rectangle([P(x, .58), P(x + .06, .86)], fill=WOOD, outline=INK, width=lw)
        d.text(P(.5, .25), "?", font=f(.15), fill=GD, anchor="mm")
        d.text(P(.5, .95), "UN NASCONDIGLIO? · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "sting73":                              # il finto compratore: valigetta e biglietto da visita
        d.rounded_rectangle([P(.12, .4), P(.62, .78)], int(S * .03), fill=(50, 40, 34, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .32), P(.44, .4)], outline=INK, width=lw * 2)
        d.rectangle([P(.5, .2), P(.9, .44)], fill=PAP, outline=INK, width=lw)
        d.text(P(.7, .28), "«CHRIS ROBERTS»", font=f(.045), fill=INK, anchor="mm")
        d.text(P(.7, .37), "MUSEO · LOS ANGELES", font=f(.035), fill=GRY, anchor="mm")
        d.text(P(.5, .92), "IL FINTO COMPRATORE · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "olympic73":                            # fiaccola e neve: i Giochi
        d.polygon([P(.44, .5), P(.56, .5), P(.52, .9), P(.48, .9)], fill=(190, 190, 200, 255), outline=INK)
        d.ellipse([P(.38, .22), P(.62, .52)], fill=SKY1); d.ellipse([P(.43, .3), P(.57, .5)], fill=SKY2)
        for j in range(9):
            x, y = .1 + (j * .37) % .8, .1 + (j * .23) % .7
            d.text(P(x, y), "*", font=f(.08), fill=PAP, anchor="mm")
        d.text(P(.5, .97), "LILLEHAMMER · 12/2/1994", font=f(.06), fill=PAP, anchor="mm")
    elif name == "versions73":                           # le quattro versioni
        for j, (lab, c) in enumerate([("1893", SKY1), ("1893", SKY2), ("1895", SKY1), ("1910", (200, 80, 50, 255))]):
            x = .05 + j * .235
            _frame(d, P, lw, x + .02, .3, x + .19, .58)
            for q in range(3): d.line([P(x + .02, .34 + q * .05), P(x + .19, .32 + q * .05)], fill=c, width=lw * 2)
            d.ellipse([P(x + .08, .44), P(x + .13, .52)], fill=(220, 200, 150, 255))
            d.text(P(x + .105, .7), lab, font=f(.06), fill=PAP, anchor="mm")
        d.text(P(.5, .85), "4 VERSIONI · SCHEMA", font=f(.06), fill=GD, anchor="mm")
    elif name == "yard73":                               # distintivo stilizzato, non ufficiale
        d.polygon([P(.5, .1), P(.8, .22), P(.76, .62), P(.5, .82), P(.24, .62), P(.2, .22)], fill=(40, 50, 90, 255), outline=GD)
        d.ellipse([P(.38, .3), P(.62, .54)], outline=GD, width=lw * 2)
        d.text(P(.5, .42), "ARTE", font=f(.06), fill=GD, anchor="mm")
        d.text(P(.5, .93), "SCOTLAND YARD · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "hotel73":                              # albergo sul fiordo, schema
        d.rectangle([P(.04, .78), P(.96, .9)], fill=FJ)
        d.rectangle([P(.2, .22), P(.8, .78)], fill=(230, 220, 200, 255), outline=INK, width=lw)
        d.polygon([P(.14, .22), P(.5, .08), P(.86, .22)], fill=(170, 60, 50, 255), outline=INK)
        for r in range(3):
            for c in range(4):
                d.rectangle([P(.27 + c * .13, .3 + r * .13), P(.33 + c * .13, .38 + r * .13)], fill=(240, 200, 90, 255) if (r + c) % 2 else GLASS, outline=INK, width=lw)
        d.text(P(.5, .97), "UN ALBERGO · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS)
    _c73[k] = out
    return out

_prev_icon_73 = fx.icon
def _icon_73(name, size, color=None):
    if isinstance(name, str):
        m = spic73(name, size)
        if m is not None: return m
    return _prev_icon_73(name, size, color)
fx.icon = _icon_73
for _m in (g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_73
    except Exception: pass

def cover_folder73(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 73, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 073", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL FURTO\nDELL'URLO", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "OSLO · 12 FEBBRAIO 1994", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
