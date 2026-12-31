# Elementi grafici del caso 099 (Stéphane Breitwieser, il cameriere che rubò 239 opere dai musei d'Europa, 1995-2001; processi 2003 e 2005).
# Tutto disegnato da codice: persone come SAGOME, opere e oggetti come SCHEMI generici (nessuna riproduzione di opere reali). Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "098-piltdown"))
sys.path.insert(0, os.path.join(HERE, "..", "097-bancorio"))
sys.path.insert(0, os.path.join(HERE, "..", "096-whitney"))
from g98 import *
import g98, fx, fi

WPL.update({"Mulhouse": (7.34, 47.75), "Eschentzwiller": (7.40, 47.71), "Basilea": (7.59, 47.56), "Lucerna": (8.31, 47.05), "Gruyères": (7.08, 46.58),
            "Bulle": (7.06, 46.62), "Baden-Baden": (8.24, 48.76), "Anversa": (4.40, 51.22), "Blois": (1.33, 47.59), "Montpellier": (3.88, 43.61),
            "Bruxelles": (4.35, 50.85), "Strasburgo": (7.75, 48.58), "Thann": (7.10, 47.81), "Amsterdam": (4.90, 52.37), "Vienna": (16.37, 48.21),
            "Copenaghen": (12.57, 55.68), "Marmoutier": (7.38, 48.69), "Friburgo CH": (7.16, 46.80), "Parigi": (2.35, 48.86), "Zurigo": (8.54, 47.37),
            "Saint-Louis-lès-Bitche": (7.36, 49.0), "New York": (-74.0, 40.71)})

_c99 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
DARK = (34, 36, 42, 255); WHT = (240, 238, 232, 255); WOOD = (150, 104, 62, 255); BRASS = (200, 160, 70, 255); BLU = (60, 110, 190, 255)
WATER = (60, 96, 120, 255); GRN = (80, 110, 60, 255); SILV = (190, 196, 204, 255); IVO = (232, 220, 190, 255)


def _frame(d, P, x0, y0, x1, y1, lw, kind=0, empty=False):
    """cornice dorata con un dipinto generico (forme astratte, nessuna opera reale)"""
    d.rectangle([P(x0, y0), P(x1, y1)], fill=BRASS, outline=INK, width=lw)
    m = min(x1 - x0, y1 - y0) * .12
    if empty:
        d.rectangle([P(x0 + m, y0 + m), P(x1 - m, y1 - m)], fill=(60, 58, 54, 255), outline=INK, width=lw)
        return
    pal = [((90, 70, 50, 255), (210, 170, 130, 255)), ((50, 70, 60, 255), (160, 180, 120, 255)), ((40, 50, 80, 255), (200, 180, 150, 255)), ((70, 40, 40, 255), (220, 190, 150, 255))]
    bg, fg = pal[kind % 4]
    d.rectangle([P(x0 + m, y0 + m), P(x1 - m, y1 - m)], fill=bg, outline=INK, width=lw)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = (x1 - x0 - 2 * m), (y1 - y0 - 2 * m)
    if kind % 2 == 0:  # ritratto generico: busto stilizzato
        d.ellipse([P(cx - w * .14, cy - h * .3), P(cx + w * .14, cy - h * .02)], fill=fg)
        d.pieslice([P(cx - w * .3, cy - h * .02), P(cx + w * .3, cy + h * .6)], 180, 360, fill=fg)
    else:  # paesaggio generico
        d.rectangle([P(x0 + m, cy + h * .1), P(x1 - m, y1 - m)], fill=fg)
        d.ellipse([P(cx + w * .1, cy - h * .35), P(cx + w * .3, cy - h * .15)], fill=(230, 210, 150, 255))


