# Elementi grafici del caso 094 (Louis Le Prince, Leeds 1888 - Digione 16 settembre 1890).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessun fotogramma originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("093-law", "092-bakerstreet", "091-tiara", "090-edalji", "079-hatton", "049-donazione", "048-rimet", "055-cavalli", "064-tavola-doria", "070-oro-troia", "065-mary-celeste"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g93 import *
import g93, fx, fi

WPL.update({"Metz": (6.18, 49.12), "Parigi": (2.35, 48.86), "Lipsia": (12.37, 51.34), "Leeds": (-1.55, 53.80), "Londra": (-0.13, 51.51),
            "New York": (-74.0, 40.71), "Washington": (-77.04, 38.91), "Chicago": (-87.63, 41.88), "Digione": (5.04, 47.32), "Bourges": (2.40, 47.08),
            "Bradford": (-1.75, 53.79), "Roundhay": (-1.50, 53.84), "Fire Island": (-73.1, 40.65), "Bonn": (7.10, 50.73), "Lione": (4.84, 45.76)})

_c94 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
NAVY = (36, 44, 78, 255); SKIN = (214, 178, 150, 255); COAT = (52, 50, 56, 255); GRN = (60, 110, 76, 255)
DARK = (34, 36, 42, 255); STONE = (196, 186, 166, 255); WATER = (60, 100, 130, 255); BRN = (110, 80, 56, 255); WOOD = (150, 104, 62, 255)
BRASS = (196, 160, 70, 255); SKY = (70, 90, 120, 255)


def _vict(d, P, lw, x, y, s, coat=COAT, hat=True, chops=True, dress=False, q=False, f=None, hair=(70, 54, 40, 255)):
    """sagoma vittoriana: uomo con cilindro e basette, oppure donna con abito lungo"""
    if dress:
        d.polygon([P(x - .2 * s, y + .98 * s), P(x - .07 * s, y + .4 * s), P(x + .07 * s, y + .4 * s), P(x + .2 * s, y + .98 * s)], fill=coat, outline=INK)
        d.ellipse([P(x - .09 * s, y + .12 * s), P(x + .09 * s, y + .36 * s)], fill=SKIN, outline=INK, width=lw)
        d.ellipse([P(x - .1 * s, y + .06 * s), P(x + .1 * s, y + .2 * s)], fill=hair, outline=INK, width=lw)
        d.ellipse([P(x - .05 * s, y + .0 * s), P(x + .05 * s, y + .1 * s)], fill=hair, outline=INK, width=lw)
    else:
        d.polygon([P(x - .14 * s, y + .98 * s), P(x - .12 * s, y + .4 * s), P(x + .12 * s, y + .4 * s), P(x + .14 * s, y + .98 * s)], fill=coat, outline=INK)
        d.line([P(x, y + .45 * s), P(x, y + .98 * s)], fill=INK, width=lw)
        d.ellipse([P(x - .085 * s, y + .14 * s), P(x + .085 * s, y + .38 * s)], fill=SKIN, outline=INK, width=lw)
        if chops:
            d.polygon([P(x - .085 * s, y + .22 * s), P(x - .05 * s, y + .22 * s), P(x - .04 * s, y + .36 * s), P(x - .075 * s, y + .33 * s)], fill=hair)
            d.polygon([P(x + .085 * s, y + .22 * s), P(x + .05 * s, y + .22 * s), P(x + .04 * s, y + .36 * s), P(x + .075 * s, y + .33 * s)], fill=hair)
        if hat:
            d.rectangle([P(x - .075 * s, y + .0 * s), P(x + .075 * s, y + .16 * s)], fill=INK)
            d.rectangle([P(x - .12 * s, y + .14 * s), P(x + .12 * s, y + .17 * s)], fill=INK)
        d.polygon([P(x - .03 * s, y + .4 * s), P(x + .03 * s, y + .4 * s), P(x, y + .48 * s)], fill=PAP, outline=INK)
    if q and f is not None:
        d.text(P(x + .25 * s, y + .2 * s), "?", font=f, fill=GD, anchor="mm")


