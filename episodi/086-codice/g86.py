# Elementi grafici del caso 086 (il furto del Codice Callistino, Santiago di Compostela 2011-2012).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessuna immagine del codice vero.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("085-demara", "084-christie", "083-gand", "082-madoff", "081-corona", "080-diari", "079-hatton", "042-cupido"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g85 import *
import g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Santiago": (-8.54, 42.88), "Milladoiro": (-8.58, 42.85), "O Grove": (-8.86, 42.50), "Negreira": (-8.74, 42.91),
            "Sanxenxo": (-8.81, 42.40), "A Coruña": (-8.41, 43.36), "Madrid": (-3.70, 40.42), "Roncisvalle": (-1.32, 43.01),
            "Saint-Jean": (-1.24, 43.16), "Parigi": (2.35, 48.86), "Cluny": (4.66, 46.43), "Poitiers": (0.34, 46.58),
            "Ripoll": (2.19, 42.20), "Barcellona": (2.17, 41.39), "Roma": (12.50, 41.90), "Burgos": (-3.70, 42.34),
            "León": (-5.57, 42.60), "Pamplona": (-1.64, 42.81), "Salamanca": (-5.66, 40.96), "Finisterre": (-9.26, 42.91),
            "Portogallo": (-8.64, 42.03), "Lisbona": (-9.14, 38.72), "Tolosa": (1.44, 43.60), "Vaticano": (12.45, 41.90),
            "Ostabat": (-1.06, 43.26), "Gerusalemme": (35.21, 31.77), "Lanzada": (-8.88, 42.45)})