def spic99(name, size):
    k = (name, size)
    if k in _c99: return _c99[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name == "portrait99":
        _frame(d, P, .26, .12, .74, .86, lw, 0); lab = "UN PICCOLO RITRATTO · SCHEMA"
    elif name == "land99":
        _frame(d, P, .1, .24, .9, .78, lw, 1); lab = "UN PAESAGGIO · SCHEMA"
    elif name == "cranach99":
        _frame(d, P, .24, .1, .76, .86, lw, 2)
        d.text(P(.5, .5), "XVI SEC.", font=f(.07), fill=PAP, anchor="mm"); lab = "LA «SIBILLA DI CLEVES» · SCHEMA"
    elif name == "empty99":
        _frame(d, P, .22, .14, .78, .84, lw, 0, empty=True)
        d.text(P(.5, .49), "?", font=f(.2), fill=RD, anchor="mm"); lab = "LA CORNICE VUOTA"
    elif name == "cut99":
        _frame(d, P, .22, .14, .78, .84, lw, 0, empty=True)
        d.line([P(.31, .23), P(.69, .23), P(.69, .75), P(.31, .75), P(.31, .23)], fill=RD, width=lw * 2)
        lab = "TELA TOLTA DALLA CORNICE"
    elif name == "horn99":
        d.arc([P(.18, .2), P(.82, .84)], 200, 520, fill=BRASS, width=lw * 6)
        d.polygon([P(.16, .52), P(.04, .38), P(.04, .7)], fill=BRASS, outline=INK)
        d.ellipse([P(.74, .46), P(.84, .56)], fill=BRASS, outline=INK, width=lw)
        lab = "IL CORNO ANTICO · SCHEMA"
    elif name == "oldobj99":
        d.rectangle([P(.12, .6), P(.88, .86)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.18, .2), P(.82, .6)], fill=(200, 220, 230, 90), outline=INK, width=lw)
        d.text(P(.5, .4), "XVIII SEC.", font=f(.08), fill=PAP, anchor="mm")
        d.text(P(.5, .73), "OGGETTO DA MUSEO", font=f(.06), fill=PAP, anchor="mm"); lab = "IL PRIMO FURTO · SCHEMA"
    elif name == "case99":
        d.rectangle([P(.12, .62), P(.88, .88)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.16, .22), P(.84, .62)], fill=(180, 210, 230, 120), outline=INK, width=lw)
        for x in (.3, .5, .7): d.ellipse([P(x - .06, .42), P(x + .06, .54)], fill=SILV, outline=INK, width=lw)
        lab = "LA VETRINA · SCHEMA"
    elif name == "ivory99":
        for x in (.36, .64):
            d.ellipse([P(x - .06, .2), P(x + .06, .32)], fill=IVO, outline=INK, width=lw)
            d.rounded_rectangle([P(x - .08, .32), P(x + .08, .76)], radius=int(S * .04), fill=IVO, outline=INK, width=lw)
        d.rectangle([P(.2, .76), P(.8, .84)], fill=WOOD, outline=INK, width=lw); lab = "STATUETTA IN AVORIO · SCHEMA"
    elif name == "silver99":
        d.polygon([P(.14, .6), P(.86, .6), P(.76, .74), P(.24, .74)], fill=SILV, outline=INK)
        d.line([P(.5, .6), P(.5, .16)], fill=INK, width=lw * 2)
        d.polygon([P(.5, .2), P(.74, .5), P(.5, .5)], fill=WHT, outline=INK)
        d.polygon([P(.48, .24), P(.28, .5), P(.48, .5)], fill=WHT, outline=INK); lab = "NAVE IN ARGENTO · SCHEMA"
    elif name == "chalice99":
        d.polygon([P(.3, .18), P(.7, .18), P(.6, .44), P(.4, .44)], fill=GD, outline=INK)
        d.rectangle([P(.47, .44), P(.53, .72)], fill=GD, outline=INK)
        d.ellipse([P(.3, .7), P(.7, .82)], fill=GD, outline=INK, width=lw); lab = "CALICE · SCHEMA"
    elif name == "watch99":
        d.ellipse([P(.22, .22), P(.78, .78)], fill=GD, outline=INK, width=lw * 2)
        d.ellipse([P(.28, .28), P(.72, .72)], fill=WHT, outline=INK, width=lw)
        d.line([P(.5, .5), P(.5, .34)], fill=INK, width=lw * 2); d.line([P(.5, .5), P(.62, .56)], fill=INK, width=lw * 2)
        d.rectangle([P(.46, .14), P(.54, .22)], fill=GD, outline=INK); lab = "OROLOGIO ANTICO · SCHEMA"
    elif name == "tray99":
        d.ellipse([P(.12, .5), P(.88, .62)], fill=SILV, outline=INK, width=lw)
        for x in (.36, .56):
            d.polygon([P(x - .05, .5), P(x + .05, .5), P(x + .03, .3), P(x - .03, .3)], fill=(200, 220, 230, 200), outline=INK)
        d.rectangle([P(.42, .62), P(.58, .9)], fill=WHT, outline=INK, width=lw); lab = "IL CAMERIERE"
    elif name == "coat99":
        d.polygon([P(.3, .16), P(.7, .16), P(.84, .3), P(.8, .88), P(.2, .88), P(.16, .3)], fill=(70, 70, 80, 255), outline=INK)
        d.line([P(.5, .2), P(.5, .88)], fill=INK, width=lw)
        for y in (.36, .52, .68): d.ellipse([P(.53, y), P(.57, y + .04)], fill=GD)
        lab = "IL CAPPOTTO"
    elif name == "bag99":
        d.rounded_rectangle([P(.24, .26), P(.76, .86)], radius=int(S * .08), fill=(90, 110, 80, 255), outline=INK, width=lw)
        d.arc([P(.36, .1), P(.64, .38)], 180, 360, fill=INK, width=lw * 2)
        d.rectangle([P(.32, .5), P(.68, .66)], fill=(70, 90, 60, 255), outline=INK, width=lw); lab = "LO ZAINO"
    elif name == "card99":
        for j in range(3):
            o = j * .05
            d.rectangle([P(.16 + o, .22 + o), P(.78 + o, .66 + o)], fill=PAP, outline=INK, width=lw)
        d.text(P(.57, .5), "N. 172", font=f(.08), fill=RD, anchor="mm")
        for j in range(3): d.line([P(.34, .6 + j * .06), P(.82, .6 + j * .06)], fill=GRY, width=lw)
        lab = "LO SCHEDARIO · RICOSTRUZIONE"
    elif name == "books99":
        for j, c in enumerate([(120, 50, 40, 255), (50, 80, 120, 255), (70, 100, 60, 255), (140, 110, 50, 255)]):
            d.rectangle([P(.2 + j * .15, .24 + (j % 2) * .04), P(.33 + j * .15, .84)], fill=c, outline=INK, width=lw)
        lab = "BIBLIOTECHE E CATALOGHI"
    elif name == "house99":
        d.rectangle([P(.16, .42), P(.84, .86)], fill=(220, 200, 170, 255), outline=INK, width=lw)
        d.polygon([P(.1, .42), P(.5, .14), P(.9, .42)], fill=(150, 70, 50, 255), outline=INK)
        d.rectangle([P(.42, .24), P(.58, .36)], fill=(240, 220, 120, 255), outline=INK, width=lw)
        for x in (.28, .72): d.rectangle([P(x - .07, .52), P(x + .07, .66)], fill=(150, 180, 200, 255), outline=INK, width=lw)
        d.rectangle([P(.44, .66), P(.56, .86)], fill=WOOD, outline=INK, width=lw); lab = "LA CASA DELLA MADRE · SCHEMA"
    elif name == "canal99":
        d.rectangle([P(.04, .3), P(.96, .42)], fill=GRN); d.rectangle([P(.04, .72), P(.96, .84)], fill=GRN)
        d.rectangle([P(.04, .42), P(.96, .72)], fill=WATER)
        for j in range(5): d.arc([P(.1 + j * .17, .5), P(.24 + j * .17, .6)], 200, 340, fill=(140, 180, 200, 255), width=lw)
        d.text(P(.5, .2), "RODANO-RENO", font=f(.08), fill=PAP, anchor="mm"); lab = "IL CANALE · SCHEMA"
    elif name == "dive99":
        d.rectangle([P(.04, .42), P(.96, .86)], fill=WATER)
        d.ellipse([P(.42, .5), P(.58, .62)], fill=(40, 40, 46, 255), outline=INK, width=lw)
        for (x, y) in [(.24, .74), (.7, .78), (.56, .7)]:
            d.rounded_rectangle([P(x - .05, y - .04), P(x + .05, y + .04)], radius=int(S * .02), fill=SILV, outline=INK, width=lw)
        d.text(P(.5, .28), "≈ 100 OGGETTI", font=f(.1), fill=GD, anchor="mm"); lab = "RECUPERATI DAL FONDO"
    elif name == "trash99":
        d.rectangle([P(.28, .3), P(.72, .86)], fill=GRY, outline=INK, width=lw)
        d.rectangle([P(.24, .22), P(.76, .3)], fill=(90, 90, 96, 255), outline=INK, width=lw)
        for x in (.38, .5, .62): d.line([P(x, .38), P(x, .8)], fill=INK, width=lw)
        lab = "DISTRUTTI · NON TORNERANNO"
    elif name == "dog99":
        d.ellipse([P(.2, .44), P(.7, .7)], fill=(170, 130, 90, 255), outline=INK, width=lw)
        d.ellipse([P(.62, .3), P(.84, .5)], fill=(170, 130, 90, 255), outline=INK, width=lw)
        d.polygon([P(.66, .32), P(.7, .2), P(.74, .32)], fill=(140, 100, 70, 255), outline=INK)
        for x in (.28, .4, .54, .64): d.rectangle([P(x, .66), P(x + .04, .84)], fill=(150, 110, 80, 255), outline=INK)
        d.line([P(.2, .5), P(.1, .38)], fill=INK, width=lw * 2); lab = "UN PASSANTE CON IL CANE"
    elif name == "guard99":
        d.ellipse([P(.38, .14), P(.62, .38)], fill=(210, 170, 130, 255), outline=INK, width=lw)
        d.rectangle([P(.34, .1), P(.66, .18)], fill=(40, 50, 80, 255))
        d.rounded_rectangle([P(.3, .38), P(.7, .86)], radius=int(S * .06), fill=(40, 50, 80, 255), outline=INK, width=lw)
        d.text(P(.5, .56), "MUSEO", font=f(.07), fill=GD, anchor="mm"); lab = "IL CUSTODE · SAGOMA"
    elif name == "eye99":
        d.ellipse([P(.12, .34), P(.88, .66)], fill=WHT, outline=INK, width=lw * 2)
        d.ellipse([P(.4, .38), P(.6, .62)], fill=BLU, outline=INK, width=lw); d.ellipse([P(.46, .45), P(.54, .55)], fill=INK)
        lab = "LO RICONOSCONO"
    elif name == "court99":
        d.rectangle([P(.12, .4), P(.88, .86)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.polygon([P(.08, .4), P(.5, .16), P(.92, .4)], fill=(150, 140, 120, 255), outline=INK)
        for x in (.24, .4, .6, .76): d.rectangle([P(x - .03, .44), P(x + .03, .82)], fill=WHT, outline=INK, width=lw)
        lab = "IL TRIBUNALE · SCHEMA"
    elif name == "ebay99":
        d.rounded_rectangle([P(.12, .2), P(.88, .76)], radius=int(S * .03), fill=(30, 34, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.16, .24), P(.84, .7)], fill=WHT)
        d.ellipse([P(.22, .34), P(.42, .54)], fill=(160, 200, 230, 200), outline=INK, width=lw)
        d.text(P(.62, .38), "IN VENDITA", font=f(.06), fill=INK, anchor="mm"); d.text(P(.62, .5), "ASTA ONLINE", font=f(.05), fill=GRY, anchor="mm")
        d.rectangle([P(.4, .76), P(.6, .84)], fill=GRY); lab = "UN ANNUNCIO ONLINE · SCHEMA"
    elif name == "weight99":
        d.ellipse([P(.2, .34), P(.8, .84)], fill=(170, 210, 235, 230), outline=INK, width=lw * 2)
        for j, c in enumerate([RD, GD, BLU, GRN]):
            a_ = j * 1.57; d.ellipse([P(.5 + .12 * math.cos(a_) - .06, .6 + .1 * math.sin(a_) - .06), P(.5 + .12 * math.cos(a_) + .06, .6 + .1 * math.sin(a_) + .06)], fill=c)
        lab = "FERMACARTE IN CRISTALLO · XIX SEC."
    elif name == "buckets99":
        for x in (.32, .68):
            d.polygon([P(x - .16, .36), P(x + .16, .36), P(x + .12, .84), P(x - .12, .84)], fill=GRY, outline=INK)
            for j in range(3): d.rectangle([P(x - .12, .3 - j * .04), P(x + .12, .36 - j * .04)], fill=(110, 160, 100, 255), outline=INK)
        d.text(P(.5, .14), "163.000 €", font=f(.1), fill=GD, anchor="mm"); lab = "CONTANTI NEI SECCHI · 2019"
    elif name == "coins99":
        for (x, y) in [(.34, .5), (.56, .44), (.5, .66), (.7, .62)]:
            d.ellipse([P(x - .12, y - .12), P(x + .12, y + .12)], fill=(180, 140, 80, 255), outline=INK, width=lw)
            d.ellipse([P(x - .07, y - .07), P(x + .07, y + .07)], outline=(120, 90, 50, 255), width=lw)
        lab = "MONETE ROMANE · SCHEMA"
    elif name == "bookfin99":
        d.rectangle([P(.24, .12), P(.76, .86)], fill=(30, 30, 34, 255), outline=INK, width=lw)
        d.text(P(.5, .34), "THE ART", font=f(.08), fill=PAP, anchor="mm"); d.text(P(.5, .44), "THIEF", font=f(.08), fill=PAP, anchor="mm")
        d.rectangle([P(.36, .54), P(.64, .72)], fill=BRASS, outline=INK); d.text(P(.5, .8), "2023", font=f(.06), fill=GD, anchor="mm")
        lab = "IL LIBRO DI FINKEL · SCHEMA"
    elif name == "bookconf99":
        d.rectangle([P(.24, .12), P(.76, .86)], fill=(120, 30, 30, 255), outline=INK, width=lw)
        d.text(P(.5, .34), "CONFESSIONS", font=f(.06), fill=PAP, anchor="mm"); d.text(P(.5, .44), "D'UN VOLEUR", font=f(.06), fill=PAP, anchor="mm")
        d.text(P(.5, .8), "2006", font=f(.06), fill=GD, anchor="mm"); lab = "L'AUTOBIOGRAFIA · SCHEMA"
    elif name == "letter99":
        d.rectangle([P(.16, .12), P(.84, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "DAL CARCERE", font=f(.06), fill=INK, anchor="mm")
        fh = font(SERIF, int(S * .05))
        for j, t in enumerate(["Gentile direttore,", "la sua sala ha", "un punto debole...", "", "consigli di sicurezza"]):
            d.text(P(.22, .32 + j * .1), t, font=fh, fill=(30, 40, 90, 255), anchor="lm")
        lab = "LETTERE AI MUSEI · RICOSTRUZIONE"
    elif name == "castle99":
        d.rectangle([P(.16, .44), P(.84, .86)], fill=(190, 180, 160, 255), outline=INK, width=lw)
        for x in (.16, .7): d.rectangle([P(x, .26), P(x + .14, .86)], fill=(170, 160, 140, 255), outline=INK, width=lw)
        for x in (.16, .7): d.polygon([P(x - .02, .26), P(x + .07, .12), P(x + .16, .26)], fill=(110, 60, 50, 255), outline=INK)
        d.rectangle([P(.45, .66), P(.55, .86)], fill=DARK); lab = "UN CASTELLO-MUSEO · SCHEMA"
    elif name == "smallmus99":
        d.rectangle([P(.14, .4), P(.86, .86)], fill=(220, 210, 190, 255), outline=INK, width=lw)
        d.polygon([P(.1, .4), P(.5, .18), P(.9, .4)], fill=(160, 120, 100, 255), outline=INK)
        d.rectangle([P(.44, .62), P(.56, .86)], fill=WOOD, outline=INK, width=lw)
        d.text(P(.5, .52), "MUSEO", font=f(.07), fill=INK, anchor="mm"); lab = "UN PICCOLO MUSEO DI PROVINCIA"
    elif name == "fire99":
        d.rectangle([P(.2, .76), P(.8, .84)], fill=WOOD, outline=INK, width=lw)
        d.polygon([P(.3, .76), P(.4, .4), P(.5, .6), P(.58, .3), P(.7, .76)], fill=(230, 130, 40, 255), outline=INK)
        d.polygon([P(.42, .76), P(.5, .56), P(.6, .76)], fill=(250, 210, 80, 255))
        lab = "BRUCIATI · SECONDO LA CONFESSIONE"
    elif name == "virgin99":
        d.polygon([P(.5, .14), P(.66, .3), P(.7, .84), P(.3, .84), P(.34, .3)], fill=(200, 180, 140, 255), outline=INK)
        d.ellipse([P(.42, .16), P(.58, .32)], fill=(220, 200, 160, 255), outline=INK, width=lw)
        lab = "STATUA MEDIEVALE · SCHEMA"
    elif name == "value99":
        d.text(P(.5, .3), "?", font=f(.3), fill=RD, anchor="mm")
        d.text(P(.5, .62), "20 MLN $", font=f(.08), fill=PAP, anchor="mm"); d.text(P(.5, .74), "o 2 MLD €?", font=f(.08), fill=GD, anchor="mm")
        lab = "STIME CHE NON COINCIDONO"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c99[k] = out
    return out


def room99_img(n, W_=1400, H_=640):
    """SCENOGRAFIA PRINCIPALE: la camera nella casa della madre che si riempie (schema, contenuto indicativo)
    0 vuota · 1 primo oggetto · 2 il primo quadro · 3 la Sibilla · 4 pareti piene · 5 il conteggio · 6 novembre 2001: vuota · 7 cosa resta · 8 2019"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    S = W_ / 1400.; P = lambda x, y: (x * S, y * S); lw = max(2, int(3 * S))
    fo = font(OSW, int(30 * S), 700); fs = font(COURR, int(20 * S))
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    # stanza in prospettiva semplice
    d.polygon([P(60, 60), P(880, 60), P(780, 150), P(160, 150)], fill=(70, 62, 56, 255))
    d.rectangle([P(160, 150), P(780, 470)], fill=(110, 92, 74, 255), outline=INK, width=lw)
    d.polygon([P(60, 60), P(160, 150), P(160, 470), P(60, 600)], fill=(92, 78, 64, 255), outline=INK)
    d.polygon([P(880, 60), P(780, 150), P(780, 470), P(880, 600)], fill=(92, 78, 64, 255), outline=INK)
    d.polygon([P(60, 600), P(160, 470), P(780, 470), P(880, 600)], fill=(80, 60, 44, 255), outline=INK)
    # letto
    d.rectangle([P(300, 430), P(640, 520)], fill=(170, 60, 60, 255), outline=INK, width=lw)
    d.rectangle([P(300, 410), P(360, 450)], fill=WHT, outline=INK, width=lw)
    slots = [(190, 190, 250, 260), (270, 170, 360, 260), (380, 180, 450, 250), (470, 165, 580, 255), (600, 185, 660, 245), (680, 170, 760, 260),
             (190, 290, 270, 370), (290, 280, 350, 340), (580, 280, 650, 350), (670, 290, 760, 380), (370, 280, 430, 330), (450, 290, 540, 350)]
    nf = {0: 0, 1: 0, 2: 1, 3: 2, 4: 12, 5: 12, 6: 0, 7: 0, 8: 0}[n]
    for j in range(nf):
        x0, y0, x1, y1 = slots[j]
        _frame(d, P, x0, y0, x1, y1, lw, j)
        if n == 3 and j == 1:
            d.rectangle([P(x0 - 6, y0 - 6), P(x1 + 6, y1 + 6)], outline=RD, width=lw * 2)
    if n in (6, 7, 8):
        for j in range(12):
            x0, y0, x1, y1 = slots[j]
            d.rectangle([P(x0, y0), P(x1, y1)], outline=(80, 66, 54, 255), width=lw)
    # mensole con oggetti
    if n >= 1 and n not in (6, 7, 8):
        d.rectangle([P(80, 200), P(150, 210)], fill=WOOD); d.rectangle([P(790, 200), P(860, 210)], fill=WOOD)
        d.ellipse([P(95, 170), P(130, 200)], fill=SILV, outline=INK)
        if n >= 4:
            d.rectangle([P(80, 320), P(150, 330)], fill=WOOD); d.rectangle([P(790, 320), P(860, 330)], fill=WOOD)
            for x in (88, 118): d.rectangle([P(x, 285), P(x + 22, 320)], fill=GD, outline=INK)
            for x in (800, 830): d.ellipse([P(x, 290), P(x + 26, 320)], fill=IVO, outline=INK)
            d.polygon([P(805, 200), P(845, 200), P(835, 165), P(815, 165)], fill=SILV, outline=INK)
    # colonna destra: scheda
    d.rectangle([P(920, 60), P(1360, 600)], fill=(20, 18, 16, 255), outline=GD, width=lw)
    d.text(P(1140, 100), "LA CAMERA DEL TESORO", font=fo, fill=GD, anchor="mm")
    rows = []
    if n >= 1: rows.append(("1994-1995", "PRIMI FURTI", 1))
    if n >= 2: rows.append(("1995", "IL PRIMO QUADRO", 2))
    if n >= 3: rows.append(("1995", "LA «SIBILLA»", 3))
    if n >= 4: rows.append(("1995-2001", "PARETI PIENE", 4))
    if n >= 5: rows.append(("CONFESSATI", "239 PEZZI", 5))
    if n >= 6: rows.append(("NOV. 2001", "LA CAMERA SI SVUOTA", 6))
    if n >= 7: rows.append(("RECUPERATI", "≈ 100-110", 7)); rows.append(("PERDUTI", "≈ 60 DIPINTI", 7))
    if n >= 8: rows.append(("2019", "DI NUOVO FERMATO", 8))
    for j, (a_, b_, k) in enumerate(rows[-7:]):
        y = 160 + j * 62; c = RD if k == n else PAP
        d.text(P(940, y), a_, font=fs, fill=(170, 160, 140, 255), anchor="lm")
        d.text(P(1340, y + 24), b_, font=fo, fill=c, anchor="rm")
    if n == 6:
        st = stamp_img("VUOTA", size=int(80 * S), rot=-10); im.alpha_composite(st, (int(330 * S), int(250 * S)))
    d.text(P(20, 16), "SCHEMA", font=font(OSW, int(30 * S), 700), fill=GD, anchor="la")
    d.text(P(W_ / S - 20, 625), "ricostruzione grafica · forme generiche, nessuna opera reale riprodotta · non in scala", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


def mus99_img(n, W_=1400, H_=640):
    """SCENOGRAFIA DEI FURTI: la sala di un piccolo museo durante l'orario di visita (schema generico, non un museo preciso)
    0 sala · 1 visitatori · 2 una coppia · 3 lei guarda il corridoio · 4 il quadro sparisce · 5 escono tra i visitatori · 6 chi se ne accorge, e quando"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    S = W_ / 1400.; P = lambda x, y: (x * S, y * S); lw = max(2, int(3 * S))
    fo = font(OSW, int(28 * S), 700); fs = font(COURR, int(20 * S))
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    d.rectangle([P(80, 90), P(1320, 560)], fill=(66, 60, 54, 255), outline=INK, width=lw * 2)
    d.text(P(700, 70), "UNA SALA DI UN PICCOLO MUSEO · ORARIO DI VISITA", font=fo, fill=PAP, anchor="mm")
    # quadri sulle pareti
    for j, x in enumerate((200, 420, 640, 860, 1080)):
        if n >= 4 and j == 2:
            _frame(d, P, x, 120, x + 120, 220, lw, j, empty=True)
        else:
            _frame(d, P, x, 120, x + 120, 220, lw, j)
    d.rectangle([P(1200, 300), P(1320, 400)], fill=(30, 34, 40, 255))
    d.text(P(1260, 350), "USCITA", font=fs, fill=GD, anchor="mm")
    def dot(x, y, c, t=None):
        d.ellipse([P(x - 16, y - 16), P(x + 16, y + 16)], fill=c, outline=INK, width=lw)
        if t: d.text(P(x, y + 34), t, font=fs, fill=c, anchor="mm")
    if n >= 1:
        for (x, y) in [(260, 420), (330, 470), (980, 450), (1060, 380), (520, 500)]:
            dot(x, y, (150, 150, 150, 255))
    dot(170, 330, (60, 90, 160, 255), "CUSTODE" if n < 3 else None)
    if n >= 2:
        dot(690, 300, RD, "LUI"); dot(780, 330, GD, "LEI")
    if n >= 3:
        d.line([P(780, 330), P(250, 330)], fill=GD, width=lw); d.text(P(500, 310), "CONTROLLA LA SALA", font=fs, fill=GD, anchor="mm")
    if n >= 5:
        d.line([P(690, 300), P(900, 420), P(1200, 350)], fill=RD, width=lw * 2)
        d.polygon([P(1200, 336), P(1226, 350), P(1200, 364)], fill=RD)
    if n >= 6:
        d.rectangle([P(380, 500), P(1020, 548)], fill=(20, 18, 16, 230))
        d.text(P(700, 524), "SPESSO CI SI ACCORGE ORE O GIORNI DOPO", font=fo, fill=RD, anchor="mm")
    d.text(P(20, 16), "SCHEMA", font=font(OSW, int(28 * S), 700), fill=GD, anchor="la")
    d.text(P(1380, 625), "pianta generica · non un museo preciso · non in scala", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


_prev_icon_99 = fx.icon
def _icon_99(name, size, color=None):
    if isinstance(name, str):
        m = spic99(name, size)
        if m is not None: return m
    return _prev_icon_99(name, size, color)
fx.icon = _icon_99
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_99
        except Exception: pass