def _strip(d, P, lw, x0, y0, x1, y1, n=4, hl=-1, faded=False):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=(30, 26, 22, 255), outline=INK, width=lw)
    h = y1 - y0; fw = (x1 - x0) / n
    for k in range(int((x1 - x0) / .04)):
        xx = x0 + .01 + k * .04
        d.rectangle([P(xx, y0 + h * .05), P(xx + .018, y0 + h * .13)], fill=(220, 210, 190, 255))
        d.rectangle([P(xx, y1 - h * .13), P(xx + .018, y1 - h * .05)], fill=(220, 210, 190, 255))
    for k in range(n):
        a = x0 + k * fw + fw * .08; b = x0 + (k + 1) * fw - fw * .08
        col = (190, 170, 120, 255) if not faded else (110, 100, 80, 255)
        d.rectangle([P(a, y0 + h * .2), P(b, y1 - h * .2)], fill=col, outline=(RD if k == hl else INK), width=(lw * 2 if k == hl else lw))
        # sagomina che cammina in ogni fotogramma (posizione che cambia = movimento)
        cx = a + (b - a) * (.3 + .4 * k / max(1, n - 1)); cy = y0 + h * .5
        d.ellipse([P(cx - .012, cy - .06), P(cx + .012, cy - .035)], fill=INK)
        d.line([P(cx, cy - .035), P(cx, cy + .02)], fill=INK, width=lw)
        st = .02 * (1 if k % 2 else -1)
        d.line([P(cx, cy + .02), P(cx - st, cy + .07)], fill=INK, width=lw)
        d.line([P(cx, cy + .02), P(cx + st, cy + .07)], fill=INK, width=lw)


