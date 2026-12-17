# Elementi grafici del caso 071 (il dirottatore «D. B. Cooper», volo Northwest Orient 305, 24 novembre 1971).
# Tutto disegnato da codice: aerei, oggetti e persone sono SCHEMI stilizzati. Nessuna foto, nessun identikit reale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "070-oro-troia"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g70 import *
import g70, g69, g68, fx, fi

WPL.update({"Portland": (-122.68, 45.52), "Seattle": (-122.33, 47.61), "Reno": (-119.81, 39.53), "Ariel": (-122.56, 45.95),
            "Vancouver": (-122.66, 45.64), "Tena Bar": (-122.77, 45.75), "Lago Merwin": (-122.45, 45.96), "Castle Rock": (-122.91, 46.28),
            "Città del Messico": (-99.13, 19.43), "Sea-Tac": (-122.31, 47.45), "Yuma": (-114.62, 32.69), "Minneapolis": (-93.27, 44.98),
            "Washougal": (-122.35, 45.58), "Salt Lake City": (-111.89, 40.76), "Newark": (-74.17, 40.74), "Los Angeles": (-118.24, 34.05),
            "San Francisco": (-122.42, 37.77), "New York": (-74.0, 40.71), "Chicago": (-87.63, 41.88)})

_c71 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
SIL = (200, 204, 210, 255); SILD = (130, 136, 146, 255); NWR = (190, 40, 40, 255); GRN = (70, 120, 70, 255); GRND = (40, 80, 50, 255)
NIGHT = (24, 30, 52, 255); BLU = (60, 90, 150, 255); BROWN = (120, 86, 56, 255); WATER = (70, 110, 150, 255); SAND = (196, 176, 130, 255)
MONEY = (120, 160, 110, 255); MONEYD = (70, 110, 70, 255)

def _jet(d, P, lw, x0, y0, w, stairs=False, vane=False):
    """Boeing 727 di profilo (schema): tre motori in coda, coda a T, scaletta posteriore sotto la coda"""
    h = w * .16
    X = lambda u: x0 + u * w; Y = lambda v: y0 + v * h
    body = [P(X(0), Y(.55)), P(X(.05), Y(.25)), P(X(.12), Y(.1)), P(X(.8), Y(.1)), P(X(.95), Y(-.05)), P(X(1), Y(.3)), P(X(.92), Y(.62)), P(X(.15), Y(.9)), P(X(.04), Y(.82))]
    d.polygon(body, fill=SIL, outline=INK)
    d.line([P(X(.06), Y(.62)), P(X(.9), Y(.5))], fill=NWR, width=lw * 2)
    d.polygon([P(X(.8), Y(.1)), P(X(.86), Y(-1.6)), P(X(.95), Y(-1.6)), P(X(.95), Y(-.05))], fill=SIL, outline=INK)
    d.polygon([P(X(.8), Y(-1.6)), P(X(1.0), Y(-1.6)), P(X(1.0), Y(-1.45)), P(X(.82), Y(-1.45))], fill=SILD, outline=INK)
    d.polygon([P(X(.84), Y(-1.3)), P(X(.93), Y(-1.3)), P(X(.93), Y(-.7)), P(X(.84), Y(-.7))], fill=NWR)
    d.rounded_rectangle([P(X(.72), Y(.08)), P(X(.86), Y(.4))], int(lw * 3), fill=SILD, outline=INK)
    for j in range(14):
        cx = X(.16 + j * .042); d.ellipse([P(cx, Y(.25)), P(cx + w * .016, Y(.42))], fill=(60, 80, 110, 255))
    d.polygon([P(X(.05), Y(.25)), P(X(.1), Y(.14)), P(X(.12), Y(.32))], fill=(60, 80, 110, 255))
    d.polygon([P(X(.35), Y(.62)), P(X(.58), Y(.58)), P(X(.5), Y(1.4)), P(X(.44), Y(1.4))], fill=SILD, outline=INK)
    if stairs:
        d.polygon([P(X(.86), Y(.6)), P(X(.92), Y(.58)), P(X(.8), Y(2.2)), P(X(.74), Y(2.2))], fill=(90, 90, 96, 255), outline=INK)
        for k in range(6):
            yy = .75 + k * .24; xx = .86 - (k * .018)
            d.line([P(X(xx - .02), Y(yy)), P(X(xx + .03), Y(yy))], fill=GD, width=lw)
    if vane:
        d.polygon([P(X(.93), Y(.62)), P(X(.97), Y(.62)), P(X(.96), Y(1.1)), P(X(.94), Y(1.1))], fill=RD, outline=INK)

