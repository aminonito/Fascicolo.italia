# Elementi grafici del caso 096 (Richard Whitney: il "cavaliere bianco" di Wall Street del 1929 finito a Sing Sing nel 1938).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessun logo reale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("095-leonardo", "094-leprince", "093-law", "092-bakerstreet", "091-tiara", "090-edalji", "089-goya", "088-humbert", "087-dome", "086-codice", "085-demara",
           "084-christie", "083-gand", "082-madoff", "081-corona", "080-diari", "079-hatton", "078-gardner", "077-barings", "076-beck", "075-alcatraz",
           "074-poyais", "073-urlo", "072-tichborne", "071-db-cooper", "070-oro-troia", "069-alves-reis", "068-treno-postale", "049-donazione", "048-rimet",
           "055-cavalli", "064-tavola-doria", "065-mary-celeste", "042-cupido"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g95 import *
import g95, fx, fi

WPL.update({"New York": (-74.0, 40.71), "Boston": (-71.06, 42.36), "Ossining": (-73.86, 41.16), "Far Hills": (-74.63, 40.69), "Washington": (-77.04, 38.9),
            "Groton": (-71.57, 42.61), "Cambridge": (-71.11, 42.37), "Barnstable": (-70.3, 41.7), "Florida": (-81.5, 27.8), "Manhattan": (-73.97, 40.78),
            "Sing Sing": (-73.87, 41.15), "Wall Street": (-74.009, 40.706), "Grand Central": (-73.977, 40.753), "Yacht Club": (-73.983, 40.755),
            "73ª Strada": (-73.964, 40.771), "Tombs": (-74.002, 40.716)})

_c96 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
NAVY = (36, 44, 78, 255); SKIN = (214, 178, 150, 255); COAT = (52, 50, 56, 255); DARK = (34, 36, 42, 255); BRN = (110, 80, 56, 255)
WOOD = (150, 104, 62, 255); STONE = (200, 194, 180, 255); GREEN = (70, 120, 80, 255); SKY = (120, 150, 170, 255); GRASS = (70, 110, 70, 255)
GLASS = (120, 150, 170, 255); WHT = (240, 238, 232, 255); MONEY = (120, 160, 110, 255)


def _man(d, P, lw, x, y, s, coat=COAT, hair=(70, 54, 40, 255), hat=False, tie=RD, q=None, f=None, cuffs=False, stripes=False, young=False):
    """sagoma maschile anni '30 (giacca, cravatta, eventuale cappello)"""
    body = [P(x - .17 * s, y + .98 * s), P(x - .15 * s, y + .42 * s), P(x + .15 * s, y + .42 * s), P(x + .17 * s, y + .98 * s)]
    d.polygon(body, fill=coat, outline=INK)
    if stripes:
        for k in range(6):
            yy = y + (.48 + k * .09) * s
            d.line([P(x - .16 * s, yy), P(x + .16 * s, yy)], fill=(200, 196, 186, 255), width=lw * 2)
    else:
        d.polygon([P(x - .05 * s, y + .42 * s), P(x, y + .56 * s), P(x + .05 * s, y + .42 * s)], fill=WHT, outline=INK)
        d.polygon([P(x - .015 * s, y + .44 * s), P(x + .015 * s, y + .44 * s), P(x + .02 * s, y + .62 * s), P(x, y + .66 * s), P(x - .02 * s, y + .62 * s)], fill=tie, outline=INK)
        d.rectangle([P(x + .07 * s, y + .5 * s), P(x + .12 * s, y + .53 * s)], fill=WHT)
    d.ellipse([P(x - .085 * s, y + .16 * s), P(x + .085 * s, y + .4 * s)], fill=SKIN, outline=INK, width=lw)
    if not hat:
        d.chord([P(x - .09 * s, y + .14 * s), P(x + .09 * s, y + .3 * s)], 180, 360, fill=hair, outline=INK)
    else:
        d.rectangle([P(x - .13 * s, y + .19 * s), P(x + .13 * s, y + .22 * s)], fill=DARK, outline=INK)
        d.rectangle([P(x - .075 * s, y + .04 * s), P(x + .075 * s, y + .2 * s)], fill=DARK, outline=INK)
    if cuffs:
        d.ellipse([P(x - .07 * s, y + .72 * s), P(x - .01 * s, y + .78 * s)], outline=(200, 200, 210, 255), width=lw * 2)
        d.ellipse([P(x + .01 * s, y + .72 * s), P(x + .07 * s, y + .78 * s)], outline=(200, 200, 210, 255), width=lw * 2)
    if q and f is not None:
        d.text(P(x + .22 * s, y + .12 * s), q, font=f, fill=RD, anchor="mm")


