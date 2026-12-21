# Elementi grafici del caso 078 (il furto al museo Isabella Stewart Gardner, Boston, 18 marzo 1990).
# Tutto disegnato da codice: luoghi, opere e persone sono SCHEMI e SAGOME stilizzate. Nessuna foto, nessuna riproduzione delle opere.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "077-barings"))
from g77 import *
import g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Boston": (-71.06, 42.36), "Venezia": (12.33, 45.44), "Parigi": (2.35, 48.86), "New York": (-74.0, 40.71),
            "Filadelfia": (-75.17, 39.95), "Connecticut": (-72.68, 41.76), "Washington": (-77.04, 38.90), "Londra": (-0.13, 51.51),
            "Firenze": (11.25, 43.77), "Roma": (12.50, 41.90), "Brooklyn": (-73.95, 40.65), "Corsica": (9.0, 42.0), "Florida": (-81.5, 27.8)})

_c78 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
SKIN = (214, 178, 150, 255); NAVY = (36, 44, 78, 255); DARK = (30, 34, 40, 255); GILT = (196, 150, 60, 255); GILT2 = (150, 108, 40, 255)
CANV = (70, 62, 50, 255)

def _gilt(d, P, lw, x0, y0, x1, y1, empty=False):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=GILT, outline=GILT2, width=lw * 2)
    d.rectangle([P(x0 + .04, y0 + .04), P(x1 - .04, y1 - .04)], outline=(240, 210, 120, 255), width=lw)
    if empty:
        d.rectangle([P(x0 + .07, y0 + .07), P(x1 - .07, y1 - .07)], fill=(120, 30, 30, 255), outline=GILT2, width=lw)
        d.rectangle([P(x0 + .07, y0 + .07), P(x1 - .07, y1 - .07)], fill=None, outline=(90, 20, 20, 255))
    else:
        d.rectangle([P(x0 + .07, y0 + .07), P(x1 - .07, y1 - .07)], fill=CANV, outline=GILT2, width=lw)

def _person(d, P, lw, x, y, s, body=NAVY, hat=None, skirt=False):
    if skirt:
        d.polygon([P(x - .14 * s, y + .62 * s), P(x - .07 * s, y + .2 * s), P(x + .07 * s, y + .2 * s), P(x + .14 * s, y + .62 * s)], fill=body, outline=INK)
    else:
        d.rectangle([P(x - .09 * s, y + .2 * s), P(x + .09 * s, y + .62 * s)], fill=body, outline=INK)
    d.ellipse([P(x - .065 * s, y + .02 * s), P(x + .065 * s, y + .18 * s)], fill=SKIN, outline=INK, width=lw)
    if hat == "cop":
        d.rectangle([P(x - .08 * s, y - .01 * s), P(x + .08 * s, y + .05 * s)], fill=NAVY, outline=INK)
        d.rectangle([P(x - .1 * s, y + .04 * s), P(x + .1 * s, y + .065 * s)], fill=INK)
        d.ellipse([P(x - .02 * s, y + .0 * s), P(x + .02 * s, y + .035 * s)], fill=GD)
        d.ellipse([P(x - .055 * s, y + .27 * s), P(x - .02 * s, y + .31 * s)], fill=GD)
    elif hat == "lady":
        d.ellipse([P(x - .12 * s, y - .02 * s), P(x + .12 * s, y + .06 * s)], fill=INK)
    elif hat == "top":
        d.rectangle([P(x - .05 * s, y - .1 * s), P(x + .05 * s, y + .04 * s)], fill=INK); d.rectangle([P(x - .09 * s, y + .03 * s), P(x + .09 * s, y + .055 * s)], fill=INK)