def spic94(name, size):
    k = (name, size)
    if k in _c94: return _c94[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name in ("lp94", "lp94_q"):
        _vict(d, P, lw, .5, .05, .9, q=(name == "lp94_q"), f=f(.3))
        lab = "LOUIS LE PRINCE · SAGOMA"
    elif name == "lizzie94":
        _vict(d, P, lw, .5, .06, .88, coat=(96, 50, 70, 255), dress=True)
        d.rectangle([P(.66, .5), P(.86, .74)], fill=PAP, outline=INK, width=lw); d.line([P(.7, .7), P(.82, .54)], fill=BRN, width=lw * 2)
        lab = "LIZZIE WHITLEY · SAGOMA"
    elif name == "adolphe94":
        _vict(d, P, lw, .5, .1, .82, coat=NAVY, hat=False, chops=False)
        lab = "ADOLPHE · SAGOMA"
    elif name == "albert94":
        _vict(d, P, lw, .5, .08, .86, coat=(80, 70, 60, 255), hat=True, chops=False)
        lab = "IL FRATELLO ALBERT · SAGOMA"
    elif name in ("edison94", "edison94_q"):
        _vict(d, P, lw, .42, .1, .82, coat=(70, 70, 76, 255), hat=False, chops=False, q=(name == "edison94_q"), f=f(.3))
        d.ellipse([P(.66, .14), P(.86, .36)], fill=(250, 230, 120, 255), outline=INK, width=lw)
        d.rectangle([P(.72, .36), P(.8, .44)], fill=GRY, outline=INK, width=lw)
        lab = "EDISON · SAGOMA"
    elif name == "daguerre94":
        d.rectangle([P(.22, .3), P(.78, .72)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.42, .36), P(.58, .66)], fill=BRASS, outline=INK, width=lw)
        d.ellipse([P(.44, .44), P(.56, .58)], fill=DARK, outline=INK, width=lw)
        for x in (.28, .72): d.line([P(x, .72), P(x - .06 if x < .5 else x + .06, .92)], fill=WOOD, width=lw * 3)
        lab = "DAGHERROTIPO · SCHEMA"
    elif name == "foundry94":
        d.rectangle([P(.14, .4), P(.86, .82)], fill=(120, 70, 50, 255), outline=INK, width=lw)
        d.polygon([P(.14, .4), P(.32, .26), P(.32, .4), P(.5, .26), P(.5, .4), P(.68, .26), P(.68, .4)], fill=(140, 84, 60, 255), outline=INK)
        d.rectangle([P(.74, .12), P(.82, .4)], fill=(100, 60, 44, 255), outline=INK, width=lw)
        for j in range(3): d.ellipse([P(.72 + j * .03, .02 + j * .02), P(.84 + j * .03, .1 + j * .02)], fill=(160, 160, 166, 160))
        d.ellipse([P(.38, .52), P(.62, .76)], fill=BRASS, outline=INK, width=lw); d.line([P(.5, .52), P(.5, .44)], fill=INK, width=lw * 3)
        lab = "FONDERIA · LEEDS · SCHEMA"
    elif name == "plate94":
        d.ellipse([P(.12, .14), P(.88, .86)], fill=(240, 236, 226, 255), outline=INK, width=lw)
        d.ellipse([P(.24, .26), P(.76, .74)], outline=(70, 110, 160, 255), width=lw * 2)
        d.ellipse([P(.42, .34), P(.58, .5)], fill=(150, 120, 100, 255)); d.polygon([P(.36, .68), P(.42, .5), P(.58, .5), P(.64, .68)], fill=(150, 120, 100, 255))
        lab = "FOTO SU CERAMICA · SCHEMA"
    elif name == "school94":
        d.rectangle([P(.16, .3), P(.84, .82)], fill=(170, 120, 90, 255), outline=INK, width=lw)
        d.polygon([P(.12, .3), P(.5, .12), P(.88, .3)], fill=(120, 70, 50, 255), outline=INK)
        for x in (.24, .42, .6): d.rectangle([P(x, .42), P(x + .12, .58)], fill=(230, 210, 140, 255), outline=INK)
        d.rectangle([P(.44, .64), P(.56, .82)], fill=BRN, outline=INK)
        d.rectangle([P(.6, .62), P(.8, .78)], fill=PAP, outline=INK, width=lw); d.line([P(.64, .74), P(.76, .66)], fill=RD, width=lw * 2)
        lab = "SCUOLA D'ARTE · PARK SQUARE"
    elif name == "panorama94":
        d.ellipse([P(.1, .5), P(.9, .86)], fill=(90, 80, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .26), P(.9, .68)], fill=(170, 190, 200, 255))
        d.polygon([P(.1, .56), P(.3, .44), P(.5, .54), P(.7, .4), P(.9, .52), P(.9, .68), P(.1, .68)], fill=(110, 130, 90, 255))
        for x in (.24, .4, .56, .72): d.line([P(x, .6), P(x + .02, .5)], fill=INK, width=lw); d.ellipse([P(x + .005, .46), P(x + .035, .5)], fill=INK)
        d.polygon([P(.08, .26), P(.5, .1), P(.92, .26)], fill=(130, 60, 50, 255), outline=INK)
        lab = "PANORAMA DIPINTO · SCHEMA"
    elif name == "lens16_94":
        d.rectangle([P(.14, .2), P(.86, .8)], fill=WOOD, outline=INK, width=lw * 2)
        for r in range(4):
            for c in range(4):
                x = .26 + c * .16; y = .3 + r * .14
                d.ellipse([P(x - .055, y - .055), P(x + .055, y + .055)], fill=BRASS, outline=INK, width=lw)
                d.ellipse([P(x - .03, y - .03), P(x + .03, y + .03)], fill=DARK)
        lab = "CAMERA A 16 OBIETTIVI · SCHEMA"
    elif name in ("lens1_94", "lens1_94_q"):
        d.rectangle([P(.2, .26), P(.72, .7)], fill=WOOD, outline=INK, width=lw * 2)
        d.rectangle([P(.72, .38), P(.84, .58)], fill=BRASS, outline=INK, width=lw)
        d.ellipse([P(.8, .4), P(.9, .56)], fill=DARK, outline=INK, width=lw)
        d.ellipse([P(.26, .1), P(.44, .28)], outline=INK, fill=(60, 56, 54, 255), width=lw); d.ellipse([P(.48, .1), P(.66, .28)], outline=INK, fill=(60, 56, 54, 255), width=lw)
        d.line([P(.2, .5), P(.08, .44)], fill=INK, width=lw * 2); d.ellipse([P(.04, .4), P(.1, .48)], fill=BRASS)
        for x in (.3, .62): d.line([P(x, .7), P(x - .08 if x < .5 else x + .08, .92)], fill=WOOD, width=lw * 3)
        if name == "lens1_94_q": d.text(P(.86, .2), "?", font=f(.24), fill=GD, anchor="mm")
        lab = "CAMERA A UN OBIETTIVO · SCHEMA"
    elif name in ("film94", "film94_old"):
        _strip(d, P, lw, .04, .32, .96, .68, n=4, hl=(2 if name == "film94" else -1), faded=(name == "film94_old"))
        lab = "FOTOGRAMMI · RICOSTRUZIONE" if name == "film94" else "FOTOGRAMMI PERDUTI · SCHEMA"
    elif name == "garden94":
        d.rectangle([P(.06, .16), P(.94, .84)], fill=(90, 130, 80, 255), outline=INK, width=lw)
        d.rectangle([P(.06, .16), P(.94, .38)], fill=(150, 130, 110, 255))
        for x in (.1, .3, .5, .7): d.rectangle([P(x, .18), P(x + .16, .36)], outline=INK, width=lw)
        d.ellipse([P(.06, .56), P(.94, .9)], fill=(120, 150, 90, 255))
        for j, (x, c) in enumerate([(.24, (60, 60, 70, 255)), (.42, (90, 50, 70, 255)), (.6, (40, 50, 80, 255)), (.78, (110, 60, 60, 255))]):
            _vict(d, P, lw, x, .38 + .02 * (j % 2), .4, coat=c, hat=False, chops=False, dress=(j in (1, 3)))
        lab = "GIARDINO DI ROUNDHAY · 1888 · SCHEMA"
    elif name == "bridge94":
        d.rectangle([P(.04, .62), P(.96, .9)], fill=WATER)
        d.rectangle([P(.04, .5), P(.96, .58)], fill=STONE, outline=INK, width=lw)
        for x in (.2, .5, .8): d.arc([P(x - .14, .52), P(x + .14, .8)], 180, 360, fill=INK, width=lw * 2)
        for x in (.04, .3, .62, .9): d.line([P(x, .5), P(x, .42)], fill=INK, width=lw)
        d.line([P(.04, .42), P(.96, .42)], fill=INK, width=lw)
        d.rectangle([P(.2, .34), P(.34, .48)], fill=(70, 50, 40, 255), outline=INK, width=lw); d.ellipse([P(.22, .44), P(.28, .5)], fill=INK); d.ellipse([P(.28, .44), P(.34, .5)], fill=INK)
        d.polygon([P(.36, .48), P(.38, .36), P(.44, .34), P(.46, .48)], fill=BRN)
        for x in (.58, .66, .76): d.ellipse([P(x, .34), P(x + .03, .37)], fill=INK); d.line([P(x + .015, .37), P(x + .015, .48)], fill=INK, width=lw)
        lab = "LEEDS BRIDGE · 1888 · SCHEMA"
    elif name == "accordion94":
        d.rectangle([P(.14, .34), P(.3, .7)], fill=(150, 40, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.7, .34), P(.86, .7)], fill=(150, 40, 40, 255), outline=INK, width=lw)
        for j in range(8):
            x = .3 + j * .05; d.polygon([P(x, .36), P(x + .025, .32), P(x + .05, .36), P(x + .05, .68), P(x + .025, .72), P(x, .68)], fill=(230, 220, 200, 255), outline=INK)
        for y in (.42, .5, .58): d.ellipse([P(.19, y), P(.24, y + .04)], fill=PAP)
        lab = "FISARMONICA · SCHEMA"
    elif name == "projector94":
        d.rectangle([P(.1, .4), P(.5, .72)], fill=(60, 60, 66, 255), outline=INK, width=lw)
        d.ellipse([P(.14, .14), P(.38, .38)], outline=INK, width=lw * 2); d.ellipse([P(.24, .24), P(.28, .28)], fill=INK)
        d.rectangle([P(.5, .5), P(.6, .62)], fill=BRASS, outline=INK)
        d.polygon([P(.6, .52), P(.94, .26), P(.94, .86), P(.6, .6)], fill=(250, 240, 180, 110))
        d.rectangle([P(.2, .44), P(.28, .52)], fill=(255, 240, 160, 255))
        lab = "PROIETTORE · 1889 · SCHEMA"
    elif name in ("patent94", "patent94_x"):
        d.rectangle([P(.2, .1), P(.8, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "PATENT", font=f(.09), fill=INK, anchor="mm")
        for j in range(6): d.line([P(.28, .32 + j * .07), P(.72, .32 + j * .07)], fill=GRY, width=lw)
        for c in range(4):
            x = .32 + c * .1; d.ellipse([P(x - .03, .76), P(x + .03, .82)], outline=INK, width=lw)
        d.ellipse([P(.6, .66), P(.76, .82)], fill=RD)
        if name == "patent94_x":
            d.line([P(.2, .1), P(.8, .9)], fill=RD, width=lw * 4); d.line([P(.8, .1), P(.2, .9)], fill=RD, width=lw * 4)
        lab = "BREVETTO · RICOSTRUZIONE"
    elif name == "mansion94":
        d.rectangle([P(.14, .36), P(.86, .82)], fill=(236, 230, 214, 255), outline=INK, width=lw)
        d.polygon([P(.28, .36), P(.5, .18), P(.72, .36)], fill=(220, 214, 200, 255), outline=INK, width=lw)
        for x in (.32, .42, .58, .68): d.rectangle([P(x - .02, .36), P(x + .02, .82)], fill=(250, 248, 240, 255), outline=INK)
        for x in (.18, .76): d.rectangle([P(x, .46), P(x + .06, .58)], fill=(80, 90, 110, 255), outline=INK)
        lab = "MORRIS-JUMEL MANSION · SCHEMA"
    elif name in ("station94", "station94_night"):
        night = name.endswith("night")
        d.rectangle([P(.0, .0), P(1, .8)], fill=((30, 34, 54, 255) if night else (170, 186, 200, 255)))
        d.rectangle([P(.1, .3), P(.9, .78)], fill=(190, 170, 140, 255), outline=INK, width=lw)
        d.polygon([P(.06, .3), P(.5, .14), P(.94, .3)], fill=(110, 70, 60, 255), outline=INK)
        d.ellipse([P(.42, .18), P(.58, .3)], fill=PAP, outline=INK, width=lw); d.line([P(.5, .24), P(.5, .2)], fill=INK, width=lw); d.line([P(.5, .24), P(.54, .24)], fill=INK, width=lw)
        for x in (.18, .38, .58, .78): d.rectangle([P(x - .05, .44), P(x + .05, .66)], fill=((240, 210, 120, 255) if night else (80, 90, 110, 255)), outline=INK)
        d.text(P(.5, .37), "DIJON", font=f(.06), fill=INK, anchor="mm")
        d.rectangle([P(0, .78), P(1, .84)], fill=GRY); d.line([P(0, .82), P(1, .82)], fill=INK, width=lw)
        lab = "STAZIONE DI DIGIONE · SCHEMA"
    elif name in ("seat94", "seat94_empty"):
        d.rectangle([P(.08, .14), P(.92, .86)], fill=(90, 60, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.16, .2), P(.84, .44)], fill=((40, 46, 70, 255)), outline=INK, width=lw)
        d.rectangle([P(.14, .5), P(.86, .82)], fill=(130, 40, 44, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .04), P(.8, .12)], fill=(60, 50, 44, 255))
        if name == "seat94":
            d.rectangle([P(.24, .02), P(.5, .14)], fill=(120, 100, 70, 255), outline=INK, width=lw)
        else:
            d.text(P(.5, .64), "?", font=f(.3), fill=GD, anchor="mm")
        lab = "SCOMPARTIMENTO · SCHEMA" if name == "seat94" else "IL POSTO VUOTO · SCHEMA"
    elif name in ("bag94", "bag94_q"):
        d.rectangle([P(.16, .34), P(.84, .8)], fill=BRN, outline=INK, width=lw * 2)
        d.arc([P(.38, .2), P(.62, .42)], 180, 360, fill=INK, width=lw * 3)
        d.line([P(.16, .52), P(.84, .52)], fill=INK, width=lw)
        for x in (.3, .7): d.rectangle([P(x - .03, .48), P(x + .03, .56)], fill=BRASS, outline=INK)
        if name == "bag94_q": d.text(P(.5, .67), "?", font=f(.2), fill=GD, anchor="mm")
        lab = "IL BAGAGLIO · SCHEMA"
    elif name == "river94":
        d.rectangle([P(.04, .2), P(.96, .84)], fill=(50, 56, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.04, .5), P(.96, .7)], fill=WATER)
        for j in range(5): d.arc([P(.1 + j * .17, .54), P(.22 + j * .17, .62)], 0, 180, fill=(140, 170, 200, 255), width=lw)
        d.rectangle([P(.6, .26), P(.88, .46)], fill=PAP, outline=INK, width=lw); d.text(P(.74, .36), "1890", font=f(.07), fill=INK, anchor="mm")
        lab = "LA SENNA · FOTO D'ARCHIVIO NON MOSTRATA"
    elif name == "court94":
        d.rectangle([P(.14, .4), P(.86, .82)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.1, .4), P(.5, .18), P(.9, .4)], fill=(176, 166, 146, 255), outline=INK, width=lw)
        for x in (.24, .4, .6, .76): d.rectangle([P(x - .03, .42), P(x + .03, .8)], fill=(214, 206, 190, 255), outline=INK)
        d.text(P(.5, .32), "NEW YORK", font=f(.05), fill=INK, anchor="mm")
        lab = "LA CAUSA DI NEW YORK · SCHEMA"
    elif name == "kineto94":
        d.rectangle([P(.3, .16), P(.7, .86)], fill=(110, 70, 44, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.38, .1), P(.62, .18)], fill=(60, 50, 44, 255), outline=INK)
        d.ellipse([P(.44, .11), P(.56, .17)], fill=DARK)
        d.rectangle([P(.36, .3), P(.64, .7)], fill=(140, 96, 60, 255), outline=INK)
        lab = "VISORE A MONETA · ANNI 1890 · SCHEMA"
    elif name == "plaque94":
        d.rounded_rectangle([P(.14, .2), P(.86, .8)], radius=int(S * .05), fill=(150, 110, 50, 255), outline=INK, width=lw * 2)
        d.text(P(.5, .36), "LOUIS", font=f(.08), fill=PAP, anchor="mm"); d.text(P(.5, .48), "LE PRINCE", font=f(.08), fill=PAP, anchor="mm")
        d.text(P(.5, .64), "1888", font=f(.08), fill=PAP, anchor="mm")
        lab = "TARGA · LEEDS · SCHEMA"
    elif name == "lumiere94":
        d.rectangle([P(.1, .2), P(.9, .7)], fill=(240, 236, 220, 255), outline=INK, width=lw * 2)
        d.polygon([P(.2, .62), P(.5, .4), P(.8, .62)], fill=GRY)
        d.rectangle([P(.56, .3), P(.82, .44)], fill=(40, 40, 46, 255)); d.ellipse([P(.6, .44), P(.66, .5)], fill=INK); d.ellipse([P(.74, .44), P(.8, .5)], fill=INK)
        for j in range(6): d.ellipse([P(.12 + j * .13, .76), P(.22 + j * .13, .9)], fill=(40, 40, 46, 255))
        lab = "PARIGI · DICEMBRE 1895 · SCHEMA"
    elif name in ("theory94",):
        for j, (x, y, t) in enumerate([(.28, .3, "?"), (.72, .3, "?"), (.28, .7, "?"), (.72, .7, "?")]):
            d.rectangle([P(x - .2, y - .16), P(x + .2, y + .16)], fill=PAP, outline=INK, width=lw)
            d.text(P(x, y), t, font=f(.16), fill=RD, anchor="mm")
        lab = "LE IPOTESI · SCHEMA"
    elif name == "clock94":
        d.ellipse([P(.18, .12), P(.82, .76)], fill=PAP, outline=INK, width=lw * 2)
        for j in range(12):
            a_ = j * math.pi / 6; d.line([P(.5 + .28 * math.sin(a_), .44 - .28 * math.cos(a_)), P(.5 + .31 * math.sin(a_), .44 - .31 * math.cos(a_))], fill=INK, width=lw)
        d.line([P(.5, .44), P(.5, .24)], fill=INK, width=lw * 2); d.line([P(.5, .44), P(.64, .5)], fill=RD, width=lw * 2)
        lab = "IL TEMPO · SCHEMA"
    elif name == "book94":
        d.rectangle([P(.3, .14), P(.7, .84)], fill=(90, 50, 40, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.34, .14), P(.7, .84)], outline=(140, 96, 60, 255), width=lw)
        d.rectangle([P(.38, .3), P(.64, .44)], fill=PAP, outline=INK, width=lw)
        for j in range(3): d.line([P(.41, .34 + j * .03), P(.61, .34 + j * .03)], fill=GRY, width=lw)
        lab = "LIBRO · SCHEMA"
    elif name == "ship94":
        d.polygon([P(.1, .6), P(.9, .6), P(.8, .76), P(.2, .76)], fill=(40, 40, 46, 255), outline=INK)
        d.rectangle([P(.3, .46), P(.7, .6)], fill=PAP, outline=INK, width=lw)
        for x in (.38, .52): d.rectangle([P(x, .3), P(x + .07, .46)], fill=RD, outline=INK, width=lw)
        for j in range(4): d.ellipse([P(.34 + j * .09, .5), P(.38 + j * .09, .54)], fill=INK)
        d.rectangle([P(0, .76), P(1, .82)], fill=WATER)
        lab = "VERSO NEW YORK · SCHEMA"
    elif name == "purse94":
        d.ellipse([P(.22, .3), P(.78, .82)], fill=BRN, outline=INK, width=lw * 2)
        d.rectangle([P(.36, .22), P(.64, .34)], fill=BRASS, outline=INK, width=lw)
        d.text(P(.5, .58), "0", font=f(.2), fill=PAP, anchor="mm")
        lab = "DIFFICOLTÀ ECONOMICHE · SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c94[k] = out
    return out


_prev_icon_94 = fx.icon
def _icon_94(name, size, color=None):
    if isinstance(name, str):
        m = spic94(name, size)
        if m is not None: return m
    return _prev_icon_94(name, size, color)
fx.icon = _icon_94
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_94
        except Exception: pass
