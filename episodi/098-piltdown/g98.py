# Elementi grafici del caso 098 (la beffa dell'uomo di Piltdown, Sussex 1908/1912 - Londra 1953 - studio 2016).
# Tutto disegnato da codice: persone come SAGOME, ossa e oggetti come SCHEMI. Nessuna foto, nessun logo reale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "097-bancorio"))
sys.path.insert(0, os.path.join(HERE, "..", "096-whitney"))
from g97 import *
import g97, fx, fi

WPL.update({"Piltdown": (0.05, 50.985), "Londra": (-0.12, 51.51), "Uckfield": (0.10, 50.97), "Lewes": (0.01, 50.87), "Brighton": (-0.14, 50.83),
            "Sheffield Park": (0.02, 51.0), "Crowborough": (0.16, 51.06), "Heidelberg": (8.69, 49.40), "Oxford": (-1.26, 51.75),
            "Giava": (110.4, -7.5), "Taung": (24.78, -27.53), "Sarawak": (110.3, 1.6), "Pechino": (116.4, 39.9), "Parigi": (2.35, 48.86),
            "Liverpool": (-2.98, 53.41), "Canterbury": (1.08, 51.28), "Cambridge UK": (0.12, 52.2), "Mauer": (8.80, 49.33), "Tunisi": (10.18, 36.8), "Malta": (14.45, 35.9), "Washington": (-77.04, 38.9)})

_c98 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
BONE = (196, 160, 110, 255); BONED = (140, 100, 60, 255); BONEL = (226, 206, 170, 255); DARK = (34, 36, 42, 255); WHT = (240, 238, 232, 255)
GRAV = (150, 118, 76, 255); EARTH = (96, 74, 54, 255); GRASS = (80, 110, 60, 255); BLU = (60, 110, 190, 255); GRN = (90, 160, 90, 255)
STONE = (180, 176, 166, 255); WOOD = (150, 104, 62, 255)


def _skull(d, P, cx, cy, r, lw, frag=True, col=BONE):
    """calotta cranica vista di lato, a frammenti"""
    box = [P(cx - r, cy - r * .8), P(cx + r, cy + r * .8)]
    d.pieslice(box, 180, 360, fill=col, outline=INK, width=lw)
    d.line([P(cx - r, cy), P(cx + r, cy)], fill=INK, width=lw)
    if frag:
        for (a0, a1) in [(200, 235), (250, 290), (300, 330)]:
            x0, y0 = cx + r * math.cos(math.radians(a0)) * .98, cy + r * .8 * math.sin(math.radians(a0)) * .98
            x1, y1 = cx + r * .3 * math.cos(math.radians(a1)), cy + r * .25 * math.sin(math.radians(a1))
            d.line([P(x0, y0), P(x1, y1), P(cx + (x1 - cx) * .2, cy - .01)], fill=BONED, width=lw)


def _jaw(d, P, x, y, s, lw, col=BONED, teeth=2):
    """mandibola scimmiesca vista di lato: x,y angolo in alto a sinistra, s scala"""
    pts = [(x, y), (x + .1 * s, y), (x + .14 * s, y + .12 * s), (x + .62 * s, y + .14 * s), (x + .66 * s, y + .06 * s),
           (x + .7 * s, y + .08 * s), (x + .66 * s, y + .3 * s), (x + .1 * s, y + .3 * s), (x - .02 * s, y + .22 * s)]
    d.polygon([P(a, b) for a, b in pts], fill=col, outline=INK)
    for j in range(teeth):
        tx = x + .2 * s + j * .12 * s
        d.rectangle([P(tx, y + .06 * s), P(tx + .1 * s, y + .14 * s)], fill=BONEL, outline=INK, width=lw)


