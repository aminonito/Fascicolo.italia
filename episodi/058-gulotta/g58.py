# Elementi grafici del caso 058 (Giuseppe Gulotta e la casermetta di Alcamo Marina, 1976-2012).
# Tutto disegnato da codice: persone, edifici e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
# Nessuna arma e nessuna violenza rappresentata: solo luoghi, carte, tribunali e simboli.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "057-sindona"))
from g57 import *
import g57, fx, pon, fi

WPL.update({"Alcamo": (12.96, 37.98), "Alcamo Marina": (12.99, 38.03), "Trapani": (12.51, 38.02), "Partinico": (13.12, 38.05),
            "Palermo": (13.36, 38.12), "Castelvetrano": (12.79, 37.68), "Castellammare di Stabia": (14.48, 40.70),
            "Reggio Calabria": (15.65, 38.11), "Catania": (15.09, 37.50), "Certaldo": (11.04, 43.55), "San Gimignano": (11.04, 43.47),
            "Firenze": (11.25, 43.77), "Roma": (12.50, 41.90), "Cinisi": (13.10, 38.16), "Brasile": (-47.9, -15.8)})

_c58 = {}
INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (190, 44, 38, 255); GLD = (222, 178, 70, 255)
STONE = (214, 200, 176, 255); SEA = (70, 120, 160, 255); SAND = (226, 206, 150, 255); BRK = (170, 96, 64, 255)