def spic78(name, size):
    k = (name, size)
    if k in _c78: return _c78[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name in ("gilt78", "gilt78_empty", "gilt78_bare"):      # cornice dorata, piena o vuota
        _gilt(d, P, lw, .18, .1, .82, .84, empty=(name != "gilt78"))
        lab = None if name == "gilt78_bare" else ("LA CORNICE VUOTA" if name == "gilt78_empty" else "CORNICE · SCHEMA")
    elif name == "frames78":                                  # la parete con le cornici vuote
        d.rectangle([P(.04, .1), P(.96, .82)], fill=(110, 40, 40, 255), outline=INK, width=lw)
        for (x0, y0, x1, y1) in [(.1, .18, .36, .5), (.42, .14, .6, .4), (.66, .2, .9, .46), (.4, .48, .62, .76)]:
            _gilt(d, P, lw, x0, y0, x1, y1, empty=True)
        lab = "LE CORNICI VUOTE · SCHEMA"
    elif name == "concert78":                                 # Vermeer, Il concerto: sagoma
        _gilt(d, P, lw, .12, .12, .88, .8)
        d.rectangle([P(.2, .2), P(.8, .72)], fill=(150, 130, 100, 255))
        d.rectangle([P(.2, .56), P(.8, .72)], fill=(70, 60, 50, 255))
        d.rectangle([P(.28, .44), P(.5, .58)], fill=(80, 50, 40, 255))
        _person(d, P, lw, .36, .3, .5, body=(220, 210, 180, 255), skirt=True)
        _person(d, P, lw, .52, .3, .52, body=(120, 80, 50, 255))
        _person(d, P, lw, .66, .3, .5, body=(200, 170, 90, 255), skirt=True)
        lab = "VERMEER · IL CONCERTO · SAGOMA"
    elif name == "storm78":                                   # Rembrandt, la tempesta: sagoma
        _gilt(d, P, lw, .12, .1, .88, .84)
        d.rectangle([P(.2, .18), P(.8, .76)], fill=(60, 58, 54, 255))
        d.polygon([P(.2, .76), P(.2, .6), P(.35, .54), P(.5, .64), P(.66, .5), P(.8, .58), P(.8, .76)], fill=(40, 70, 80, 255))
        d.polygon([P(.34, .58), P(.62, .5), P(.58, .62), P(.38, .66)], fill=(110, 80, 40, 255), outline=INK)
        d.line([P(.48, .56), P(.44, .24)], fill=INK, width=lw * 2)
        d.polygon([P(.45, .26), P(.62, .3), P(.47, .5)], fill=(200, 190, 160, 255), outline=INK)
        d.polygon([P(.55, .18), P(.8, .18), P(.8, .34)], fill=(220, 200, 150, 255))
        lab = "REMBRANDT · LA TEMPESTA · SAGOMA"
    elif name == "couple78":                                  # Signora e gentiluomo in nero
        _gilt(d, P, lw, .14, .12, .86, .82)
        d.rectangle([P(.21, .19), P(.79, .75)], fill=(150, 140, 120, 255))
        _person(d, P, lw, .4, .26, .7, body=INK, skirt=True)
        _person(d, P, lw, .62, .24, .72, body=INK, hat="top")
        lab = "SIGNORA E GENTILUOMO IN NERO · SAGOMA"
    elif name == "etch78":                                    # l'acquaforte piccola come un francobollo
        d.rectangle([P(.3, .25), P(.7, .7)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.42, .38), P(.58, .56)], fill=(230, 220, 200, 255), outline=INK, width=lw)
        d.ellipse([P(.46, .41), P(.54, .5)], outline=INK, width=lw)
        d.text(P(.5, .78), "≈ 5 cm", font=f(.06), fill=GD, anchor="mm")
        lab = "AUTORITRATTO · ACQUAFORTE · SCHEMA"
    elif name == "obelisk78":                                 # Paesaggio con obelisco
        _gilt(d, P, lw, .12, .16, .88, .78)
        d.rectangle([P(.2, .24), P(.8, .7)], fill=(120, 130, 120, 255))
        d.polygon([P(.2, .7), P(.2, .56), P(.45, .5), P(.8, .58), P(.8, .7)], fill=(70, 80, 50, 255))
        d.polygon([P(.6, .56), P(.63, .3), P(.66, .56)], fill=(200, 190, 160, 255), outline=INK)
        lab = "FLINCK · PAESAGGIO CON OBELISCO · SAGOMA"
    elif name == "tortoni78":                                 # Manet, Chez Tortoni
        _gilt(d, P, lw, .2, .1, .8, .84)
        d.rectangle([P(.27, .17), P(.73, .77)], fill=(90, 80, 66, 255))
        _person(d, P, lw, .46, .28, .72, body=INK, hat="top")
        d.rectangle([P(.54, .58), P(.7, .62)], fill=(220, 210, 190, 255))
        lab = "MANET · CHEZ TORTONI · SAGOMA"
    elif name == "degas78":                                   # schizzi di Degas
        for j, (x, y, r) in enumerate([(.3, .35, -6), (.62, .3, 5), (.45, .6, -2)]):
            d.rectangle([P(x - .18, y - .14), P(x + .18, y + .14)], fill=PAP, outline=INK, width=lw)
            d.arc([P(x - .12, y - .04), P(x + .06, y + .1)], 180, 360, fill=INK, width=lw)
            d.line([P(x - .08, y + .03), P(x - .1, y + .1)], fill=INK, width=lw); d.line([P(x + .02, y + .03), P(x + .04, y + .1)], fill=INK, width=lw)
            d.ellipse([P(x - .03, y - .1), P(x + .01, y - .06)], outline=INK, width=lw)
        lab = "5 DISEGNI DI DEGAS · SCHEMA"
    elif name == "gu78":                                      # il gu cinese di bronzo
        d.polygon([P(.3, .14), P(.7, .14), P(.56, .44), P(.58, .56), P(.66, .84), P(.34, .84), P(.42, .56), P(.44, .44)], fill=(70, 120, 100, 255), outline=INK)
        for y in (.48, .52): d.line([P(.42, y), P(.58, y)], fill=GD, width=lw)
        lab = "IL GU CINESE · BRONZO · SCHEMA"
    elif name == "eagle78":                                   # il puntale con l'aquila
        d.rectangle([P(.47, .5), P(.53, .9)], fill=(120, 90, 50, 255), outline=INK)
        d.rectangle([P(.38, .44), P(.62, .5)], fill=GD, outline=INK)
        d.polygon([P(.5, .14), P(.56, .22), P(.8, .18), P(.62, .34), P(.56, .44), P(.44, .44), P(.38, .34), P(.2, .18), P(.44, .22)], fill=GD, outline=INK)
        lab = "IL PUNTALE CON L'AQUILA · SCHEMA"
    elif name == "flag78":                                    # la bandiera napoleonica incorniciata
        d.rectangle([P(.12, .12), P(.88, .78)], fill=(90, 70, 50, 255), outline=INK, width=lw)
        for j, c in enumerate([(40, 60, 140, 255), (236, 230, 220, 255), (190, 40, 40, 255)]):
            d.rectangle([P(.2 + .2 * j, .2), P(.4 + .2 * j, .6)], fill=c)
        d.line([P(.16, .68), P(.84, .68)], fill=(120, 90, 50, 255), width=lw * 3)
        d.polygon([P(.84, .62), P(.9, .68), P(.84, .74)], fill=GD)
        for x in (.16, .84):
            for y in (.16, .74): d.ellipse([P(x - .015, y - .015), P(x + .015, y + .015)], fill=GRY)
        lab = "BANDIERA E VITI · SCHEMA"
    elif name == "palazzo78":                                 # il museo: palazzo veneziano a Boston
        d.rectangle([P(.1, .2), P(.9, .84)], fill=(220, 200, 170, 255), outline=INK, width=lw)
        for r in range(3):
            for c in range(5):
                x = .18 + .15 * c; y = .28 + .18 * r
                d.rectangle([P(x, y + .04), P(x + .08, y + .14)], fill=(60, 70, 90, 255), outline=INK)
                d.pieslice([P(x, y), P(x + .08, y + .08)], 180, 360, fill=(60, 70, 90, 255), outline=INK)
        d.rectangle([P(.1, .16), P(.9, .2)], fill=(180, 150, 120, 255), outline=INK)
        lab = "IL PALAZZO-MUSEO · SCHEMA"
    elif name == "court78":                                   # il cortile interno con le piante
        d.rectangle([P(.08, .12), P(.92, .84)], fill=(230, 214, 186, 255), outline=INK, width=lw)
        for c in range(6):
            x = .14 + .13 * c
            d.rectangle([P(x, .5), P(x + .04, .8)], fill=(240, 236, 226, 255), outline=INK)
            d.pieslice([P(x - .03, .42), P(x + .1, .56)], 180, 360, outline=INK, width=lw)
        d.rectangle([P(.14, .74), P(.86, .84)], fill=(90, 140, 80, 255))
        for x in (.22, .4, .6, .78): d.ellipse([P(x - .06, .62), P(x + .06, .78)], fill=(60, 130, 70, 255), outline=INK)
        d.polygon([P(.08, .12), P(.5, .02), P(.92, .12)], fill=(160, 190, 210, 255), outline=INK)
        lab = "IL CORTILE · SCHEMA"
    elif name == "gondola78":                                 # Venezia
        d.rectangle([P(.06, .6), P(.94, .84)], fill=(40, 90, 120, 255))
        for c in range(4):
            x = .1 + .21 * c
            d.rectangle([P(x, .2), P(x + .18, .6)], fill=[(200, 120, 90, 255), (220, 190, 140, 255), (190, 160, 120, 255), (210, 140, 100, 255)][c], outline=INK)
            d.pieslice([P(x + .05, .28), P(x + .13, .36)], 180, 360, fill=DARK); d.rectangle([P(x + .05, .32), P(x + .13, .44)], fill=DARK)
        d.arc([P(.26, .62), P(.74, .78)], 0, 180, fill=INK, width=lw * 4)
        lab = "VENEZIA · CANAL GRANDE · SCHEMA"
    elif name == "isabella78":                                # sagoma di Isabella (non un ritratto)
        _person(d, P, lw, .5, .22, 1.0, body=(30, 28, 30, 255), hat=None, skirt=True)
        d.arc([P(.4, .38), P(.6, .48)], 0, 180, fill=(240, 236, 220, 255), width=lw * 3)
        lab = "ISABELLA STEWART GARDNER · SAGOMA"
    elif name == "will78":                                    # il testamento
        d.rectangle([P(.22, .1), P(.78, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "TESTAMENTO", font=f(.07), fill=INK, anchor="mm")
        for j in range(5): d.line([P(.3, .32 + .07 * j), P(.7, .32 + .07 * j)], fill=GRY, width=lw)
        d.text(P(.5, .7), "NULLA\nSI SPOSTA", font=f(.06), fill=RD, anchor="mm", align="center")
        lab = "IL TESTAMENTO · RICOSTRUZIONE"
    elif name == "cops78":                                    # i due finti poliziotti alla porta
        d.rectangle([P(.62, .14), P(.9, .86)], fill=(90, 60, 40, 255), outline=INK, width=lw)
        d.ellipse([P(.66, .5), P(.7, .54)], fill=GD)
        _person(d, P, lw, .24, .24, .98, hat="cop"); _person(d, P, lw, .46, .2, 1.05, hat="cop")
        lab = "DUE FINTI POLIZIOTTI · SAGOME"
    elif name == "buzzer78":                                  # il citofono della porta laterale
        d.rectangle([P(.3, .14), P(.7, .84)], fill=(160, 160, 166, 255), outline=INK, width=lw)
        for j in range(5): d.line([P(.38, .24 + .04 * j), P(.62, .24 + .04 * j)], fill=INK, width=lw)
        d.ellipse([P(.42, .52), P(.58, .68)], fill=RD, outline=INK, width=lw)
        lab = "IL CITOFONO · 1:24"
    elif name == "desk78":                                    # la scrivania con l'unico pulsante d'allarme
        d.rectangle([P(.1, .5), P(.9, .62)], fill=(120, 90, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.14, .62), P(.2, .86)], fill=(100, 74, 50, 255)); d.rectangle([P(.8, .62), P(.86, .86)], fill=(100, 74, 50, 255))
        for j in range(3): d.rectangle([P(.18 + .14 * j, .26), P(.3 + .14 * j, .44)], fill=DARK, outline=INK, width=lw)
        d.ellipse([P(.7, .38), P(.82, .5)], fill=RD, outline=INK, width=lw)
        d.text(P(.76, .3), "ALLARME", font=f(.05), fill=RD, anchor="mm")
        lab = "LA SCRIVANIA DI SICUREZZA · SCHEMA"
    elif name == "tape78":                                    # il rotolo di nastro adesivo
        d.ellipse([P(.18, .2), P(.66, .68)], fill=(160, 160, 166, 255), outline=INK, width=lw)
        d.ellipse([P(.3, .32), P(.54, .56)], fill=(70, 70, 76, 255), outline=INK, width=lw)
        d.polygon([P(.42, .62), P(.9, .62), P(.86, .7), P(.9, .78), P(.42, .78)], fill=(160, 160, 166, 255), outline=INK)
        lab = "NASTRO ADESIVO · SCHEMA"
    elif name == "sensor78":                                  # i tabulati dei sensori di movimento
        d.rectangle([P(.24, .08), P(.76, .88)], fill=(240, 236, 220, 255), outline=INK, width=lw)
        rows = ["01:24 PORTA", "01:48 SALA OL.", "01:51 GALLERIA", "02:28 ...", "02:40 PORTA", "02:45 PORTA"]
        for j, r in enumerate(rows):
            d.text(P(.3, .16 + .11 * j), r, font=font(TYPE, int(S * .045)), fill=INK, anchor="lm")
        lab = "SENSORI DI MOVIMENTO · RICOSTRUZIONE"
    elif name == "vhs78":                                     # le videocassette portate via
        for j in range(2):
            x = .18 + .1 * j; y = .3 + .12 * j
            d.rectangle([P(x, y), P(x + .5, y + .3)], fill=INK, outline=GRY, width=lw)
            d.ellipse([P(x + .08, y + .08), P(x + .2, y + .2)], fill=GRY); d.ellipse([P(x + .3, y + .08), P(x + .42, y + .2)], fill=GRY)
        lab = "LE VIDEOCASSETTE · SPARITE"
    elif name == "basement78":                                # il seminterrato
        d.rectangle([P(.08, .14), P(.92, .84)], fill=(50, 50, 56, 255), outline=INK, width=lw)
        d.line([P(.08, .26), P(.92, .26)], fill=GRY, width=lw * 4)
        for x in (.3, .7): d.line([P(x, .26), P(x, .84)], fill=GRY, width=lw * 3)
        d.rectangle([P(.56, .62), P(.88, .7)], fill=(110, 80, 50, 255))
        d.ellipse([P(.2, .14), P(.4, .24)], fill=(240, 230, 140, 255))
        lab = "IL SEMINTERRATO · SCHEMA"
    elif name == "reward78":                                  # il manifesto della ricompensa
        d.rectangle([P(.18, .08), P(.82, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "RICOMPENSA", font=f(.08), fill=RD, anchor="mm")
        d.text(P(.5, .44), "$10", font=f(.2), fill=INK, anchor="mm")
        d.text(P(.5, .6), "MILIONI", font=f(.08), fill=INK, anchor="mm")
        d.text(P(.5, .76), "13 OPERE", font=f(.06), fill=GRY, anchor="mm")
        lab = "LA RICOMPENSA · RICOSTRUZIONE"
    elif name == "letter78":                                  # la lettera anonima
        d.polygon([P(.14, .24), P(.86, .24), P(.86, .76), P(.14, .76)], fill=PAP, outline=INK)
        d.line([P(.14, .24), P(.5, .54), P(.86, .24)], fill=INK, width=lw)
        d.text(P(.5, .66), "ANONIMO", font=f(.06), fill=RD, anchor="mm")
        lab = "LA LETTERA ANONIMA · SCHEMA"
    elif name == "calendar_sp78":                             # la festa di San Patrizio
        d.ellipse([P(.3, .2), P(.5, .4)], fill=(50, 150, 80, 255)); d.ellipse([P(.5, .2), P(.7, .4)], fill=(50, 150, 80, 255)); d.ellipse([P(.4, .36), P(.6, .56)], fill=(50, 150, 80, 255))
        d.line([P(.5, .5), P(.56, .78)], fill=(40, 120, 60, 255), width=lw * 3)
        lab = "17 MARZO · SAN PATRIZIO"
    elif name == "fire78":                                    # il falso allarme antincendio
        d.ellipse([P(.26, .2), P(.74, .68)], fill=RD, outline=INK, width=lw)
        d.ellipse([P(.38, .32), P(.62, .56)], fill=(240, 200, 60, 255))
        d.text(P(.5, .78), "FUOCO? NO", font=f(.07), fill=PAP, anchor="mm")
        lab = "ALLARME ANTINCENDIO · SCHEMA"
    elif name == "car78":                                     # la piccola auto scura con portellone
        d.polygon([P(.12, .6), P(.2, .44), P(.62, .4), P(.82, .5), P(.9, .62), P(.9, .7), P(.12, .7)], fill=(40, 40, 50, 255), outline=INK)
        d.polygon([P(.26, .46), P(.6, .43), P(.72, .52), P(.26, .52)], fill=(120, 140, 160, 255))
        for x in (.28, .74): d.ellipse([P(x - .07, .64), P(x + .07, .78)], fill=INK, outline=GRY, width=lw)
        lab = "AUTO SCURA · SCHEMA"
    elif name == "fbi78":                                     # FBI 2013
        d.rectangle([P(.14, .2), P(.86, .76)], fill=NAVY, outline=GD, width=lw * 2)
        d.text(P(.5, .4), "FBI", font=f(.2), fill=GD, anchor="mm")
        d.text(P(.5, .62), "18 MARZO 2013", font=f(.06), fill=PAP, anchor="mm")
        lab = "L'ANNUNCIO · SCHEMA"
    elif name == "hourglass78":                               # la prescrizione
        d.polygon([P(.3, .14), P(.7, .14), P(.52, .48), P(.7, .84), P(.3, .84), P(.48, .48)], fill=(230, 220, 190, 255), outline=INK)
        d.polygon([P(.36, .84), P(.64, .84), P(.5, .64)], fill=GD)
        d.text(P(.5, .08), "1995", font=f(.07), fill=GD, anchor="mm")
        lab = "LA PRESCRIZIONE"
    elif name == "insurance78":                               # nessuna assicurazione
        d.polygon([P(.5, .12), P(.82, .24), P(.78, .6), P(.5, .84), P(.22, .6), P(.18, .24)], fill=(70, 90, 140, 255), outline=INK)
        d.line([P(.2, .2), P(.8, .8)], fill=RD, width=lw * 6)
        lab = "NESSUNA ASSICURAZIONE"
    elif name == "book78":                                    # il libro del 2026
        d.rectangle([P(.26, .12), P(.74, .86)], fill=(30, 40, 60, 255), outline=INK, width=lw)
        d.text(P(.5, .34), "13", font=f(.2), fill=GD, anchor="mm")
        d.text(P(.5, .56), "PERFECT\nFUGITIVES", font=f(.06), fill=PAP, anchor="mm", align="center")
        lab = "IL LIBRO · 2026"
    elif name == "door78":                                    # la porta laterale
        d.rectangle([P(.3, .1), P(.7, .88)], fill=(110, 76, 50, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.36, .18), P(.64, .46)], outline=INK, width=lw); d.rectangle([P(.36, .52), P(.64, .8)], outline=INK, width=lw)
        d.ellipse([P(.6, .48), P(.66, .54)], fill=GD)
        lab = "LA PORTA LATERALE · SCHEMA"
    elif name == "wallet78":                                  # il portafoglio
        d.rounded_rectangle([P(.2, .3), P(.8, .72)], radius=S * .04, fill=(110, 70, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .44), P(.8, .5)], fill=(90, 56, 30, 255))
        d.rectangle([P(.56, .38), P(.74, .48)], fill=PAP, outline=INK)
        lab = "IL PORTAFOGLIO"
    elif name == "computer78":                                # il computer dei sensori
        d.rectangle([P(.2, .16), P(.8, .6)], fill=DARK, outline=GRY, width=lw * 2)
        for j in range(4): d.text(P(.26, .24 + .08 * j), ["01:24 PORTA", "01:48 SALA", "01:51 GALL.", "02:45 PORTA"][j], font=font(TYPE, int(S * .045)), fill=(120, 230, 140, 255), anchor="lm")
        d.rectangle([P(.42, .6), P(.58, .7)], fill=GRY); d.rectangle([P(.28, .7), P(.72, .76)], fill=GRY)
        lab = "IL COMPUTER · I DATI RESTANO"
    elif name == "clima78":                                   # termometro e umidità: il clima delle sale
        d.rounded_rectangle([P(.42, .12), P(.58, .7)], radius=S * .08, fill=PAP, outline=INK, width=lw)
        d.ellipse([P(.36, .62), P(.64, .88)], fill=RD, outline=INK, width=lw)
        d.rectangle([P(.47, .4), P(.53, .7)], fill=RD)
        d.polygon([P(.76, .3), P(.84, .46), P(.68, .46)], fill=(80, 140, 210, 255)); d.ellipse([P(.68, .4), P(.84, .54)], fill=(80, 140, 210, 255))
        lab = "CLIMA DELLE SALE · SCHEMA"
    elif name == "harvard78":                                 # l'università / l'asta a Parigi se si cambia
        d.rectangle([P(.16, .3), P(.84, .8)], fill=(150, 40, 40, 255), outline=INK, width=lw)
        d.polygon([P(.12, .3), P(.5, .12), P(.88, .3)], fill=(170, 60, 50, 255), outline=INK)
        for x in (.26, .42, .58, .74): d.rectangle([P(x - .03, .4), P(x + .03, .74)], fill=PAP)
        lab = "SE SI CAMBIA: ASTA E UNIVERSITÀ"
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .034)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c78[k] = out
    return out