def spic98(name, size):
    k = (name, size)
    if k in _c98: return _c98[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name == "skull98":
        _skull(d, P, .5, .62, .36, lw)
        lab = "FRAMMENTI DI CRANIO · SCHEMA"
    elif name == "skullw98":
        _skull(d, P, .5, .62, .36, lw, col=BONEL)
        d.text(P(.5, .5), "UMANO", font=f(.08), fill=INK, anchor="mm")
        d.text(P(.5, .72), "≈ MEDIOEVO", font=f(.07), fill=RD, anchor="mm")
        lab = "IL CRANIO · RICOSTRUZIONE"
    elif name == "jaw98":
        _jaw(d, P, .15, .35, 1.0, lw)
        lab = "LA MANDIBOLA · SCHEMA"
    elif name == "jawo98":
        _jaw(d, P, .15, .35, 1.0, lw)
        d.text(P(.47, .22), "ORANGO", font=f(.12), fill=RD, anchor="mm")
        lab = "MANDIBOLA DI ORANGO · SCHEMA"
    elif name == "tooth98":
        d.polygon([P(.5, .12), P(.66, .4), P(.62, .56), P(.38, .56), P(.34, .4)], fill=BONEL, outline=INK)
        d.polygon([P(.38, .56), P(.62, .56), P(.56, .88), P(.5, .9), P(.44, .88)], fill=BONE, outline=INK)
        lab = "IL CANINO · 1913 · SCHEMA"
    elif name == "toothf98":
        d.polygon([P(.38, .26), P(.62, .26), P(.62, .56), P(.38, .56)], fill=BONEL, outline=INK)
        d.polygon([P(.38, .56), P(.62, .56), P(.56, .88), P(.5, .9), P(.44, .88)], fill=BONE, outline=INK)
        for j in range(6):
            d.line([P(.36 + j * .05, .24), P(.42 + j * .05, .3)], fill=RD, width=lw)
        d.polygon([P(.62, .1), P(.92, .2), P(.9, .26), P(.6, .16)], fill=GRY, outline=INK)
        lab = "DENTE LIMATO · SCHEMA"
    elif name == "molar98":
        d.rounded_rectangle([P(.3, .24), P(.7, .56)], radius=int(S * .05), fill=BONEL, outline=INK, width=lw)
        d.polygon([P(.32, .56), P(.44, .56), P(.4, .86)], fill=BONE, outline=INK)
        d.polygon([P(.56, .56), P(.68, .56), P(.62, .86)], fill=BONE, outline=INK)
        lab = "IL MOLARE · 1915 · SCHEMA"
    elif name == "bat98":
        d.polygon([P(.14, .44), P(.82, .3), P(.9, .4), P(.84, .56), P(.16, .64)], fill=BONE, outline=INK)
        for j in range(5):
            d.line([P(.25 + j * .12, .42 - j * .02), P(.26 + j * .12, .6 - j * .02)], fill=BONED, width=lw)
        d.text(P(.5, .78), "≈ 40 CM?", font=f(.06), fill=PAP, anchor="mm") if False else None
        lab = "LA «MAZZA DA CRICKET» · 1914"
    elif name == "pit98":
        d.rectangle([P(.05, .3), P(.95, .9)], fill=EARTH, outline=INK, width=lw)
        d.rectangle([P(.05, .3), P(.95, .38)], fill=GRASS)
        d.rectangle([P(.05, .55), P(.95, .75)], fill=GRAV)
        import random
        r = random.Random(3)
        for _ in range(60):
            x, y = r.uniform(.08, .92), r.uniform(.57, .73); q = r.uniform(.008, .02)
            d.ellipse([P(x - q, y - q), P(x + q, y + q)], fill=(110, 86, 56, 255))
        d.text(P(.5, .65), "GHIAIA", font=f(.07), fill=PAP, anchor="mm")
        lab = "LA CAVA DI GHIAIA · SCHEMA"
    elif name == "letter98":
        d.rectangle([P(.16, .12), P(.84, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "FEBBRAIO 1912", font=f(.06), fill=INK, anchor="mm")
        fh = font(SERIF, int(S * .05))
        for j, t in enumerate(["Caro Woodward,", "ho trovato un", "pezzo di cranio", "umano molto", "spesso..."]):
            d.text(P(.22, .32 + j * .1), t, font=fh, fill=(30, 40, 90, 255), anchor="lm")
        lab = "LA LETTERA · RICOSTRUZIONE"
    elif name == "society98":
        d.rectangle([P(.1, .36), P(.9, .86)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.06, .36), P(.5, .14), P(.94, .36)], fill=(160, 156, 146, 255), outline=INK)
        for x in (.2, .35, .5, .65, .8):
            d.rectangle([P(x - .03, .4), P(x + .03, .82)], fill=WHT, outline=INK, width=lw)
        d.text(P(.5, .28), "18 · XII · 1912", font=f(.06), fill=INK, anchor="mm")
        lab = "SOCIETÀ GEOLOGICA · LONDRA"
    elif name == "tube98":
        d.rounded_rectangle([P(.4, .12), P(.6, .86)], radius=int(S * .09), fill=(220, 230, 240, 255), outline=INK, width=lw)
        d.rectangle([P(.41, .5), P(.59, .84)], fill=(120, 190, 120, 255))
        d.text(P(.5, .3), "F", font=f(.14), fill=INK, anchor="mm")
        lab = "TEST DEL FLUORO · 1949"
    elif name == "stain98":
        d.rectangle([P(.12, .5), P(.6, .86)], fill=(120, 80, 40, 255), outline=INK, width=lw)
        d.text(P(.36, .68), "TINTA", font=f(.07), fill=PAP, anchor="mm")
        d.line([P(.55, .45), P(.85, .14)], fill=WOOD, width=lw * 4)
        d.polygon([P(.48, .5), P(.58, .4), P(.64, .46), P(.54, .56)], fill=(110, 70, 36, 255), outline=INK)
        lab = "OSSA COLORATE · SCHEMA"
    elif name == "orang98":
        d.ellipse([P(.2, .18), P(.8, .84)], fill=(170, 90, 40, 255), outline=INK, width=lw)
        d.ellipse([P(.3, .4), P(.7, .8)], fill=(210, 150, 110, 255), outline=INK, width=lw)
        for x in (.4, .6):
            d.ellipse([P(x - .04, .48), P(x + .04, .56)], fill=INK)
        d.line([P(.3, .42), P(.7, .42)], fill=(120, 60, 30, 255), width=lw * 3)
        d.line([P(.42, .7), P(.58, .7)], fill=INK, width=lw)
        lab = "ORANGO DEL BORNEO · SAGOMA"
    elif name == "dna98":
        for j in range(40):
            y = .12 + j * .019; a_ = j * .45
            x1, x2 = .5 + .2 * math.sin(a_), .5 - .2 * math.sin(a_)
            d.ellipse([P(x1 - .015, y - .015), P(x1 + .015, y + .015)], fill=BLU)
            d.ellipse([P(x2 - .015, y - .015), P(x2 + .015, y + .015)], fill=RD)
            if j % 3 == 0: d.line([P(x1, y), P(x2, y)], fill=GRY, width=lw)
        lab = "DNA · 2016"
    elif name == "ct98":
        d.ellipse([P(.14, .14), P(.86, .86)], fill=(220, 222, 226, 255), outline=INK, width=lw)
        d.ellipse([P(.32, .32), P(.68, .68)], fill=DARK, outline=INK, width=lw)
        d.rectangle([P(.05, .5), P(.95, .58)], fill=(180, 184, 190, 255), outline=INK, width=lw)
        lab = "TAC · 2016 · SCHEMA"
    elif name == "putty98":
        d.ellipse([P(.18, .3), P(.82, .74)], fill=BONE, outline=INK, width=lw)
        for (x, y) in [(.34, .46), (.5, .56), (.64, .44), (.44, .62)]:
            d.ellipse([P(x - .04, y - .04), P(x + .04, y + .04)], fill=(110, 86, 56, 255), outline=INK)
        d.rectangle([P(.56, .58), P(.74, .66)], fill=(210, 200, 120, 255), outline=INK)
        d.text(P(.5, .18), "GHIAIA + STUCCO", font=f(.07), fill=RD, anchor="mm")
        lab = "DENTRO LE OSSA · SCHEMA"
    elif name == "memorial98":
        d.rectangle([P(.05, .82), P(.95, .9)], fill=GRASS)
        d.polygon([P(.36, .82), P(.4, .2), P(.6, .2), P(.64, .82)], fill=STONE, outline=INK)
        d.text(P(.5, .4), "1938", font=f(.08), fill=INK, anchor="mm")
        lab = "IL MONUMENTO · SCHEMA"
    elif name == "flint98":
        d.polygon([P(.5, .14), P(.72, .4), P(.66, .82), P(.34, .82), P(.28, .4)], fill=(120, 110, 100, 255), outline=INK)
        for j in range(4):
            d.line([P(.36 + j * .07, .3 + j * .1), P(.58 + j * .03, .34 + j * .1)], fill=(80, 74, 68, 255), width=lw)
        lab = "SELCI · SCHEMA"
    elif name == "fossils98":
        for (x, y, w_) in [(.28, .45, .16), (.62, .4, .2), (.45, .72, .14)]:
            d.rounded_rectangle([P(x - w_ / 2, y - w_ / 2), P(x + w_ / 2, y + w_ / 2)], radius=int(S * .03), fill=BONED, outline=INK, width=lw)
            d.line([P(x - w_ / 3, y), P(x + w_ / 3, y)], fill=BONEL, width=lw)
        lab = "DENTI DI ANIMALI · SCHEMA"
    elif name == "cast98":
        d.rectangle([P(.12, .3), P(.88, .82)], fill=(230, 230, 226, 255), outline=INK, width=lw)
        _skull(d, P, .5, .62, .24, lw, frag=False, col=WHT)
        d.text(P(.5, .22), "CALCO IN GESSO", font=f(.07), fill=PAP, anchor="mm")
        lab = "SI STUDIAVANO I CALCHI"
    elif name == "tree98":
        d.line([P(.5, .9), P(.5, .5)], fill=WOOD, width=lw * 3)
        for (x, y) in [(.24, .2), (.5, .14), (.76, .2)]:
            d.line([P(.5, .55), P(x, y + .06)], fill=WOOD, width=lw * 2)
            d.ellipse([P(x - .06, y - .02), P(x + .06, y + .1)], fill=GRN, outline=INK, width=lw)
        d.text(P(.5, .4), "?", font=f(.16), fill=RD, anchor="mm")
        lab = "L'ALBERO DELL'EVOLUZIONE"
    elif name == "taung98":
        _skull(d, P, .5, .58, .26, lw, frag=False, col=BONEL)
        d.text(P(.5, .82), "AFRICA · ANNI '20", font=f(.07), fill=PAP, anchor="mm")
        lab = "IL CRANIO DI TAUNG · SCHEMA"
    elif name == "heidel98":
        _jaw(d, P, .2, .35, .9, lw, col=(150, 130, 100, 255), teeth=3)
        d.text(P(.5, .24), "GERMANIA · 1907", font=f(.07), fill=PAP, anchor="mm")
        lab = "LA MANDIBOLA DI HEIDELBERG"
    elif name == "chest98":
        d.rectangle([P(.12, .4), P(.88, .82)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.12, .3), P(.88, .42)], fill=(130, 90, 54, 255), outline=INK, width=lw)
        d.rectangle([P(.46, .38), P(.54, .5)], fill=GD, outline=INK)
        lab = "UN BAULE AL MUSEO · SCHEMA"
    elif name == "pipe98":
        d.text(P(.5, .4), "?", font=f(.4), fill=RD, anchor="mm")
        d.text(P(.5, .78), "+20 NOMI", font=f(.1), fill=PAP, anchor="mm")
        lab = "I SOSPETTATI"
    elif name == "manor98":
        d.rectangle([P(.1, .4), P(.9, .82)], fill=(170, 120, 90, 255), outline=INK, width=lw)
        d.polygon([P(.06, .4), P(.5, .14), P(.94, .4)], fill=(90, 70, 60, 255), outline=INK)
        for x in (.22, .4, .6, .78):
            d.rectangle([P(x - .05, .5), P(x + .05, .62)], fill=(150, 180, 200, 255), outline=INK, width=lw)
        d.rectangle([P(.45, .66), P(.55, .82)], fill=DARK)
        lab = "BARKHAM MANOR · SCHEMA"
    elif name == "museum98":
        d.rectangle([P(.08, .38), P(.92, .86)], fill=(190, 170, 150, 255), outline=INK, width=lw)
        for x in (.2, .35, .5, .65, .8):
            d.polygon([P(x - .05, .86), P(x - .05, .5), P(x, .4), P(x + .05, .5), P(x + .05, .86)], fill=(160, 140, 120, 255), outline=INK)
        d.polygon([P(.4, .38), P(.5, .16), P(.6, .38)], fill=(150, 130, 110, 255), outline=INK)
        lab = "MUSEO DI STORIA NATURALE · LONDRA"
    elif name == "nobone98":
        _skull(d, P, .5, .62, .3, lw)
        d.line([P(.15, .2), P(.85, .9)], fill=RD, width=lw * 4); d.line([P(.85, .2), P(.15, .9)], fill=RD, width=lw * 4)
        lab = "1917-1953: NESSUN ALTRO FOSSILE"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c98[k] = out
    return out


def plan98_img(n, W_=1400, H_=640):
    """SCENOGRAFIA PRINCIPALE: il «puzzle» di Piltdown, la tavola di ricostruzione che si riempie e poi si smonta.
    0 sagoma vuota · 1 cranio · 2 mandibola · 3 ricostruzione 500.000 anni · 4 canino · 5 mazza · 6 Piltdown II · 7 fluoro · 8 rivelazione · 9 2016"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    S = W_ / 1400.; P = lambda x, y: (x * S, y * S); lw = max(2, int(3 * S))
    fo = font(OSW, int(30 * S), 700); fs = font(COURR, int(20 * S)); fb = font(OSW, int(44 * S), 700)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    d.rectangle([P(40, 60), P(860, 600)], fill=(44, 50, 58, 255), outline=(90, 96, 104, 255), width=lw)
    # sagoma tratteggiata della testa
    cx, cy = 430, 300
    for a in range(0, 360, 8):
        x0, y0 = cx + 250 * math.cos(math.radians(a)), cy + 200 * math.sin(math.radians(a))
        x1, y1 = cx + 250 * math.cos(math.radians(a + 4)), cy + 200 * math.sin(math.radians(a + 4))
        d.line([P(x0, y0), P(x1, y1)], fill=(110, 116, 124, 255), width=lw)
    Q = lambda a, b: P(a, b)
    if n >= 1:
        col = (226, 206, 170, 255) if n >= 8 else BONE
        _skull(d, lambda a, b: P(a * 1000, b * 1000), .43, .3, .22, lw, col=col)
        lab = "CRANIO UMANO · ≈ MEDIOEVO" if n >= 8 else "CRANIO · 1908-1912"
        d.text(P(430, 115), lab, font=fo, fill=(RD if n >= 8 else PAP), anchor="mm")
    if n >= 2:
        _jaw(d, lambda a, b: P(a * 1000, b * 1000), .3, .36, .4, lw)
        lab = "MANDIBOLA DI ORANGO" if n >= 8 else "MANDIBOLA · 1912"
        d.text(P(430, 545), lab, font=fo, fill=(RD if n >= 8 else PAP), anchor="mm")
    if n >= 4:
        d.polygon([P(640, 380), P(660, 420), P(652, 450), P(628, 450), P(620, 420)], fill=BONEL, outline=INK)
        d.text(P(720, 470), "CANINO 1913", font=fs, fill=PAP, anchor="mm")
        if n >= 8: d.text(P(720, 500), "LIMATO E DIPINTO", font=fs, fill=RD, anchor="mm")
    # colonna destra: scheda
    d.rectangle([P(900, 60), P(1360, 600)], fill=(20, 18, 16, 255), outline=GD, width=lw)
    d.text(P(1130, 100), "EOANTHROPUS DAWSONI" if n >= 3 else "IL PUZZLE", font=fo, fill=GD, anchor="mm")
    rows = []
    if n >= 3: rows.append(("ETÀ DICHIARATA", "≈ 500.000 ANNI", 3))
    if n >= 5: rows.append(("«MAZZA DA CRICKET»", "1914", 5))
    if n >= 6: rows.append(("SECONDO SITO", "1915 · LUOGO SEGRETO", 6))
    if n >= 7: rows.append(("TEST DEL FLUORO", "≤ 50.000 ANNI", 7))
    if n >= 8: rows.append(("DENTI", "LIMATI", 8)); rows.append(("OSSA", "COLORATE", 8))
    if n >= 9: rows.append(("DNA 2016", "UN SOLO ORANGO", 9))
    for j, (a_, b_, k) in enumerate(rows):
        y = 160 + j * 62; c = RD if k == n else PAP
        d.text(P(925, y), a_, font=fs, fill=(170, 160, 140, 255), anchor="lm")
        d.text(P(1340, y + 24), b_, font=fo, fill=c, anchor="rm")
    if n >= 8:
        st = stamp_img("FALSO", size=int(70 * S), rot=-10); im.alpha_composite(st, (int(60 * S), int(400 * S)))
    d.text(P(20, 16), "SCHEMA", font=font(OSW, int(30 * S), 700), fill=GD, anchor="la")
    d.text(P(W_ / S - 20, 625), "ricostruzione grafica · forme semplificate · non in scala", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


def pit98_img(n, W_=1400, H_=640):
    """SCENOGRAFIA DEL LUOGO: sezione della cava di ghiaia vicino a Barkham Manor (schema, posizioni indicative)
    0 campo e villa · 1 strati · 2 operaio 1908 · 3 scavi 1912 · 4 canino 1913 · 5 mazza 1914 · 6 secondo sito · 7 monumento 1938 · 8 niente era di qui"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    S = W_ / 1400.; P = lambda x, y: (x * S, y * S); lw = max(2, int(3 * S))
    fo = font(OSW, int(28 * S), 700); fs = font(COURR, int(20 * S))
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    GY = 300
    d.rectangle([P(0, 60), P(1400, GY)], fill=(60, 80, 110, 255))
    d.rectangle([P(0, GY), P(1400, 640)], fill=EARTH)
    d.rectangle([P(0, GY), P(1400, GY + 20)], fill=GRASS)
    # villa
    d.rectangle([P(80, 170), P(320, GY)], fill=(170, 120, 90, 255), outline=INK, width=lw)
    d.polygon([P(60, 170), P(200, 100), P(340, 170)], fill=(90, 70, 60, 255), outline=INK)
    d.text(P(200, 80), "BARKHAM MANOR", font=fo, fill=PAP, anchor="mm")
    # cava
    d.polygon([P(500, GY), P(560, GY + 220), P(1100, GY + 220), P(1160, GY)], fill=(70, 56, 42, 255), outline=INK)
    if n >= 1:
        d.rectangle([P(560, GY + 120), P(1100, GY + 200)], fill=GRAV)
        import random
        r = random.Random(5)
        for _ in range(90):
            x, y = r.uniform(570, 1090), r.uniform(GY + 125, GY + 195); q = r.uniform(3, 7)
            d.ellipse([P(x - q, y - q), P(x + q, y + q)], fill=(110, 86, 56, 255))
        d.text(P(830, GY + 290), "STRATO DI GHIAIA · RITENUTO MOLTO ANTICO", font=fs, fill=PAP, anchor="mm")
    def mark(x, y, t, hl, up=True):
        c = RD if hl else GD
        d.ellipse([P(x - 14, y - 14), P(x + 14, y + 14)], fill=c, outline=INK, width=lw)
        ty = GY + 100 if up else GY + 236
        d.line([P(x, y), P(x, ty)], fill=c, width=lw)
        d.rectangle([P(x - 95, ty - 14), P(x + 95, ty + 14)], fill=(20, 18, 16, 230))
        d.text(P(x, ty), t, font=fs, fill=c, anchor="mm")
    if n >= 2: mark(620, GY + 150, "1908 · OPERAIO?", n == 2)
    if n >= 3: mark(800, GY + 170, "1912 · MANDIBOLA", n == 3, False)
    if n >= 4: mark(960, GY + 140, "1913 · CANINO", n == 4)
    if n >= 5: mark(1060, GY + 180, "1914 · OSSO", n == 5, False)
    if n >= 6:
        d.line([P(1160, 200), P(1360, 200)], fill=RD, width=lw * 2); d.polygon([P(1360, 188), P(1385, 200), P(1360, 212)], fill=RD)
        d.text(P(1260, 160), "SECONDO SITO 1915", font=fs, fill=RD, anchor="mm")
        d.text(P(1260, 240), "LUOGO MAI RIVELATO", font=fs, fill=RD, anchor="mm")
    if n >= 7:
        d.polygon([P(400, GY), P(410, GY - 90), P(440, GY - 90), P(450, GY)], fill=STONE, outline=INK)
        d.text(P(425, GY - 110), "1938", font=fs, fill=PAP, anchor="mm")
    if n >= 8:
        d.rectangle([P(560, 110), P(1100, 170)], fill=(20, 18, 16, 230))
        d.text(P(830, 140), "1955: «NESSUN REPERTO VENIVA DA QUI»", font=fo, fill=RD, anchor="mm")
    d.text(P(20, 16), "PILTDOWN · SUSSEX · SCHEMA", font=font(OSW, int(28 * S), 700), fill=GD, anchor="la")
    d.text(P(1380, 625), "sezione semplificata · non in scala · posizioni indicative", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


_prev_icon_98 = fx.icon
def _icon_98(name, size, color=None):
    if isinstance(name, str):
        m = spic98(name, size)
        if m is not None: return m
    return _prev_icon_98(name, size, color)
fx.icon = _icon_98
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_98
        except Exception: pass