def _bill(d, P, lw, x0, y0, x1, y1, txt="20"):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=MONEY, outline=MONEYD, width=lw)
    d.rectangle([P(x0 + .02, y0 + .02), P(x1 - .02, y1 - .02)], outline=MONEYD, width=max(1, lw // 2))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = (y1 - y0) * .3
    d.ellipse([P(cx - r * .8, cy - r), P(cx + r * .8, cy + r)], fill=(150, 190, 140, 255), outline=MONEYD, width=lw)
    S = d.im.size[0]
    f = font(OSW, int(S * (y1 - y0) * .32), 700)
    d.text(P(x0 + .06, y0 + .05), txt, font=f, fill=MONEYD, anchor="la")
    d.text(P(x1 - .06, y1 - .03), txt, font=f, fill=MONEYD, anchor="rs")

def spic71(name, size):
    k = (name, size)
    if k in _c71: return _c71[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    if name in ("jet", "jet_stairs", "jet_vane"):       # Boeing 727 (schema)
        _jet(d, P, lw, .04, .48, .92, stairs=(name == "jet_stairs"), vane=(name == "jet_vane"))
        if name == "jet_vane":
            d.text(P(.5, .9), "«COOPER VANE» · SCHEMA", font=f(.06), fill=RD, anchor="mm")
    elif name in ("nightjet", "nightjet_rain"):         # l'aereo nel buio, con la pioggia
        d.rounded_rectangle([P(.02, .1), P(.98, .9)], int(S * .04), fill=NIGHT)
        for j in range(40):
            x = (j * 37 % 97) / 100; y = .12 + (j * 53 % 71) / 100
            if name == "nightjet_rain": d.line([P(x, y), P(x - .02, y + .06)], fill=(140, 160, 200, 255), width=lw)
            else: d.ellipse([P(x, y), P(x + .006, y + .006)], fill=(220, 220, 240, 255))
        _jet(d, P, lw, .12, .42, .76, stairs=True)
        d.ellipse([P(.83, .5), P(.86, .53)], fill=RD)
    elif name == "chute":                                # paracadute aperto (schema)
        d.chord([P(.12, .08), P(.88, .62)], 180, 360, fill=(230, 230, 220, 255), outline=INK, width=lw)
        for j in range(6):
            x = .12 + j * .152
            d.line([P(x, .35), P(.5, .82)], fill=INK, width=lw)
            if j % 2 == 0: d.chord([P(x, .08), P(x + .152, .62)], 180, 360, fill=(200, 60, 50, 255)) if False else None
        for j in range(0, 5, 2):
            x0 = .12 + j * .152; d.pieslice([P(.12, .08), P(.88, .62)], 180 + j * 36, 180 + (j + 1) * 36, fill=(200, 70, 50, 255), outline=INK)
        d.ellipse([P(.46, .78), P(.54, .86)], fill=INK); d.line([P(.5, .86), P(.5, .95)], fill=INK, width=lw * 2)
    elif name in ("chutes4", "chutes4_x"):              # i 4 paracadute chiesti
        for j in range(4):
            x = .06 + j * .23
            d.rounded_rectangle([P(x, .3), P(x + .19, .7)], int(S * .02), fill=((90, 100, 80, 255) if j < 2 else (200, 190, 160, 255)), outline=INK, width=lw)
            d.line([P(x + .03, .36), P(x + .16, .36)], fill=INK, width=lw)
            d.text(P(x + .095, .8), "DORSALE" if j < 2 else "EMERG.", font=f(.04), fill=PAP, anchor="mm")
        if name == "chutes4_x":
            x = .06 + 3 * .23
            d.line([P(x, .3), P(x + .19, .7)], fill=RD, width=lw * 3); d.line([P(x + .19, .3), P(x, .7)], fill=RD, width=lw * 3)
            d.text(P(x + .095, .2), "FINTO", font=f(.05), fill=RD, anchor="mm")
    elif name in ("case71", "case71_open"):             # la valigetta nera (schema non tecnico)
        d.rounded_rectangle([P(.12, .4), P(.88, .82)], int(S * .03), fill=(34, 32, 30, 255), outline=(90, 90, 90, 255), width=lw)
        d.rounded_rectangle([P(.4, .32), P(.6, .4)], int(S * .02), outline=(90, 90, 90, 255), width=lw * 2)
        if name == "case71_open":
            d.polygon([P(.12, .4), P(.88, .4), P(.8, .1), P(.2, .1)], fill=(50, 48, 46, 255), outline=(90, 90, 90, 255))
            for j in range(4):
                d.rounded_rectangle([P(.2 + j * .08, .46), P(.26 + j * .08, .74)], int(S * .01), fill=(190, 50, 40, 255), outline=INK)
            d.rectangle([P(.58, .5), P(.8, .72)], fill=(80, 80, 86, 255), outline=INK)
            d.line([P(.5, .5), P(.6, .55)], fill=GD, width=lw); d.line([P(.5, .7), P(.6, .66)], fill=(60, 120, 200, 255), width=lw)
            d.text(P(.5, .93), "SCHEMA · COSÌ LA DESCRISSE L'HOSTESS", font=f(.045), fill=PAP, anchor="mm")
    elif name == "note71":                               # il biglietto (ricostruzione)
        d.polygon([P(.14, .2), P(.86, .16), P(.88, .8), P(.12, .84)], fill=PAP, outline=INK)
        fh = font(TYPE, int(S * .062))
        for j, t_ in enumerate(["SIGNORINA,", "HO UNA BOMBA", "NELLA VALIGETTA.", "SI SIEDA", "ACCANTO A ME."]):
            d.text(P(.2, .28 + j * .1), t_, font=fh, fill=(40, 40, 120, 255), anchor="la")
        d.text(P(.5, .92), "RICOSTRUZIONE · TESTO TRADOTTO", font=f(.045), fill=PAP, anchor="mm")
    elif name == "ticket71":                             # il biglietto aereo (ricostruzione)
        d.rectangle([P(.06, .3), P(.94, .72)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.06, .3), P(.94, .4)], fill=NWR)
        d.text(P(.09, .35), "VOLO 305 · PORTLAND-SEATTLE", font=f(.04), fill=PAP, anchor="lm")
        fh = font(TYPE, int(S * .07))
        d.text(P(.1, .5), "DAN COOPER", font=fh, fill=INK, anchor="lm")
        d.text(P(.1, .62), "SOLO ANDATA · 20 $", font=font(TYPE, int(S * .05)), fill=INK, anchor="lm")
        d.line([P(.74, .3), P(.74, .72)], fill=INK, width=lw)
        d.text(P(.5, .82), "RICOSTRUZIONE GRAFICA", font=f(.045), fill=PAP, anchor="mm")
    elif name in ("bill20", "bills"):                    # banconota generica da 20 dollari (schema)
        if name == "bill20":
            _bill(d, P, lw, .06, .3, .94, .7)
        else:
            for j in range(5):
                _bill(d, P, lw, .08 + j * .03, .2 + j * .1, .78 + j * .03, .52 + j * .1)
        d.text(P(.5, .9), "SCHEMA · NON UNA BANCONOTA REALE", font=f(.045), fill=PAP, anchor="mm")
    elif name == "bag71":                                # il sacco dei soldi
        d.polygon([P(.3, .3), P(.7, .3), P(.86, .86), P(.14, .86)], fill=(180, 160, 120, 255), outline=INK)
        d.line([P(.3, .3), P(.5, .2), P(.7, .3)], fill=INK, width=lw * 2)
        d.text(P(.5, .6), "$", font=f(.3), fill=MONEYD, anchor="mm")
        d.text(P(.5, .94), "8,5 KG", font=f(.07), fill=GD, anchor="mm")
    elif name == "packets":                              # i 3 pacchetti trovati nella sabbia
        d.rectangle([P(0, .55), P(1, 1)], fill=SAND); d.rectangle([P(0, .4), P(1, .55)], fill=WATER)
        for j in range(3):
            x = .14 + j * .26
            d.rounded_rectangle([P(x, .58 + .04 * (j % 2)), P(x + .2, .72 + .04 * (j % 2))], int(S * .01), fill=(150, 170, 120, 255), outline=MONEYD, width=lw)
            d.line([P(x + .1, .58 + .04 * (j % 2)), P(x + .1, .72 + .04 * (j % 2))], fill=(200, 190, 150, 255), width=lw * 2)
        d.text(P(.5, .88), "5.800 $ · 290 BANCONOTE", font=f(.07), fill=INK, anchor="mm")
    elif name in ("river71", "river71_x"):               # il fiume Columbia e la spiaggia (schema)
        d.rectangle([P(0, 0), P(1, 1)], fill=(90, 120, 80, 255))
        d.polygon([P(0, .3), P(1, .2), P(1, .55), P(0, .7)], fill=WATER)
        d.polygon([P(.3, .62), P(.75, .48), P(.9, .55), P(.4, .74)], fill=SAND, outline=INK)
        d.text(P(.5, .32), "FIUME COLUMBIA", font=f(.065), fill=PAP, anchor="mm")
        if name == "river71_x":
            d.text(P(.58, .62), "X", font=f(.1), fill=RD, anchor="mm")
            d.text(P(.5, .86), "TENA BAR · SCHEMA", font=f(.065), fill=PAP, anchor="mm")
    elif name in ("forest71", "forest71_search"):        # i boschi dello Stato di Washington
        d.rectangle([P(0, .7), P(1, 1)], fill=(60, 80, 50, 255))
        for j in range(13):
            x = (j * 0.083) % 1.0; s_ = .16 + (j * 7 % 5) * .02; y = .72 - (j % 3) * .05
            d.polygon([P(x, y - s_ * 2.2), P(x - s_ * .6, y), P(x + s_ * .6, y)], fill=(GRN if j % 2 else GRND), outline=INK)
        if name == "forest71_search":
            for j in range(3):
                x = .25 + j * .25; fx.draw_person if False else None
                d.ellipse([P(x - .02, .74), P(x + .02, .78)], fill=(220, 190, 60, 255)); d.rectangle([P(x - .02, .78), P(x + .02, .88)], fill=(200, 120, 40, 255))
            d.text(P(.5, .95), "LE RICERCHE · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "tower71":                              # torre di controllo
        d.rectangle([P(.42, .4), P(.58, .9)], fill=(170, 170, 170, 255), outline=INK, width=lw)
        d.polygon([P(.3, .24), P(.7, .24), P(.64, .4), P(.36, .4)], fill=(80, 120, 160, 255), outline=INK)
        d.rectangle([P(.34, .18), P(.66, .24)], fill=(120, 120, 120, 255), outline=INK)
        d.line([P(.5, .18), P(.5, .06)], fill=INK, width=lw); d.ellipse([P(.48, .04), P(.52, .08)], fill=RD)
        d.rectangle([P(.1, .9), P(.9, .94)], fill=(90, 90, 90, 255))
    elif name == "fuel71":                               # autocisterna del carburante
        d.rounded_rectangle([P(.08, .4), P(.66, .72)], int(S * .08), fill=(220, 200, 80, 255), outline=INK, width=lw)
        d.rectangle([P(.66, .46), P(.9, .72)], fill=(200, 60, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.74, .5), P(.86, .6)], fill=(80, 120, 160, 255))
        for x in (.2, .52, .8): d.ellipse([P(x - .06, .68), P(x + .06, .8)], fill=INK)
        d.text(P(.37, .56), "CARBURANTE", font=f(.05), fill=INK, anchor="mm")
    elif name == "tie71":                                # cravatta nera a clip con fermacravatta
        d.polygon([P(.44, .1), P(.56, .1), P(.54, .2), P(.46, .2)], fill=(30, 30, 34, 255), outline=(90, 90, 96, 255))
        d.polygon([P(.46, .2), P(.54, .2), P(.6, .76), P(.5, .9), P(.4, .76)], fill=(30, 30, 34, 255), outline=(90, 90, 96, 255))
        d.rectangle([P(.36, .42), P(.64, .46)], fill=(230, 225, 210, 255), outline=INK)
        d.rectangle([P(.42, .04), P(.58, .1)], fill=(150, 150, 150, 255), outline=INK)
        d.text(P(.5, .96), "SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "cigs":                                 # mozziconi nel posacenere
        d.ellipse([P(.15, .4), P(.85, .8)], fill=(150, 150, 156, 255), outline=INK, width=lw)
        d.ellipse([P(.22, .45), P(.78, .74)], fill=(100, 100, 104, 255))
        for j in range(8):
            a = j * .8; x = .5 + .18 * math.cos(a); y = .6 + .08 * math.sin(a)
            d.line([P(x, y), P(x + .1 * math.cos(a + 1), y + .05 * math.sin(a + 1))], fill=(240, 236, 226, 255), width=lw * 3)
            d.line([P(x, y), P(x + .03 * math.cos(a + 1), y + .015 * math.sin(a + 1))], fill=(210, 150, 80, 255), width=lw * 3)
        d.text(P(.5, .9), "8 MOZZICONI", font=f(.07), fill=PAP, anchor="mm")
    elif name == "glass71":                              # il bicchiere del drink
        d.polygon([P(.34, .3), P(.66, .3), P(.62, .82), P(.38, .82)], fill=(200, 220, 230, 120), outline=INK)
        d.polygon([P(.355, .5), P(.645, .5), P(.62, .82), P(.38, .82)], fill=(190, 130, 60, 200))
        for j in range(3): d.rectangle([P(.42 + j * .06, .52 + j * .05), P(.47 + j * .06, .57 + j * .05)], fill=(230, 240, 245, 220))
    elif name in ("suspect", "suspect_q"):              # sagoma generica (non un ritratto)
        d.ellipse([P(.38, .14), P(.62, .4)], fill=(96, 98, 110, 255))
        d.rectangle([P(.4, .24), P(.6, .29)], fill=(20, 20, 22, 255))
        d.polygon([P(.24, .9), P(.3, .5), P(.5, .44), P(.7, .5), P(.76, .9)], fill=(70, 72, 84, 255))
        d.polygon([P(.46, .44), P(.54, .44), P(.52, .72), P(.48, .72)], fill=(240, 240, 240, 255))
        d.polygon([P(.48, .46), P(.52, .46), P(.51, .7), P(.49, .7)], fill=(20, 20, 20, 255))
        if name == "suspect_q":
            d.text(P(.5, .27), "?", font=f(.2), fill=RD, anchor="mm")
        d.text(P(.5, .96), "SAGOMA · NON UN RITRATTO", font=f(.045), fill=PAP, anchor="mm")
    elif name == "comic71":                              # albo a fumetti generico (non l'originale)
        d.rectangle([P(.22, .1), P(.78, .9)], fill=(240, 220, 120, 255), outline=INK, width=lw)
        for (a_, b_, c_, e_) in [(.26, .22, .74, .48), (.26, .52, .48, .86), (.52, .52, .74, .86)]:
            d.rectangle([P(a_, b_), P(c_, e_)], fill=PAP, outline=INK, width=lw)
        _jet(d, P, max(1, lw // 2), .3, .35, .4)
        d.text(P(.5, .16), "FUMETTO", font=f(.05), fill=INK, anchor="mm")
        d.text(P(.5, .96), "SCHEMA · NON L'ALBO ORIGINALE", font=f(.045), fill=PAP, anchor="mm")
    elif name == "placard":                              # cartello di istruzioni della scaletta
        d.rectangle([P(.14, .2), P(.86, .76)], fill=(240, 240, 236, 255), outline=INK, width=lw)
        d.text(P(.5, .27), "SCALETTA POSTERIORE", font=f(.05), fill=INK, anchor="mm")
        for j in range(3):
            d.rectangle([P(.2 + j * .22, .36), P(.36 + j * .22, .58)], outline=INK, width=lw)
            d.line([P(.22 + j * .22, .54), P(.34 + j * .22, .4 + j * .04)], fill=RD, width=lw * 2)
        d.line([P(.22, .66), P(.78, .66)], fill=GRY, width=lw); d.line([P(.22, .71), P(.6, .71)], fill=GRY, width=lw)
        d.text(P(.5, .88), "1978 · RICOSTRUZIONE", font=f(.06), fill=PAP, anchor="mm")
    elif name == "microscope":
        d.rectangle([P(.25, .84), P(.75, .9)], fill=(60, 60, 66, 255))
        d.line([P(.6, .84), P(.6, .4)], fill=(60, 60, 66, 255), width=lw * 4)
        d.line([P(.6, .5), P(.4, .3)], fill=(90, 90, 96, 255), width=lw * 7)
        d.line([P(.36, .26), P(.3, .18)], fill=(40, 40, 44, 255), width=lw * 5)
        d.rectangle([P(.3, .62), P(.62, .66)], fill=(120, 120, 126, 255))
        d.line([P(.42, .4), P(.42, .58)], fill=(40, 40, 44, 255), width=lw * 3)
        for j in range(12):
            x = .7 + (j * 37 % 23) / 100; y = .1 + (j * 41 % 29) / 100
            d.ellipse([P(x, y), P(x + .02, y + .02)], fill=((200, 200, 220, 255) if j % 3 else GD))
        d.text(P(.85, .45), "Ti · Bi", font=f(.05), fill=GD, anchor="mm")
    elif name in ("detector", "detector_x"):            # metal detector all'imbarco
        d.rectangle([P(.28, .14), P(.72, .9)], outline=(150, 150, 156, 255), width=lw * 5)
        d.rectangle([P(.28, .14), P(.72, .22)], fill=(150, 150, 156, 255))
        d.ellipse([P(.46, .16), P(.54, .2)], fill=(80, 200, 90, 255))
        d.ellipse([P(.44, .32), P(.56, .44)], fill=(70, 70, 76, 255)); d.polygon([P(.4, .86), P(.42, .48), P(.58, .48), P(.6, .86)], fill=(70, 70, 76, 255))
        d.text(P(.5, .97), "CONTROLLI ALL'IMBARCO", font=f(.05), fill=PAP, anchor="mm")
    elif name == "altimeter":                            # quota 10.000 piedi
        d.ellipse([P(.15, .12), P(.85, .82)], fill=(30, 30, 34, 255), outline=SIL, width=lw * 2)
        for j in range(10):
            a = -math.pi / 2 + j * 2 * math.pi / 10
            d.text(P(.5 + .28 * math.cos(a), .47 + .28 * math.sin(a)), str(j), font=f(.05), fill=PAP, anchor="mm")
        d.line([P(.5, .47), P(.5, .24)], fill=PAP, width=lw * 2)
        d.text(P(.5, .92), "CIRCA 3.000 METRI", font=f(.06), fill=GD, anchor="mm")
    elif name == "fbi71":                                # scudo generico di indagine federale (non lo stemma ufficiale)
        d.polygon([P(.5, .1), P(.82, .2), P(.78, .62), P(.5, .88), P(.22, .62), P(.18, .2)], fill=(40, 60, 110, 255), outline=GD)
        d.text(P(.5, .44), "INDAGINE", font=f(.07), fill=GD, anchor="mm")
        d.text(P(.5, .56), "FEDERALE", font=f(.07), fill=GD, anchor="mm")
        d.text(P(.5, .96), "SCHEMA · NON LO STEMMA UFFICIALE", font=f(.045), fill=PAP, anchor="mm")
    elif name == "files66":                              # i faldoni del fascicolo NORJAK
        for j in range(6):
            x = .1 + j * .135
            d.rectangle([P(x, .3), P(x + .12, .82)], fill=((170, 140, 90, 255) if j % 2 else (150, 120, 80, 255)), outline=INK, width=lw)
            d.rectangle([P(x + .02, .4), P(x + .1, .5)], fill=PAP)
        d.text(P(.5, .22), "NORJAK", font=f(.1), fill=GD, anchor="mm")
    elif name == "thanks":                               # la vigilia del Ringraziamento: tavola con tacchino stilizzato
        d.rectangle([P(.1, .6), P(.9, .66)], fill=BROWN)
        d.line([P(.2, .66), P(.2, .9)], fill=BROWN, width=lw * 3); d.line([P(.8, .66), P(.8, .9)], fill=BROWN, width=lw * 3)
        d.ellipse([P(.32, .4), P(.68, .6)], fill=(190, 120, 60, 255), outline=INK)
        d.ellipse([P(.26, .52), P(.74, .62)], fill=(230, 230, 230, 255), outline=INK)
        d.text(P(.5, .2), "24 NOVEMBRE", font=f(.08), fill=GD, anchor="mm")
    elif name == "airstair":                             # spia della scaletta accesa in cabina
        d.rounded_rectangle([P(.1, .2), P(.9, .8)], int(S * .04), fill=(40, 40, 46, 255), outline=SIL, width=lw)
        for j in range(6):
            x = .2 + (j % 3) * .26; y = .32 + (j // 3) * .24
            on = j == 4
            d.rounded_rectangle([P(x - .09, y - .07), P(x + .09, y + .07)], int(S * .02), fill=((230, 80, 60, 255) if on else (70, 70, 76, 255)))
        d.text(P(.46, .56), "SCALETTA", font=f(.04), fill=PAP, anchor="mm")
        d.text(P(.5, .9), "SPIA ACCESA · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "dial_bump":                            # il sobbalzo della coda
        _jet(d, P, lw, .1, .5, .8, stairs=True)
        d.arc([P(.6, .1), P(1.0, .5)], 200, 300, fill=RD, width=lw * 3)
        d.text(P(.4, .3), "IL SOBBALZO", font=f(.07), fill=RD, anchor="mm")
    elif name == "insurer":                              # assicurazione che paga
        d.polygon([P(.5, .12), P(.82, .3), P(.18, .3)], fill=(150, 150, 156, 255), outline=INK)
        for x in (.26, .42, .58, .74): d.rectangle([P(x - .04, .32), P(x + .04, .72)], fill=(200, 200, 204, 255), outline=INK)
        d.rectangle([P(.16, .72), P(.84, .78)], fill=(150, 150, 156, 255), outline=INK)
        d.text(P(.5, .9), "L'ASSICURAZIONE", font=f(.07), fill=PAP, anchor="mm")
    elif name == "auction":                              # asta
        d.rectangle([P(.2, .55), P(.8, .62)], fill=BROWN)
        d.line([P(.3, .62), P(.3, .88)], fill=BROWN, width=lw * 3); d.line([P(.7, .62), P(.7, .88)], fill=BROWN, width=lw * 3)
        d.rounded_rectangle([P(.46, .14), P(.7, .3)], int(S * .02), fill=BROWN, outline=INK, width=lw)
        d.line([P(.56, .3), P(.4, .52)], fill=BROWN, width=lw * 4)
        d.text(P(.5, .96), "ALL'ASTA · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "radar71":                              # radar / tracciato del volo
        d.ellipse([P(.1, .1), P(.9, .9)], fill=(20, 50, 30, 255), outline=(80, 200, 120, 255), width=lw * 2)
        for r in (.13, .26, .39): d.ellipse([P(.5 - r, .5 - r), P(.5 + r, .5 + r)], outline=(60, 150, 90, 255), width=lw)
        d.pieslice([P(.1, .1), P(.9, .9)], -60, -30, fill=(80, 200, 120, 120))
        d.ellipse([P(.62, .3), P(.66, .34)], fill=(200, 255, 200, 255))
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS)
    _c71[k] = out
    return out

_prev_icon_71 = fx.icon
def _icon_71(name, size, color=None):
    if isinstance(name, str):
        m = spic71(name, size)
        if m is not None: return m
    return _prev_icon_71(name, size, color)
fx.icon = _icon_71
g70.fx.icon = _icon_71
g69.fx.icon = _icon_71
g68.fx.icon = _icon_71
try:
    import pon; pon.icon = _icon_71
except Exception:
    pass

def cover_folder71(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 71, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 071", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "VOLO 305\nL'UOMO SPARITO", font=font(SERIF, int(w * 0.07), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "PORTLAND · SEATTLE · RENO · 1971", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