_prev_icon_78 = fx.icon
def _icon_78(name, size, color=None):
    if isinstance(name, str):
        m = spic78(name, size)
        if m is not None: return m
    return _prev_icon_78(name, size, color)
fx.icon = _icon_78
for _m in (g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_78
    except Exception: pass

def cover_folder78(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 78, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 078", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LE CORNICI\nVUOTE", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "BOSTON · 18 MARZO 1990", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

# ---------------- SCENOGRAFIA PRINCIPALE: la pianta del museo che si riempie (schema semplificato, non in scala)
ROOMS = {"desk": ("SCRIVANIA\nSICUREZZA", (80, 440, 360, 590), "PIANO TERRA"), "door": ("PORTA LATERALE", (80, 620, 360, 700), ""),
         "blue": ("SALA BLU\n(MANET)", (420, 470, 760, 700), "PIANO TERRA"), "base": ("SEMINTERRATO · LE GUARDIE", (80, 730, 760, 800), ""),
         "dutch": ("SALA OLANDESE", (840, 120, 1380, 420), "SECONDO PIANO"), "short": ("GALLERIA CORTA", (840, 450, 1380, 560), "SECONDO PIANO"),
         "titian": ("SALA DI TIZIANO\n(INTATTA)", (840, 620, 1380, 760), "TERZO PIANO"), "court": ("CORTILE", (420, 120, 760, 440), "")}
STEPS = [  # (stanze evidenziate, opere prese finora, titolo)
    ([], 0, "LA PIANTA · SCHEMA"),
    (["door"], 0, "1:24 · LA PORTA LATERALE"),
    (["door", "desk"], 0, "LA SCRIVANIA"),
    (["desk", "base"], 0, "IL SEMINTERRATO"),
    (["dutch"], 3, "1:48 · SALA OLANDESE"),
    (["dutch"], 6, "SALA OLANDESE"),
    (["short"], 12, "1:51 · GALLERIA CORTA"),
    (["blue"], 13, "LA SALA BLU"),
    (["desk", "door"], 13, "2:40-2:45 · L'USCITA"),
    (["titian"], 13, "QUELLO CHE NON PRENDONO"),
]
_plan = {}
def plan_img(n):
    if n in _plan: return _plan[n]
    hl, taken, tit = STEPS[n]
    W_, H_ = 1500, 860
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    f = font(OSW, 30, 700); fs = font(COURR, 22)
    d.text((80, 60), "MUSEO GARDNER · PIANTA SEMPLIFICATA", font=font(OSW, 32, 700), fill=GD, anchor="lm")
    for key, (lab, box, floor) in ROOMS.items():
        on = key in hl
        fill = (150, 60, 50, 255) if on else ((60, 80, 60, 255) if key == "court" else (52, 58, 66, 255))
        d.rectangle(box, fill=fill, outline=(220, 200, 160, 255) if on else (140, 140, 140, 255), width=4 if on else 2)
        d.multiline_text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), lab, font=f, fill=WHITE + (255,), anchor="mm", align="center")
        if floor: d.text((box[0] + 8, box[1] + 6), floor, font=font(COURR, 18), fill=(200, 190, 170, 255), anchor="la")
    d.line([(800, 110), (800, 800)], fill=(110, 110, 110, 255), width=2)
    # contatore delle opere
    for j in range(13):
        x = 1450 + 0; y = 130 + j * 48
        c = (200, 50, 40, 255) if j < taken else (70, 74, 80, 255)
        d.rectangle([1410, y, 1460, y + 38], fill=c, outline=(200, 190, 170, 255), width=2)
    d.text((1435, 790), f"{taken}/13", font=font(OSW, 30, 700), fill=GD, anchor="mm")
    d.text((W_ - 20, H_ - 14), "schema semplificato · non in scala · posizioni indicative", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    _plan[n] = im
    return im