def spic58(name, size):
    k = (name, size)
    if k in _c58: return _c58[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 60)
    f = lambda s, w=700: fi.font(fi.OSW, int(S * s), w)
    if name in ("caserma", "caserma_night", "caserma_door"):      # piccola caserma sul mare (schema)
        if name == "caserma_night":
            d.rectangle([P(.02, .02), P(.98, .66)], fill=(24, 30, 48, 255)); d.ellipse([P(.78, .08), P(.9, .2)], fill=(236, 230, 200, 255))
        d.rectangle([P(.02, .66), P(.98, .8)], fill=SAND); d.rectangle([P(.02, .8), P(.98, .96)], fill=SEA)
        for j in range(5): d.arc([P(.05 + j * .19, .82), P(.2 + j * .19, .9)], 200, 340, fill=(200, 220, 235, 255), width=lw)
        d.rectangle([P(.2, .34), P(.8, .68)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.16, .3), P(.84, .36)], fill=(180, 166, 140, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .4), P(.7, .46)], fill=(30, 40, 70, 255)); d.text(P(.5, .43), "CARABINIERI", font=f(.04), fill=PAP, anchor="mm")
        for x in (.26, .62): d.rectangle([P(x, .5), P(x + .1, .6)], fill=((250, 220, 120, 255) if name == "caserma_night" else (150, 180, 200, 255)), outline=INK, width=lw)
        door = (110, 70, 50, 255)
        d.rectangle([P(.44, .5), P(.56, .68)], fill=door, outline=INK, width=lw)
        if name == "caserma_door":
            d.polygon([P(.44, .5), P(.5, .53), P(.5, .68), P(.44, .68)], fill=(40, 30, 26, 255))
            d.line([P(.47, .5), P(.5, .58), P(.47, .64)], fill=GLD, width=lw * 2)
        d.line([P(.5, .3), P(.5, .14)], fill=INK, width=lw)
        d.rectangle([P(.5, .14), P(.6, .2)], fill=(0, 140, 70, 255)); d.rectangle([P(.6, .14), P(.7, .2)], fill=(240, 240, 240, 255)); d.rectangle([P(.7, .14), P(.8, .2)], fill=(200, 40, 40, 255))
    elif name == "torch":                                # fiamma ossidrica (attrezzo da officina, schema)
        d.rounded_rectangle([P(.18, .2), P(.36, .86)], radius=int(S * .06), fill=(90, 110, 140, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.4, .3), P(.56, .86)], radius=int(S * .06), fill=(170, 70, 60, 255), outline=INK, width=lw)
        d.line([P(.27, .2), P(.27, .1), P(.62, .1), P(.72, .26)], fill=INK, width=lw * 2)
        d.line([P(.48, .3), P(.48, .16), P(.62, .1)], fill=INK, width=lw * 2)
        d.rectangle([P(.66, .22), P(.8, .3)], fill=(150, 150, 150, 255), outline=INK, width=lw)
        d.polygon([P(.8, .26), P(.96, .2), P(.9, .26), P(.97, .32)], fill=(90, 160, 240, 255))
    elif name in ("verbale", "verbale_x"):               # verbale di confessione (schema)
        d.rectangle([P(.16, .06), P(.84, .94)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .14), "VERBALE", font=f(.08), fill=INK, anchor="mm")
        for j in range(9): d.line([P(.24, .26 + j * .06), P(.76 - (j % 3) * .07, .26 + j * .06)], fill=(110, 100, 90, 255), width=lw)
        d.line([P(.5, .86), P(.56, .8), P(.62, .87), P(.7, .8), P(.78, .85)], fill=(40, 60, 140, 255), width=lw * 2)
        d.text(P(.3, .84), "firma", font=fi.font(fi.COURR, int(S * .04)), fill=INK, anchor="mm")
        if name == "verbale_x":
            d.line([P(.16, .1), P(.84, .9)], fill=RED_, width=lw * 5); d.line([P(.84, .1), P(.16, .9)], fill=RED_, width=lw * 5)
    elif name == "trowel":                               # muratore: cazzuola e mattoni
        for r in range(3):
            for c in range(4):
                x0 = .08 + c * .2 + (.1 if r % 2 else 0)
                if x0 + .18 > .94: continue
                d.rectangle([P(x0, .62 + r * .1), P(x0 + .18, .7 + r * .1)], fill=BRK, outline=INK, width=lw)
        d.polygon([P(.3, .5), P(.62, .2), P(.74, .34), P(.42, .56)], fill=(180, 186, 196, 255), outline=INK)
        d.line([P(.68, .27), P(.82, .12)], fill=INK, width=lw * 2)
        d.rounded_rectangle([P(.78, .04), P(.92, .16)], radius=int(S * .03), fill=(150, 100, 60, 255), outline=INK, width=lw)
    elif name == "evidence":                             # busta dei reperti (schema, nessuna arma disegnata)
        d.rectangle([P(.14, .14), P(.86, .9)], fill=(220, 226, 230, 200), outline=INK, width=lw)
        d.rectangle([P(.14, .14), P(.86, .24)], fill=(200, 60, 50, 255))
        d.text(P(.5, .19), "REPERTI", font=f(.07), fill=PAP, anchor="mm")
        d.text(P(.5, .5), "?", font=f(.3), fill=(120, 120, 126, 255), anchor="mm")
        d.rectangle([P(.24, .74), P(.76, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .79), "N. 1 · N. 2", font=fi.font(fi.COURR, int(S * .05)), fill=INK, anchor="mm")
    elif name == "folder_x":                             # cartella di appunti mai restituita
        d.polygon([P(.1, .24), P(.38, .24), P(.44, .3), P(.9, .3), P(.9, .86), P(.1, .86)], fill=(196, 160, 104, 255), outline=INK)
        d.text(P(.5, .5), "APPUNTI", font=f(.08), fill=INK, anchor="mm"); d.text(P(.5, .62), "ALCAMO", font=f(.08), fill=INK, anchor="mm")
        d.ellipse([P(.6, .02), P(.98, .4)], fill=(250, 250, 250, 255), outline=RED_, width=lw * 2)
        d.text(P(.79, .21), "?", font=f(.22), fill=RED_, anchor="mm")
    elif name == "calendar_days":                        # pila di fogli del calendario (i giorni passati in cella)
        for j in range(6):
            x0, y0 = .16 + j * .03, .2 + j * .03
            d.rectangle([P(x0, y0), P(x0 + .56, y0 + .56)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.31, .35), P(.87, .45)], fill=RED_)
        d.text(P(.59, .64), "7.000+", font=f(.12), fill=INK, anchor="mm"); d.text(P(.59, .8), "GIORNI", font=f(.06), fill=INK, anchor="mm")
    elif name == "fondazione":                           # mani che proteggono una casa (simbolo di aiuto)
        d.polygon([P(.3, .5), P(.5, .32), P(.7, .5)], fill=RED_, outline=INK)
        d.rectangle([P(.34, .5), P(.66, .7)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.46, .58), P(.54, .7)], fill=(110, 70, 50, 255))
        d.arc([P(.1, .3), P(.6, .96)], 90, 200, fill=(200, 160, 120, 255), width=lw * 6)
        d.arc([P(.4, .3), P(.9, .96)], -20, 90, fill=(200, 160, 120, 255), width=lw * 6)
    elif name == "revision":                             # richiesta di revisione (codice + nuova prova)
        d.rectangle([P(.12, .1), P(.66, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.39, .2), "REVISIONE", font=f(.07), fill=INK, anchor="mm")
        for j in range(8): d.line([P(.18, .32 + j * .065), P(.6, .32 + j * .065)], fill=(110, 100, 90, 255), width=lw)
        d.ellipse([P(.52, .48), P(.92, .88)], fill=(250, 240, 200, 255), outline=GLD, width=lw * 2)
        d.text(P(.72, .63), "NUOVA", font=f(.06), fill=INK, anchor="mm"); d.text(P(.72, .73), "PROVA", font=f(.06), fill=INK, anchor="mm")
    elif name == "testimone":                            # un ex carabiniere che parla: sagoma con fumetto
        d.ellipse([P(.18, .2), P(.42, .44)], fill=(60, 60, 70, 255))
        d.rounded_rectangle([P(.12, .46), P(.48, .92)], radius=int(S * .08), fill=(60, 60, 70, 255))
        d.rounded_rectangle([P(.5, .1), P(.94, .46)], radius=int(S * .05), fill=PAP, outline=INK, width=lw)
        d.polygon([P(.56, .44), P(.48, .54), P(.66, .45)], fill=PAP, outline=INK)
        for j in range(3): d.line([P(.58, .2 + j * .08), P(.86 - j * .06, .2 + j * .08)], fill=INK, width=lw * 2)
    elif name == "stopwatch36":                          # 36 anni: clessidra con numero
        d.polygon([P(.3, .1), P(.7, .1), P(.52, .5), P(.7, .9), P(.3, .9), P(.48, .5)], fill=(230, 220, 190, 255), outline=INK)
        d.polygon([P(.36, .84), P(.64, .84), P(.5, .62)], fill=SAND)
        d.rectangle([P(.24, .06), P(.76, .12)], fill=(120, 80, 50, 255)); d.rectangle([P(.24, .88), P(.76, .94)], fill=(120, 80, 50, 255))
    elif name == "brasile":                              # "fuga in Sudamerica": valigia + aereo stilizzato
        d.rounded_rectangle([P(.14, .44), P(.6, .86)], radius=int(S * .04), fill=(150, 100, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .36), P(.44, .44)], outline=INK, width=lw * 2)
        d.polygon([P(.62, .3), P(.96, .2), P(.9, .26), P(.7, .34)], fill=(200, 205, 215, 255), outline=INK)
        d.polygon([P(.74, .26), P(.8, .12), P(.84, .24)], fill=(200, 205, 215, 255), outline=INK)
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS); _c58[k] = out
    return out

_prev_icon_58 = fx.icon
def _icon_58(name, size, color=None):
    if isinstance(name, str):
        m = spic58(name, size)
        if m is not None: return m
    return _prev_icon_58(name, size, color)
fx.icon = _icon_58
pon.icon = _icon_58

def cover_folder58(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 58, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 058", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL CASO\nGULOTTA", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1976 · 1990 · 2008 · 2012", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