_c86 = {}
INK = (24, 22, 20, 255); RD = (180, 40, 36, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
PARCH = (224, 204, 160, 255); LEA = (120, 50, 36, 255); STONE = (190, 176, 150, 255); STEEL = (120, 130, 140, 255)
WHT = (240, 240, 236, 255); BLK = (40, 36, 34, 255); BLU = (60, 90, 150, 255); YEL = (240, 200, 40, 255); GRN = (70, 120, 80, 255)
SKIN = (210, 170, 140, 255)

def _man(d, P, lw, cx, base, h, body=(52, 56, 68, 255), helmet=None, robe=None, q=False, staff=False, hat=None):
    r = h * .11
    if robe:
        d.polygon([P(cx - h * .3, base), P(cx - h * .16, base - h + 2.2 * r), P(cx + h * .16, base - h + 2.2 * r), P(cx + h * .3, base)], fill=robe, outline=INK)
    else:
        d.rounded_rectangle([P(cx - h * .27, base - h + 2.2 * r), P(cx + h * .27, base)], radius=int(P(0, h * .06)[1]) + 1, fill=body, outline=INK, width=lw)
    d.ellipse([P(cx - r, base - h), P(cx + r, base - h + 2 * r)], fill=SKIN, outline=INK, width=lw)
    if helmet:
        d.chord([P(cx - r * 1.2, base - h - r * .4), P(cx + r * 1.2, base - h + r * 1.4)], 180, 360, fill=helmet, outline=INK, width=lw)
    if hat:
        d.ellipse([P(cx - r * 2, base - h + r * .1), P(cx + r * 2, base - h + r * .7)], fill=hat, outline=INK, width=lw)
        d.chord([P(cx - r * 1.1, base - h - r * .6), P(cx + r * 1.1, base - h + r * 1.2)], 180, 360, fill=hat, outline=INK, width=lw)
    if staff:
        d.line([P(cx + h * .34, base - h * 1.05), P(cx + h * .34, base)], fill=(130, 90, 50, 255), width=lw * 3)
        d.ellipse([P(cx + h * .3, base - h * .78), P(cx + h * .38, base - h * .66)], fill=(200, 150, 90, 255), outline=INK)
    if q:
        d.text(P(cx, base - h * 1.12), "?", font=font(OSW, max(8, int(P(0, h * .3)[1])), 700), fill=RD, anchor="mm")

def _book(d, P, lw, x0, y0, x1, y1, col=LEA, title=None, clasp=True):
    d.rectangle([P(x0 + .02, y0 + .02), P(x1 + .02, y1 + .02)], fill=(20, 16, 14, 160))
    d.rectangle([P(x0, y0), P(x1, y1)], fill=col, outline=INK, width=lw)
    d.rectangle([P(x0 + .03, y0 + .03), P(x1 - .03, y1 - .03)], outline=GD, width=lw)
    for (a, b) in [(x0 + .03, y0 + .03), (x1 - .03, y0 + .03), (x0 + .03, y1 - .03), (x1 - .03, y1 - .03)]:
        d.ellipse([P(a - .02, b - .02), P(a + .02, b + .02)], fill=GD, outline=INK)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.ellipse([P(cx - .07, cy - .07), P(cx + .07, cy + .07)], outline=GD, width=lw * 2)
    _shell(d, P, lw, cx, cy, .05, col=GD)
    if clasp:
        d.rectangle([P(x1 - .01, cy - .03), P(x1 + .04, cy + .03)], fill=GD, outline=INK)
    if title:
        d.text(P(cx, y0 + .1), title, font=font(SERIF, max(8, int(P(0, .045)[1]))), fill=GD, anchor="mm")

def _shell(d, P, lw, cx, cy, r, col=PAP):
    pts = [P(cx + r * math.cos(a) * 1.1, cy - r * .2 - r * math.sin(a)) for a in [math.pi * k / 12 for k in range(13)]]
    d.polygon(pts + [P(cx + r * .25, cy + r * .9), P(cx - r * .25, cy + r * .9)], fill=col, outline=INK)
    for k in range(1, 6):
        a = math.pi * k / 6
        d.line([P(cx, cy + r * .8), P(cx + r * 1.05 * math.cos(a), cy - r * .2 - r * .95 * math.sin(a))], fill=INK, width=max(1, lw // 2))
    d.rectangle([P(cx - r * .35, cy + r * .8), P(cx + r * .35, cy + r * 1.0)], fill=col, outline=INK)

def _cath(d, P, lw, x0, base, w, col=STONE, night=False):
    h = w * .9
    d.rectangle([P(x0 + w * .25, base - h * .55), P(x0 + w * .75, base)], fill=col, outline=INK, width=lw)
    d.polygon([P(x0 + w * .25, base - h * .55), P(x0 + w * .5, base - h * .72), P(x0 + w * .75, base - h * .55)], fill=col, outline=INK)
    for tx in (x0 + w * .05, x0 + w * .75):
        d.rectangle([P(tx, base - h * .85), P(tx + w * .2, base)], fill=col, outline=INK, width=lw)
        d.polygon([P(tx - w * .01, base - h * .85), P(tx + w * .1, base - h * 1.02), P(tx + w * .21, base - h * .85)], fill=col, outline=INK)
        d.line([P(tx + w * .1, base - h * 1.02), P(tx + w * .1, base - h * 1.1)], fill=INK, width=lw)
        d.line([P(tx + w * .07, base - h * 1.07), P(tx + w * .13, base - h * 1.07)], fill=INK, width=lw)
        for q in range(3):
            d.rounded_rectangle([P(tx + w * .07, base - h * (.75 - q * .2)), P(tx + w * .13, base - h * (.65 - q * .2))], radius=3, fill=((250, 220, 130, 255) if night else (80, 70, 60, 255)))
    d.rounded_rectangle([P(x0 + w * .42, base - h * .3), P(x0 + w * .58, base)], radius=int(P(0, w * .05)[1]) + 1, fill=(90, 60, 40, 255), outline=INK, width=lw)
    d.ellipse([P(x0 + w * .44, base - h * .5), P(x0 + w * .56, base - h * .38)], fill=((250, 220, 130, 255) if night else (110, 90, 80, 255)), outline=INK, width=lw)

def spic86(name, size):
    k = (name, size)
    if k in _c86: return _c86[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    fm = lambda r: font(COURR, max(8, int(S * r)))
    lab = None
    if name == "codex86":
        _book(d, P, lw, .24, .1, .76, .84, title="LIBER S. JACOBI"); lab = "IL CODICE · SCHEMA, NON L'ORIGINALE"
    elif name == "codex86_open":
        d.polygon([P(.06, .2), P(.5, .26), P(.5, .86), P(.06, .8)], fill=PARCH, outline=INK)
        d.polygon([P(.94, .2), P(.5, .26), P(.5, .86), P(.94, .8)], fill=PARCH, outline=INK)
        d.rectangle([P(.1, .3), P(.2, .42)], fill=RD, outline=INK); d.text(P(.15, .36), "C", font=font(SERIF, int(S * .08)), fill=GD, anchor="mm")
        for q in range(9):
            y = .32 + q * .05
            d.line([P(.23 if q < 2 else .1, y), P(.46, y + .01)], fill=(90, 70, 50, 255), width=lw)
        for q in range(4):
            y = .34 + q * .1
            for z in range(4): d.line([P(.54, y + z * .015), P(.9, y + z * .015 - .01)], fill=RD, width=max(1, lw // 2))
            for z in range(6): d.rectangle([P(.57 + z * .055, y + (z % 3) * .012), P(.59 + z * .055, y + (z % 3) * .012 + .015)], fill=INK)
        lab = "225 FOGLI · SCHEMA, NON L'ORIGINALE"
    elif name == "codex86_q":
        _book(d, P, lw, .24, .14, .76, .84, col=(90, 60, 50, 120)); d.text(P(.5, .5), "?", font=f(.4), fill=RD, anchor="mm"); lab = "DOV'È IL CODICE?"
    elif name == "case86":
        d.rectangle([P(.12, .2), P(.88, .86)], fill=STEEL, outline=INK, width=lw * 2)
        d.rectangle([P(.18, .26), P(.82, .8)], outline=INK, width=lw)
        d.ellipse([P(.6, .44), P(.74, .58)], fill=(90, 96, 104, 255), outline=INK, width=lw)
        d.rectangle([P(.66, .5), P(.82, .53)], fill=GD, outline=INK); d.ellipse([P(.8, .46), P(.9, .57)], outline=GD, width=lw * 2)
        lab = "LA CHIAVE NELLA SERRATURA · SCHEMA"
    elif name == "case86_empty":
        d.rectangle([P(.12, .2), P(.88, .86)], fill=(60, 64, 70, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.2, .3), P(.8, .78)], fill=(30, 30, 34, 255), outline=INK, width=lw)
        d.polygon([P(.88, .2), P(.98, .14), P(.98, .8), P(.88, .86)], fill=STEEL, outline=INK)
        d.text(P(.5, .54), "VUOTA", font=f(.1), fill=RD, anchor="mm"); lab = "5 LUGLIO 2011"
    elif name == "cath86":
        _cath(d, P, lw, .1, .9, .8); lab = "LA CATTEDRALE · SCHEMA"
    elif name == "cath86_night":
        d.rectangle([P(0, 0), P(1, .9)], fill=(24, 30, 50, 255)); d.ellipse([P(.78, .06), P(.88, .16)], fill=PAP)
        _cath(d, P, lw, .1, .9, .8, col=(110, 104, 96, 255), night=True); lab = "SANTIAGO · SCHEMA"
    elif name == "pilgrim86":
        _man(d, P, lw, .45, .9, .72, body=(110, 90, 70, 255), staff=True, hat=(90, 70, 50, 255)); _shell(d, P, lw, .45, .42, .05); lab = "IL PELLEGRINO · SAGOMA"
    elif name == "pilgrims86":
        for j, x in enumerate((.18, .42, .66, .86)):
            _man(d, P, lw, x, .9 - (j % 2) * .04, .42 + (j % 2) * .06, body=[(110, 90, 70, 255), BLU, GRN, (140, 60, 50, 255)][j], staff=True, hat=(90, 70, 50, 255))
        lab = "IL CAMMINO · SAGOME"
    elif name == "shell86":
        _shell(d, P, lw, .5, .48, .3, col=YEL); lab = "LA CONCHIGLIA DEL CAMMINO"
    elif name == "camino86":
        d.polygon([P(.38, .1), P(.62, .1), P(.95, .9), P(.05, .9)], fill=(150, 130, 100, 255), outline=INK)
        for q in range(4):
            y = .2 + q * .18; w_ = .03 + q * .03
            d.polygon([P(.5 - w_, y), P(.5 + w_, y + .04), P(.5 - w_, y + .08)], fill=YEL, outline=INK)
        _shell(d, P, lw, .84, .25, .08, col=YEL); lab = "LA STRADA PER SANTIAGO · SCHEMA"
    elif name == "archive86":
        d.rectangle([P(.06, .12), P(.94, .88)], fill=(70, 60, 50, 255), outline=INK, width=lw)
        for q in range(4):
            y = .22 + q * .17; d.line([P(.1, y + .12), P(.6, y + .12)], fill=INK, width=lw * 2)
            for z in range(9): d.rectangle([P(.12 + z * .052, y + .01 + (z % 3) * .01), P(.16 + z * .052, y + .12)], fill=[LEA, PARCH, (90, 70, 50, 255)][z % 3], outline=INK)
        d.rectangle([P(.66, .3), P(.9, .84)], fill=STEEL, outline=INK, width=lw * 2)
        d.ellipse([P(.72, .5), P(.84, .62)], outline=INK, width=lw * 2); lab = "L'ARCHIVIO · SCHEMA"
    elif name == "camera86":
        d.rectangle([P(.1, .1), P(.9, .9)], fill=(40, 44, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.15, .62), P(.45, .82)], fill=(80, 60, 50, 255), outline=GD, width=lw)
        d.text(P(.3, .58), "CODICE", font=fm(.04), fill=GD, anchor="mm")
        d.rectangle([P(.55, .2), P(.8, .32)], fill=STEEL, outline=INK, width=lw); d.polygon([P(.55, .22), P(.48, .18), P(.48, .34), P(.55, .3)], fill=STEEL, outline=INK)
        d.polygon([P(.8, .26), P(.92, .14), P(.92, .4)], fill=(250, 240, 140, 90))
        d.line([P(.68, .32), P(.68, .4)], fill=INK, width=lw * 2); lab = "LA TELECAMERA GUARDA ALTROVE"
    elif name == "electric86":
        _man(d, P, lw, .45, .9, .74, body=BLU, helmet=YEL)
        d.line([P(.66, .58), P(.82, .44)], fill=INK, width=lw * 3); d.polygon([P(.82, .44), P(.88, .36), P(.86, .46)], fill=STEEL, outline=INK)
        d.polygon([P(.14, .2), P(.22, .2), P(.17, .3), P(.24, .3), P(.12, .44), P(.16, .32), P(.1, .32)], fill=YEL, outline=INK)
        lab = "L'ELETTRICISTA · SAGOMA"
    elif name == "electric86_q":
        _man(d, P, lw, .5, .9, .66, body=BLU, helmet=YEL, q=True); lab = "UN UOMO DI CASA"
    elif name == "dean86":
        _man(d, P, lw, .5, .88, .72, robe=BLK)
        d.rectangle([P(.47, .33), P(.53, .37)], fill=WHT); lab = "IL DECANO · SAGOMA"
    elif name == "archbishop86":
        _man(d, P, lw, .5, .88, .7, robe=(150, 40, 60, 255))
        d.polygon([P(.44, .2), P(.5, .08), P(.56, .2)], fill=WHT, outline=INK); lab = "L'ARCIVESCOVO · SAGOMA"
    elif name == "contract86":
        d.rectangle([P(.2, .08), P(.8, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .16), "CONTRATTO", font=f(.06), fill=INK, anchor="mm")
        for q in range(8): d.line([P(.26, .28 + q * .06), P(.74 - (q % 3) * .06, .28 + q * .06)], fill=(120, 110, 100, 255), width=lw)
        d.text(P(.5, .8), "«A TEMPO PIENO»", font=fm(.045), fill=INK, anchor="mm")
        d.text(P(.5, .55), "FALSO", font=f(.14), fill=(200, 40, 30, 200), anchor="mm"); lab = "RICOSTRUZIONE GRAFICA"
    elif name == "fired86":
        d.rectangle([P(.2, .1), P(.8, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "FINE DEL RAPPORTO", font=f(.05), fill=INK, anchor="mm")
        for q in range(6): d.line([P(.26, .32 + q * .07), P(.74, .32 + q * .07)], fill=(120, 110, 100, 255), width=lw)
        d.text(P(.5, .78), "40.000 €?", font=f(.08), fill=RD, anchor="mm"); lab = "LA CAUSA DI LAVORO · RICOSTRUZIONE"
    elif name == "garage86":
        d.rectangle([P(.06, .14), P(.94, .9)], fill=(150, 146, 140, 255), outline=INK, width=lw)
        d.polygon([P(.02, .16), P(.5, .04), P(.98, .16)], fill=(110, 100, 90, 255), outline=INK)
        d.rectangle([P(.16, .3), P(.84, .9)], fill=(60, 60, 64, 255), outline=INK, width=lw)
        for q in range(4): d.line([P(.16, .45 + q * .11), P(.84, .45 + q * .11)], fill=(40, 40, 44, 255), width=lw)
        d.rectangle([P(.16, .3), P(.84, .44)], fill=(30, 30, 34, 255))
        d.text(P(.5, .37), "MILLADOIRO", font=f(.05), fill=GD, anchor="mm"); lab = "IL GARAGE · SCHEMA"
    elif name == "garage86_open":
        d.rectangle([P(.06, .14), P(.94, .9)], fill=(150, 146, 140, 255), outline=INK, width=lw)
        d.rectangle([P(.16, .3), P(.84, .9)], fill=(40, 36, 34, 255), outline=INK, width=lw)
        for q in range(3): d.rectangle([P(.2 + q * .08, .7 - q * .04), P(.34 + q * .08, .88)], fill=(170, 60, 50, 255) if q == 1 else (180, 170, 150, 255), outline=INK)
        d.rectangle([P(.55, .66), P(.8, .88)], fill=(170, 140, 90, 255), outline=INK, width=lw)
        d.ellipse([P(.5, .44), P(.7, .62)], fill=(60, 60, 60, 255), outline=INK, width=lw); d.text(P(.6, .53), "?", font=f(.1), fill=GD, anchor="mm")
        lab = "MATTONI, SACCHI, SCATOLE · SCHEMA"
    elif name == "bag86":
        d.polygon([P(.24, .3), P(.76, .3), P(.84, .88), P(.16, .88)], fill=(60, 60, 66, 230), outline=INK)
        d.polygon([P(.3, .3), P(.4, .14), P(.5, .26), P(.6, .12), P(.7, .3)], fill=(70, 70, 76, 230), outline=INK)
        d.rectangle([P(.3, .42), P(.7, .8)], fill=(220, 214, 196, 255), outline=INK, width=lw)
        for q in range(6): d.line([P(.34, .48 + q * .05), P(.66, .48 + q * .05)], fill=(110, 100, 90, 255), width=lw)
        d.text(P(.5, .45), "GIORNALE", font=fm(.035), fill=INK, anchor="mm"); lab = "BUSTE DI PLASTICA E GIORNALI"
    elif name == "cash86":
        for q in range(5):
            x = .14 + (q % 3) * .24; y = .26 + (q // 3) * .26
            d.rectangle([P(x, y), P(x + .26, y + .2)], fill=(120, 150, 110, 255), outline=INK, width=lw)
            d.rectangle([P(x + .1, y), P(x + .16, y + .2)], fill=PAP)
        d.text(P(.5, .82), "1,2 MILIONI €", font=f(.09), fill=GD, anchor="mm"); lab = "CONTANTI TROVATI · 2012"
    elif name == "offer86":
        d.rectangle([P(.24, .28), P(.76, .86)], fill=(110, 70, 40, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.38, .36), P(.62, .4)], fill=INK); d.text(P(.5, .6), "OFFERTE", font=f(.07), fill=GD, anchor="mm")
        d.ellipse([P(.44, .12), P(.56, .24)], fill=GD, outline=INK); lab = "LE CASSETTE DELLE OFFERTE · SCHEMA"
    elif name == "diary86":
        for q in range(3): d.rectangle([P(.14 + q * .04, .5 - q * .14), P(.86 - q * .04, .66 - q * .14)], fill=[(90, 60, 50, 255), (60, 70, 90, 255), (80, 90, 60, 255)][q], outline=INK, width=lw)
        d.rectangle([P(.2, .7), P(.8, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .76), "GIORNO PER GIORNO", font=fm(.04), fill=INK, anchor="mm"); d.text(P(.5, .84), "€ ...  $ ...", font=fm(.045), fill=RD, anchor="mm")
        lab = "UNA SPECIE DI DIARIO · RICOSTRUZIONE"
    elif name == "facsim86":
        for q in range(8):
            x = .08 + (q % 4) * .22; y = .2 + (q // 4) * .34
            d.rectangle([P(x, y), P(x + .16, y + .26)], fill=(150, 80, 60, 255), outline=INK, width=lw)
            d.text(P(x + .08, y + .13), str(q + 1), font=f(.06), fill=GD, anchor="mm")
        lab = "8 COPIE IN FACSIMILE"
    elif name == "hours86":
        _book(d, P, lw, .28, .16, .72, .82, col=(60, 70, 110, 255), clasp=True); d.text(P(.5, .3), "HORAE", font=font(SERIF, int(S * .06)), fill=GD, anchor="mm"); lab = "IL LIBRO D'ORE · SCHEMA"
    elif name == "keys86":
        for q in range(4):
            x = .2 + q * .17
            d.ellipse([P(x - .06, .18), P(x + .06, .3)], outline=GD, width=lw * 2)
            d.line([P(x, .3), P(x, .7)], fill=GD, width=lw * 3); d.line([P(x, .62), P(x + .05, .62)], fill=GD, width=lw * 3); d.line([P(x, .68), P(x + .04, .68)], fill=GD, width=lw * 3)
        d.line([P(.1, .14), P(.9, .14)], fill=STEEL, width=lw * 2); lab = "CHIAVI DELLA CATTEDRALE"
    elif name == "docs86":
        for q in range(4): d.rectangle([P(.16 + q * .05, .16 + q * .05), P(.66 + q * .05, .76 + q * .05)], fill=PAP, outline=INK, width=lw)
        d.text(P(.56, .5), "RISERVATO", font=f(.07), fill=RD, anchor="mm"); lab = "CARTE SUL CLERO · RICOSTRUZIONE"
    elif name == "music86":
        d.rectangle([P(.08, .2), P(.92, .8)], fill=PARCH, outline=INK, width=lw)
        for v in range(3):
            y0 = .28 + v * .17
            for z in range(4): d.line([P(.12, y0 + z * .025), P(.88, y0 + z * .025)], fill=RD, width=max(1, lw // 2))
            for z in range(9): d.rectangle([P(.16 + z * .08, y0 + ((z + v) % 4) * .022), P(.19 + z * .08, y0 + ((z + v) % 4) * .022 + .02)], fill=INK)
        d.text(P(.5, .88), "3 VOCI", font=f(.07), fill=GD, anchor="mm"); lab = "SCHEMA · NON LA PARTITURA"
    elif name == "pope86":
        d.rectangle([P(.2, .1), P(.8, .88)], fill=PARCH, outline=INK, width=lw)
        d.polygon([P(.42, .3), P(.5, .14), P(.58, .3)], fill=GD, outline=INK)
        for q in range(7): d.line([P(.26, .38 + q * .06), P(.74, .38 + q * .06)], fill=(110, 90, 70, 255), width=lw)
        d.text(P(.5, .58), "FALSA", font=f(.12), fill=(200, 40, 30, 190), anchor="mm"); lab = "LA LETTERA «DI CALLISTO II»"
    elif name == "charles86":
        d.rectangle([P(0, 0), P(1, .9)], fill=(20, 26, 50, 255))
        for q in range(40):
            x = (q * 37 % 100) / 100; y = .1 + .6 * x + ((q * 13 % 10) - 5) / 60
            d.ellipse([P(x - .006, y - .006), P(x + .006, y + .006)], fill=PAP)
        d.polygon([P(.3, .72), P(.34, .62), P(.4, .7), P(.46, .6), P(.52, .7), P(.58, .62), P(.62, .72)], fill=GD, outline=INK)
        d.rectangle([P(.3, .72), P(.62, .78)], fill=GD, outline=INK); lab = "CARLO MAGNO E LA VIA LATTEA"
    elif name == "court86":
        d.rectangle([P(.1, .3), P(.9, .86)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.06, .3), P(.5, .1), P(.94, .3)], fill=STONE, outline=INK)
        for q in range(5): d.rectangle([P(.16 + q * .15, .36), P(.22 + q * .15, .8)], fill=(210, 200, 180, 255), outline=INK)
        d.text(P(.5, .23), "AUDIENCIA", font=f(.05), fill=INK, anchor="mm"); lab = "A CORUÑA · SEZIONE DI SANTIAGO · SCHEMA"
    elif name == "supremo86":
        d.rectangle([P(.1, .3), P(.9, .86)], fill=(200, 200, 205, 255), outline=INK, width=lw)
        d.polygon([P(.06, .3), P(.5, .1), P(.94, .3)], fill=(200, 200, 205, 255), outline=INK)
        for q in range(5): d.rectangle([P(.16 + q * .15, .36), P(.22 + q * .15, .8)], fill=WHT, outline=INK)
        d.text(P(.5, .23), "SUPREMO", font=f(.05), fill=INK, anchor="mm"); lab = "TRIBUNALE SUPREMO · MADRID · SCHEMA"
    elif name == "flats86":
        for q, (x, h) in enumerate([(.12, .6), (.54, .46)]):
            d.rectangle([P(x, .9 - h), P(x + .34, .9)], fill=[(200, 180, 150, 255), (170, 190, 200, 255)][q], outline=INK, width=lw)
            for r_ in range(int(h * 10)):
                for c in range(3): d.rectangle([P(x + .04 + c * .1, .9 - h + .04 + r_ * .1), P(x + .1 + c * .1, .9 - h + .09 + r_ * .1)], fill=(90, 110, 140, 255))
        d.text(P(.5, .12), "CONFISCATI", font=f(.07), fill=RD, anchor="mm"); lab = "DUE APPARTAMENTI · SCHEMA"
    elif name == "video86":
        d.rectangle([P(.08, .12), P(.92, .82)], fill=(30, 40, 36, 255), outline=INK, width=lw * 2)
        _man(d, P, lw, .5, .78, .5, body=(70, 80, 90, 200))
        d.rectangle([P(.6, .52), P(.7, .6)], fill=(120, 150, 110, 255), outline=INK)
        d.text(P(.2, .2), "REC ●", font=fm(.04), fill=RD, anchor="lm"); d.text(P(.88, .76), "UFFICIO", font=fm(.035), fill=(170, 200, 170, 255), anchor="rm")
        lab = "IL VIDEO CONTESTATO · SCHEMA"
    elif name == "roadblock86":
        d.rectangle([P(.06, .5), P(.94, .6)], fill=WHT, outline=INK, width=lw)
        for q in range(5): d.polygon([P(.06 + q * .18, .5), P(.14 + q * .18, .5), P(.08 + q * .18, .6), P(.0 + q * .18, .6)], fill=RD)
        for x in (.14, .86): d.rectangle([P(x - .02, .6), P(x + .02, .86)], fill=STEEL, outline=INK)
        d.ellipse([P(.42, .2), P(.58, .36)], fill=(60, 120, 220, 255), outline=INK); lab = "POSTI DI BLOCCO · SCHEMA"
    elif name == "insur86":
        d.rectangle([P(.2, .1), P(.8, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "POLIZZA", font=f(.07), fill=INK, anchor="mm")
        for q in range(5): d.line([P(.26, .34 + q * .07), P(.74, .34 + q * .07)], fill=(150, 140, 130, 255), width=lw)
        d.text(P(.5, .62), "NESSUNA", font=f(.13), fill=RD, anchor="mm"); lab = "IL CODICE NON ERA ASSICURATO"
    elif name == "family86":
        for j, (x, h, b) in enumerate([(.2, .62, BLU), (.42, .56, (150, 70, 90, 255)), (.64, .6, GRN), (.84, .52, (180, 120, 60, 255))]):
            _man(d, P, lw, x, .88, h, body=b)
        lab = "4 FERMATI · SAGOME"
    elif name == "years86":
        d.ellipse([P(.12, .12), P(.88, .88)], fill=(30, 28, 26, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .44), "850", font=f(.22), fill=GD, anchor="mm"); d.text(P(.5, .66), "ANNI", font=f(.09), fill=PAP, anchor="mm"); lab = None
    else:
        return None
    if lab: d.text(P(.5, .96), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c86[k] = out
    return out

_prev_icon_86 = fx.icon
def _icon_86(name, size, color=None):
    if isinstance(name, str):
        m = spic86(name, size)
        if m is not None: return m
    return _prev_icon_86(name, size, color)
fx.icon = _icon_86
for _m in (g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_86
    except Exception: pass