def _facade(d, P, lw, x0, y0, x1, y1, cols=6, title="", f=None, col=STONE):
    w = x1 - x0
    d.polygon([P(x0 - .03, y0 + .12), P((x0 + x1) / 2, y0), P(x1 + .03, y0 + .12)], fill=col, outline=INK)
    d.rectangle([P(x0 - .03, y0 + .12), P(x1 + .03, y0 + .2)], fill=col, outline=INK, width=lw)
    if title and f is not None:
        d.text(P((x0 + x1) / 2, y0 + .16), title, font=f, fill=INK, anchor="mm")
    for k in range(cols):
        cx = x0 + w * (k + .5) / cols
        d.rectangle([P(cx - .025, y0 + .22), P(cx + .025, y1 - .06)], fill=WHT, outline=INK, width=lw)
    d.rectangle([P(x0 - .05, y1 - .06), P(x1 + .05, y1)], fill=col, outline=INK, width=lw)


def spic96(name, size):
    k = (name, size)
    if k in _c96: return _c96[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name in ("whitney96", "whitney96_q", "whitney96_cuffs", "whitney96_hat"):
        _man(d, P, lw, .5, .04, .92, coat=(40, 44, 60, 255), hair=(60, 50, 44, 255), hat=(name == "whitney96_hat"),
             q=("?" if name.endswith("_q") else None), f=f(.3), cuffs=name.endswith("cuffs"))
        lab = "RICHARD WHITNEY · SAGOMA"
    elif name == "whitney96_prison":
        _man(d, P, lw, .5, .04, .92, coat=(150, 150, 150, 255), stripes=False, tie=(150, 150, 150, 255))
        d.text(P(.5, .7), "SING SING", font=f(.045), fill=INK, anchor="mm")
        lab = "IL DETENUTO WHITNEY · SAGOMA"
    elif name == "george96":
        _man(d, P, lw, .5, .04, .92, coat=(30, 50, 44, 255), hair=(120, 110, 100, 255), tie=GD)
        lab = "IL FRATELLO GEORGE · SAGOMA"
    elif name == "bankers96":
        for j, (x, c) in enumerate(((.2, (40, 40, 50, 255)), (.5, (50, 40, 36, 255)), (.8, (36, 46, 60, 255)))):
            _man(d, P, lw, x, .14, .72, coat=c, hat=(j != 1), tie=GD)
        lab = "I BANCHIERI · SAGOME"
    elif name in ("official96_gay", "official96_dewey", "official96_douglas", "official96_martin", "official96_lutes", "official96_judge"):
        kind = name.split("_")[1]
        cfg = {"gay": ((60, 60, 70, 255), (190, 190, 190, 255), "CHARLES GAY · SAGOMA"), "dewey": ((30, 34, 50, 255), (40, 30, 24, 255), "IL PROCURATORE DEWEY · SAGOMA"),
               "douglas": ((70, 60, 50, 255), (140, 100, 60, 255), "WILLIAM O. DOUGLAS · SAGOMA"), "martin": ((50, 70, 100, 255), (60, 44, 30, 255), "WILLIAM McC. MARTIN · SAGOMA"),
               "lutes": ((90, 80, 70, 255), (90, 70, 50, 255), "L'IMPIEGATO · SAGOMA"), "judge": ((20, 20, 24, 255), (200, 200, 200, 255), "IL GIUDICE · SAGOMA")}[kind]
        _man(d, P, lw, .5, .04, .92, coat=cfg[0], hair=cfg[1], tie=(INK if kind == "judge" else RD))
        lab = cfg[2]
    elif name in ("nyse96", "nyse96_closed"):
        d.rectangle([P(.04, .86), P(.96, .92)], fill=(90, 90, 96, 255))
        _facade(d, P, lw, .12, .14, .88, .86, cols=6, title="BORSA", f=f(.06))
        d.rectangle([P(.44, .22), P(.56, .26)], fill=(200, 60, 50, 255))
        if name == "nyse96_closed":
            d.rectangle([P(.2, .46), P(.8, .6)], fill=RD, outline=INK, width=lw)
            d.text(P(.5, .53), "SOSPESA", font=f(.08), fill=WHT, anchor="mm")
        lab = "BORSA DI NEW YORK · SCHEMA"
    elif name == "floor96":
        d.rectangle([P(.02, .1), P(.98, .9)], fill=(60, 56, 52, 255), outline=INK, width=lw)
        d.polygon([P(.36, .3), P(.64, .3), P(.7, .7), P(.3, .7)], fill=(120, 100, 70, 255), outline=INK)
        d.rectangle([P(.38, .16), P(.62, .3)], fill=INK, outline=GD, width=lw)
        d.text(P(.5, .2), "BANCO", font=f(.04), fill=GD, anchor="mm"); d.text(P(.5, .26), "U.S. STEEL", font=f(.05), fill=PAP, anchor="mm")
        for j, x in enumerate((.12, .22, .78, .88, .16, .84)):
            yb = .62 if j < 4 else .78
            d.ellipse([P(x - .035, yb), P(x + .035, yb + .07)], fill=SKIN, outline=INK)
            d.rectangle([P(x - .05, yb + .07), P(x + .05, yb + .2)], fill=[(50, 60, 90, 255), (80, 60, 50, 255), (50, 50, 56, 255)][j % 3], outline=INK)
        lab = "LA SALA DELLE CONTRATTAZIONI · SCHEMA"
    elif name in ("bid96", "bid96_205"):
        d.rectangle([P(.1, .16), P(.9, .78)], fill=INK, outline=GD, width=lw * 2)
        d.text(P(.5, .28), "U.S. STEEL · OFFERTA", font=f(.06), fill=GD, anchor="mm")
        d.text(P(.5, .54), "205 $", font=f(.24), fill=WHT, anchor="mm")
        d.text(P(.5, .72), "24 OTTOBRE 1929", font=f(.05), fill=PAP, anchor="mm")
        lab = "L'OFFERTA · RICOSTRUZIONE"
    elif name == "knight96":
        d.ellipse([P(.2, .8), P(.8, .92)], fill=(60, 60, 64, 255))
        d.polygon([P(.3, .86), P(.7, .86), P(.64, .74), P(.36, .74)], fill=WHT, outline=INK)
        d.polygon([P(.38, .74), P(.62, .74), P(.66, .5), P(.6, .3), P(.48, .14), P(.42, .22), P(.28, .36), P(.24, .46), P(.32, .5), P(.42, .44), P(.36, .62)], fill=WHT, outline=INK)
        d.ellipse([P(.45, .26), P(.5, .31)], fill=INK)
        lab = "IL CAVALIERE BIANCO · SCHEMA"
    elif name == "ticker96":
        d.ellipse([P(.3, .12), P(.7, .5)], fill=(220, 230, 240, 120), outline=INK, width=lw)
        d.rectangle([P(.32, .48), P(.68, .62)], fill=BRN, outline=INK, width=lw)
        d.rectangle([P(.42, .3), P(.58, .44)], fill=GD, outline=INK)
        pts = [P(.68, .56), P(.8, .62), P(.88, .76), P(.78, .88), P(.6, .9), P(.42, .86)]
        d.line(pts, fill=PAP, width=lw * 8)
        d.text(P(.66, .86), "X 205", font=f(.04), fill=RD, anchor="mm")
        lab = "TELESCRIVENTE DI BORSA · SCHEMA"
    elif name == "head96":
        d.rectangle([P(.12, .06), P(.88, .92)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .14), "QUOTIDIANO · OTTOBRE 1929", font=f(.04), fill=INK, anchor="mm")
        d.line([P(.16, .19), P(.84, .19)], fill=INK, width=lw * 2)
        d.text(P(.5, .3), "WHITNEY", font=f(.11), fill=RD, anchor="mm"); d.text(P(.5, .43), "FERMA IL PANICO", font=f(.075), fill=INK, anchor="mm")
        for j in range(6):
            y = .54 + j * .055; d.line([P(.18, y), P(.82 - (.18 if j % 3 == 2 else 0), y)], fill=(110, 100, 90, 255), width=lw)
        lab = "IL TITOLO · RICOSTRUZIONE"
    elif name in ("crash96", "crash96_up"):
        d.rectangle([P(.08, .1), P(.92, .82)], fill=(28, 30, 36, 255), outline=INK, width=lw)
        for y in (.3, .5, .7): d.line([P(.1, y), P(.9, y)], fill=(60, 64, 72, 255), width=lw)
        if name == "crash96":
            pts = [(.12, .3), (.3, .22), (.45, .26), (.52, .55), (.58, .46), (.7, .72), (.88, .76)]
            d.line([P(a, b) for a, b in pts], fill=RD, width=lw * 3)
            d.text(P(.52, .16), "OTTOBRE 1929", font=f(.05), fill=GD, anchor="mm")
        else:
            pts = [(.12, .72), (.3, .64), (.45, .5), (.6, .4), (.75, .28), (.88, .18)]
            d.line([P(a, b) for a, b in pts], fill=GD, width=lw * 3)
            d.text(P(.4, .2), "ANNI '20", font=f(.05), fill=GD, anchor="mm")
        lab = "ANDAMENTO · SCHEMA, NON IN SCALA"
    elif name == "radio96":
        d.rounded_rectangle([P(.38, .14), P(.62, .56)], 40, fill=(180, 180, 186, 255), outline=INK, width=lw)
        for y in (.22, .3, .38, .46): d.line([P(.42, y), P(.58, y)], fill=INK, width=lw)
        d.line([P(.5, .56), P(.5, .82)], fill=INK, width=lw * 3); d.rectangle([P(.34, .82), P(.66, .88)], fill=INK)
        lab = "LA VOCE DI WALL STREET · SCHEMA"
    elif name == "capitol96":
        d.rectangle([P(.06, .84), P(.94, .9)], fill=(90, 90, 96, 255))
        d.rectangle([P(.12, .56), P(.88, .84)], fill=STONE, outline=INK, width=lw)
        for x in [.16 + j * .07 for j in range(11)]: d.rectangle([P(x, .6), P(x + .03, .82)], fill=WHT, outline=INK)
        d.rectangle([P(.36, .44), P(.64, .56)], fill=STONE, outline=INK, width=lw)
        d.chord([P(.36, .2), P(.64, .66)], 180, 360, fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.48, .12), P(.52, .22)], fill=STONE, outline=INK)
        lab = "IL CONGRESSO · WASHINGTON · SCHEMA"
    elif name == "yachtclub96":
        d.rectangle([P(.04, .74), P(.96, .92)], fill=(50, 80, 130, 255))
        d.polygon([P(.2, .72), P(.8, .72), P(.72, .82), P(.28, .82)], fill=WHT, outline=INK)
        d.line([P(.5, .14), P(.5, .72)], fill=INK, width=lw * 2)
        d.polygon([P(.52, .18), P(.52, .68), P(.78, .68)], fill=PAP, outline=INK)
        d.polygon([P(.48, .24), P(.48, .68), P(.26, .68)], fill=PAP, outline=INK)
        d.polygon([P(.5, .14), P(.66, .18), P(.5, .22)], fill=RD, outline=INK)
        lab = "IL CIRCOLO DELLO YACHT · SCHEMA"
    elif name in ("bonds96", "bonds96_out"):
        for j in range(4):
            o = j * .05
            d.rectangle([P(.16 + o, .18 + o), P(.66 + o, .62 + o)], fill=PAP, outline=INK, width=lw)
            d.rectangle([P(.2 + o, .22 + o), P(.62 + o, .58 + o)], outline=GD, width=lw)
        d.text(P(.56, .48), "OBBLIGAZIONE", font=f(.05), fill=INK, anchor="mm")
        if name == "bonds96_out":
            d.line([P(.6, .8), P(.9, .8)], fill=RD, width=lw * 4); d.polygon([P(.9, .74), P(.98, .8), P(.9, .86)], fill=RD)
        lab = "TITOLI · RICOSTRUZIONE"
    elif name == "fund96":
        d.rectangle([P(.2, .3), P(.8, .82)], fill=(110, 90, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .3), P(.8, .42)], fill=(130, 106, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.44, .46), P(.56, .56)], fill=GD, outline=INK)
        d.text(P(.5, .68), "FONDO", font=f(.06), fill=PAP, anchor="mm")
        for x in (.1, .9):
            d.ellipse([P(x - .04, .5), P(x + .04, .58)], fill=SKIN, outline=INK); d.polygon([P(x - .07, .86), P(x - .03, .58), P(x + .03, .58), P(x + .07, .86)], fill=DARK, outline=INK)
        lab = "IL FONDO PER LE FAMIGLIE · SCHEMA"
    elif name == "estate96":
        d.rectangle([P(.2, .1), P(.8, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "EREDITÀ", font=f(.07), fill=INK, anchor="mm")
        for j in range(8):
            y = .32 + j * .06; d.line([P(.26, y), P(.74 - (.14 if j % 3 == 2 else 0), y)], fill=(110, 100, 90, 255), width=lw)
        d.ellipse([P(.58, .74), P(.74, .86)], fill=RD, outline=INK)
        lab = "L'EREDITÀ DEL SUOCERO · SCHEMA"
    elif name in ("bottle96", "bottle96_x"):
        for j, x in enumerate((.32, .5, .68)):
            d.rectangle([P(x - .07, .36), P(x + .07, .84)], fill=(140, 90, 40, 255), outline=INK, width=lw)
            d.rectangle([P(x - .025, .2), P(x + .025, .36)], fill=(140, 90, 40, 255), outline=INK, width=lw)
            d.rectangle([P(x - .06, .5), P(x + .06, .66)], fill=PAP, outline=INK)
        d.text(P(.5, .58), "APPLEJACK", font=f(.035), fill=INK, anchor="mm")
        if name == "bottle96_x":
            d.line([P(.18, .2), P(.82, .86)], fill=RD, width=lw * 4); d.line([P(.82, .2), P(.18, .86)], fill=RD, width=lw * 4)
        lab = "IL LIQUORE DI MELE · SCHEMA"
    elif name in ("loans96", "loans96_big"):
        for j in range(7):
            o = j * .035
            d.rectangle([P(.14 + o, .14 + o), P(.6 + o, .5 + o)], fill=(230, 236, 226, 255), outline=INK, width=lw)
            d.text(P(.37 + o, .24 + o), "PRESTITO", font=f(.04), fill=INK, anchor="mm")
        d.text(P(.62, .82), "111", font=f(.16), fill=RD, anchor="mm")
        lab = "111 PRESTITI IN 4 MESI · SCHEMA"
    elif name == "townhouse96":
        d.rectangle([P(.3, .1), P(.7, .88)], fill=(150, 110, 90, 255), outline=INK, width=lw)
        for r in range(5):
            for c in range(2): d.rectangle([P(.36 + c * .16, .16 + r * .13), P(.48 + c * .16, .25 + r * .13)], fill=GLASS, outline=INK)
        d.rectangle([P(.45, .78), P(.55, .88)], fill=BRN, outline=INK)
        lab = "LA CASA IN CITTÀ · 5 PIANI · SCHEMA"
    elif name in ("farm96", "farm96_cows"):
        d.rectangle([P(.02, .7), P(.98, .9)], fill=GRASS)
        d.rectangle([P(.14, .38), P(.5, .72)], fill=(170, 60, 50, 255), outline=INK, width=lw)
        d.polygon([P(.1, .4), P(.32, .2), P(.54, .4)], fill=(120, 40, 36, 255), outline=INK)
        d.rectangle([P(.26, .54), P(.38, .72)], fill=WHT, outline=INK)
        if name == "farm96_cows":
            for x in (.66, .84):
                d.ellipse([P(x - .08, .56), P(x + .08, .68)], fill=WHT, outline=INK, width=lw); d.ellipse([P(x - .03, .58), P(x + .02, .63)], fill=INK)
                d.ellipse([P(x + .06, .54), P(x + .12, .62)], fill=WHT, outline=INK)
                for xx in (x - .06, x + .05): d.line([P(xx, .67), P(xx, .76)], fill=INK, width=lw * 2)
            lab = "LA FATTORIA DA LATTE · SCHEMA"
        else:
            d.polygon([P(.62, .62), P(.74, .48), P(.86, .62)], fill=(40, 80, 50, 255), outline=INK)
            lab = "LA TENUTA IN CAMPAGNA · SCHEMA"
    elif name in ("singsing96", "singsing96_night"):
        if name.endswith("night"): d.rectangle([P(0, .04), P(1, .8)], fill=(24, 28, 44, 255))
        d.rectangle([P(0, .78), P(1, .92)], fill=(50, 80, 120, 255))
        d.rectangle([P(.08, .36), P(.92, .78)], fill=(150, 146, 136, 255), outline=INK, width=lw)
        for r in range(3):
            for c in range(12): d.rectangle([P(.12 + c * .066, .42 + r * .11), P(.14 + c * .066, .48 + r * .11)], fill=INK)
        d.rectangle([P(.44, .24), P(.56, .36)], fill=(150, 146, 136, 255), outline=INK, width=lw)
        lab = "IL CARCERE DI SING SING · SCHEMA"
    elif name in ("train96",):
        d.rectangle([P(.02, .74), P(.98, .78)], fill=(90, 86, 80, 255))
        d.rectangle([P(.08, .4), P(.62, .72)], fill=(40, 60, 50, 255), outline=INK, width=lw)
        for x in (.14, .28, .42): d.rectangle([P(x, .46), P(x + .1, .56)], fill=GLASS, outline=INK)
        d.rectangle([P(.62, .48), P(.94, .72)], fill=DARK, outline=INK, width=lw); d.rectangle([P(.8, .32), P(.86, .48)], fill=DARK, outline=INK)
        for x in (.18, .4, .72, .86): d.ellipse([P(x - .05, .66), P(x + .05, .76)], fill=INK)
        d.text(P(.35, .66), "OSSINING", font=f(.04), fill=PAP, anchor="mm")
        lab = "IL TRENO PER SING SING · SCHEMA"
    elif name == "grandcentral96":
        d.rectangle([P(.04, .2), P(.96, .88)], fill=(190, 170, 140, 255), outline=INK, width=lw)
        for x in (.12, .4, .68):
            d.chord([P(x, .26), P(x + .2, .5)], 180, 360, fill=GLASS, outline=INK); d.rectangle([P(x, .38), P(x + .2, .7)], fill=GLASS, outline=INK)
        d.ellipse([P(.44, .08), P(.56, .2)], fill=PAP, outline=INK, width=lw)
        for j in range(14):
            x = .08 + j * .062; d.ellipse([P(x, .74), P(x + .04, .78)], fill=SKIN, outline=INK); d.rectangle([P(x - .005, .78), P(x + .045, .88)], fill=[DARK, BRN, NAVY][j % 3])
        lab = "LA STAZIONE · LA FOLLA · SCHEMA"
    elif name == "baseball96":
        d.line([P(.2, .84), P(.66, .2)], fill=WOOD, width=lw * 7)
        d.ellipse([P(.62, .58), P(.82, .78)], fill=WHT, outline=INK, width=lw)
        d.arc([P(.6, .6), P(.74, .76)], 300, 60, fill=RD, width=lw); d.arc([P(.7, .6), P(.84, .76)], 120, 240, fill=RD, width=lw)
        lab = "IL BASEBALL IN CARCERE · SCHEMA"
    elif name == "ramie96":
        d.rectangle([P(.02, .78), P(1, .9)], fill=(80, 60, 40, 255))
        for x in (.2, .4, .6, .8):
            d.line([P(x, .78), P(x, .28)], fill=GREEN, width=lw * 2)
            for y in (.34, .48, .62): d.ellipse([P(x - .07, y - .03), P(x, y + .03)], fill=GREEN, outline=INK); d.ellipse([P(x, y), P(x + .07, y + .06)], fill=GREEN, outline=INK)
        lab = "LA RAMIÈ, PIANTA DA FIBRA · SCHEMA"
    elif name == "ratio96":
        d.rectangle([P(.1, .2), P(.9, .76)], fill=INK, outline=GD, width=lw * 2)
        d.text(P(.5, .44), "15 : 1", font=f(.2), fill=WHT, anchor="mm")
        d.text(P(.5, .66), "DEBITI : CAPITALE", font=f(.05), fill=GD, anchor="mm")
        lab = "LA NUOVA REGOLA · SCHEMA"
    elif name == "rostrum96":
        d.rectangle([P(.1, .62), P(.9, .88)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.1, .56), P(.9, .62)], fill=BRN, outline=INK)
        d.ellipse([P(.64, .4), P(.8, .56)], fill=GD, outline=INK, width=lw)
        _man(d, P, lw, .38, .1, .5, coat=(60, 60, 70, 255), hair=(190, 190, 190, 255))
        lab = "LA TRIBUNA DELLA BORSA · SCHEMA"
    elif name == "harvard96":
        d.rectangle([P(.1, .3), P(.9, .86)], fill=(160, 70, 56, 255), outline=INK, width=lw)
        for r in range(3):
            for c in range(6): d.rectangle([P(.16 + c * .12, .38 + r * .15), P(.24 + c * .12, .48 + r * .15)], fill=WHT, outline=INK)
        d.polygon([P(.44, .3), P(.5, .1), P(.56, .3)], fill=WHT, outline=INK)
        lab = "UNIVERSITÀ · ANNI 1900 · SCHEMA"
    elif name == "oar96":
        d.rectangle([P(.02, .66), P(.98, .9)], fill=(50, 80, 130, 255))
        d.polygon([P(.1, .62), P(.9, .62), P(.84, .68), P(.16, .68)], fill=WOOD, outline=INK)
        for x in (.25, .4, .55, .7):
            d.ellipse([P(x - .025, .46), P(x + .025, .52)], fill=SKIN, outline=INK); d.rectangle([P(x - .03, .52), P(x + .03, .62)], fill=(160, 40, 40, 255), outline=INK)
            d.line([P(x, .58), P(x - .12, .8)], fill=WOOD, width=lw * 2)
        lab = "IL CANOTTAGGIO · SCHEMA"
    elif name == "pig96":
        d.ellipse([P(.22, .32), P(.78, .72)], fill=GD, outline=INK, width=lw)
        d.ellipse([P(.7, .44), P(.86, .58)], fill=GD, outline=INK, width=lw)
        d.polygon([P(.32, .34), P(.36, .22), P(.44, .32)], fill=GD, outline=INK)
        for x in (.32, .44, .58, .68): d.rectangle([P(x, .68), P(x + .05, .82)], fill=GD, outline=INK)
        d.ellipse([P(.66, .44), P(.69, .47)], fill=INK)
        lab = "IL CIONDOLO DEL CIRCOLO · SCHEMA"
    elif name == "debt96":
        d.rectangle([P(.12, .1), P(.88, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .18), "DEBITI", font=f(.07), fill=INK, anchor="mm")
        for j, (a_, b_) in enumerate((("APPLEJACK", "IN PERDITA"), ("WHISKY", "INVENDUTO"), ("AZIONI", "IN CALO"), ("PRESTITI", "IN AUMENTO"))):
            y = .32 + j * .13; d.text(P(.2, y), a_, font=f(.055), fill=INK, anchor="lm"); d.text(P(.8, y), b_, font=f(.06), fill=RD, anchor="rm")
        lab = "I CONTI · RICOSTRUZIONE"
    elif name == "sec96":
        d.rectangle([P(.04, .86), P(.96, .92)], fill=(90, 90, 96, 255))
        _facade(d, P, lw, .14, .2, .86, .86, cols=5, title="SEC", f=f(.07), col=(210, 214, 220, 255))
        lab = "SEC · L'AUTORITÀ DI BORSA · SCHEMA"
    elif name == "gratuity96":
        d.rectangle([P(.12, .1), P(.88, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "FONDO DI SOLIDARIETÀ", font=f(.055), fill=INK, anchor="mm")
        d.text(P(.5, .3), "BORSA DI NEW YORK", font=f(.045), fill=INK, anchor="mm")
        rows = [("TITOLI", "MANCANO"), ("CONTANTI", "MANCANO"), ("CUSTODE", "R. WHITNEY")]
        for j, (a_, b_) in enumerate(rows):
            y = .46 + j * .13; d.text(P(.18, y), a_, font=f(.05), fill=INK, anchor="lm"); d.text(P(.82, y), b_, font=f(.05), fill=RD, anchor="rm")
        lab = "IL FONDO · RICOSTRUZIONE"
    elif name == "share96":
        d.rectangle([P(.12, .16), P(.88, .8)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.16, .2), P(.84, .76)], outline=GD, width=lw * 2)
        d.text(P(.5, .32), "CERTIFICATO", font=f(.06), fill=INK, anchor="mm")
        d.text(P(.5, .46), "AZIONE", font=f(.11), fill=RD, anchor="mm")
        d.text(P(.5, .6), "N. 0000", font=f(.05), fill=INK, anchor="mm")
        d.ellipse([P(.68, .62), P(.8, .74)], fill=GD, outline=INK)
        lab = "UN'AZIONE · RICOSTRUZIONE"
    elif name == "school96":
        d.rectangle([P(.02, .82), P(.98, .9)], fill=GRASS)
        d.rectangle([P(.14, .42), P(.86, .82)], fill=(170, 80, 60, 255), outline=INK, width=lw)
        d.polygon([P(.1, .44), P(.5, .24), P(.9, .44)], fill=(90, 60, 50, 255), outline=INK)
        d.rectangle([P(.46, .1), P(.54, .3)], fill=WHT, outline=INK)
        for x in (.2, .32, .62, .74): d.rectangle([P(x, .52), P(x + .07, .64)], fill=WHT, outline=INK)
        d.rectangle([P(.44, .62), P(.56, .82)], fill=BRN, outline=INK)
        lab = "LA SCUOLA DI GROTON · SCHEMA"
    elif name == "time96":
        d.rectangle([P(.2, .08), P(.8, .9)], fill=(190, 40, 36, 255), outline=INK, width=lw)
        d.rectangle([P(.26, .2), P(.74, .78)], fill=PAP, outline=INK)
        _man(d, P, lw, .5, .26, .5, coat=(40, 44, 60, 255))
        d.text(P(.5, .14), "SETTIMANALE", font=f(.05), fill=WHT, anchor="mm"); d.text(P(.5, .84), "ANNI '30", font=f(.05), fill=WHT, anchor="mm")
        lab = "LA COPERTINA · RICOSTRUZIONE"
    elif name in ("bank96", "bank96_closed"):
        d.rectangle([P(.04, .86), P(.96, .92)], fill=(90, 90, 96, 255))
        _facade(d, P, lw, .14, .16, .86, .86, cols=5, title="BANCA", f=f(.06))
        if name == "bank96_closed":
            d.rectangle([P(.2, .46), P(.8, .6)], fill=RD, outline=INK, width=lw); d.text(P(.5, .53), "CHIUSA", font=f(.08), fill=WHT, anchor="mm")
        lab = "UNA BANCA · SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c96[k] = out
    return out


_prev_icon_96 = fx.icon
def _icon_96(name, size, color=None):
    if isinstance(name, str):
        m = spic96(name, size)
        if m is not None: return m
    return _prev_icon_96(name, size, color)
fx.icon = _icon_96
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_96
        except Exception: pass
