# Elementi grafici del caso 090 (George Edalji, Great Wyrley 1888-1907: l'avvocato miope condannato a 7 anni; Arthur Conan Doyle).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "089-goya"))
sys.path.insert(0, os.path.join(HERE, "..", "076-beck"))
from g89 import *
import g89, fx, fi
import g76
from g76 import _gent

WPL.update({"Great Wyrley": (-2.01, 52.66), "Birmingham": (-1.90, 52.48), "Stafford": (-2.12, 52.81), "Walsall": (-1.98, 52.59), "Londra": (-0.13, 51.51),
            "Bombay": (72.88, 19.08), "Lewes": (0.01, 50.87), "Welwyn": (-0.21, 51.80), "Cannock": (-2.03, 52.69)})

_c90 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
SKIN = (176, 140, 112, 255); NAVY = (40, 46, 70, 255); NIGHT = (24, 30, 52, 255); GRASS = (52, 74, 48, 255)


def _young(d, P, lw, x, y, s, glasses=True, q=False):
    """sagoma di giovane avvocato edoardiano con occhiali (schema, non un ritratto)"""
    d.polygon([P(x - .17 * s, y + .66 * s), P(x - .13 * s, y + .22 * s), P(x + .13 * s, y + .22 * s), P(x + .17 * s, y + .66 * s)], fill=(46, 46, 54, 255), outline=INK)
    d.polygon([P(x - .035 * s, y + .22 * s), P(x, y + .36 * s), P(x + .035 * s, y + .22 * s)], fill=PAP)
    d.ellipse([P(x - .085 * s, y - .02 * s), P(x + .085 * s, y + .2 * s)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(x - .09 * s, y - .04 * s), P(x + .09 * s, y + .1 * s)], 180, 360, fill=(30, 26, 24, 255))
    if glasses:
        for dx in (-.04, .04):
            d.ellipse([P(x + dx * s - .032 * s, y + .06 * s), P(x + dx * s + .032 * s, y + .12 * s)], outline=INK, width=lw, fill=(200, 220, 230, 160))
        d.line([P(x - .008 * s, y + .09 * s), P(x + .008 * s, y + .09 * s)], fill=INK, width=lw)
    if q: d.text(P(x + .22 * s, y), "?", font=font(OSW, int(P(.16 * s, 0)[0] + 1), 700), fill=GD, anchor="mm")


def spic90(name, size):
    k = (name, size)
    if k in _c90: return _c90[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    lab = None
    if name in ("glasses90", "glasses90_x"):
        for cx in (.3, .7):
            d.ellipse([P(cx - .17, .32), P(cx + .17, .66)], fill=(190, 210, 220, 150), outline=INK, width=lw * 4)
            for r in (.05, .09, .13):
                d.ellipse([P(cx - r, .49 - r), P(cx + r, .49 + r)], outline=(120, 140, 160, 200), width=lw)
        d.arc([P(.44, .4), P(.56, .52)], 180, 360, fill=INK, width=lw * 4)
        d.line([P(.13, .44), P(.02, .36)], fill=INK, width=lw * 4); d.line([P(.87, .44), P(.98, .36)], fill=INK, width=lw * 4)
        lab = "LENTI SPESSE · MIOPIA · SCHEMA"
        if name == "glasses90_x":
            d.line([P(.08, .12), P(.92, .88)], fill=RD, width=lw * 5); lab = "SENZA OCCHIALI: POCHI METRI"
    elif name == "chart90":
        d.rectangle([P(.2, .04), P(.8, .96)], fill=(240, 236, 226, 255), outline=INK, width=lw)
        rows = ["E", "F P", "T O Z", "L P E D", "P E C F D", "E D F C Z P"]
        for q, r_ in enumerate(rows):
            d.text(P(.5, .14 + .13 * q), r_, font=f(.12 - .016 * q), fill=INK, anchor="mm")
        lab = "TABELLA DELLA VISTA · SCHEMA"
    elif name in ("edalji90", "edalji90_q"):
        _young(d, P, lw, .5, .2, 1.1, q=(name == "edalji90_q")); lab = "GEORGE EDALJI · SAGOMA"
    elif name == "reading90":
        _young(d, P, lw, .38, .2, 1.0)
        d.polygon([P(.36, .26), P(.7, .18), P(.74, .5), P(.4, .58)], fill=PAP, outline=INK)
        for q in range(4): d.line([P(.44, .3 + .06 * q), P(.68, .25 + .06 * q)], fill=(120, 110, 90, 255), width=lw)
        d.text(P(.84, .2), "2 cm?", font=f(.06), fill=GD, anchor="mm")
        lab = "IL GIORNALE A POCHI CENTIMETRI"
    elif name in ("acd90", "acd90_q"):
        d.polygon([P(.28, .92), P(.33, .44), P(.67, .44), P(.72, .92)], fill=(70, 56, 44, 255), outline=INK)
        d.polygon([P(.46, .44), P(.5, .6), P(.54, .44)], fill=PAP)
        d.ellipse([P(.38, .14), P(.62, .44)], fill=(214, 178, 150, 255), outline=INK, width=lw)
        d.chord([P(.38, .12), P(.62, .3)], 180, 360, fill=(110, 80, 60, 255))
        d.polygon([P(.4, .34), P(.5, .31), P(.6, .34), P(.58, .37), P(.5, .35), P(.42, .37)], fill=(110, 80, 60, 255), outline=INK)
        if name == "acd90_q": d.text(P(.84, .2), "?", font=f(.2), fill=GD, anchor="mm")
        lab = "ARTHUR CONAN DOYLE · SAGOMA"
    elif name == "pipe90":
        d.ellipse([P(.1, .1), P(.56, .56)], outline=GD, width=lw * 6); d.line([P(.48, .48), P(.88, .88)], fill=GD, width=lw * 9)
        d.text(P(.33, .33), "?", font=f(.18), fill=PAP, anchor="mm")
        lab = "LO SCRITTORE INDAGA · SCHEMA"
    elif name in ("vicarage90", "vicarage90_night"):
        night = name.endswith("night")
        if night: d.rectangle([P(0, 0), P(1, .86)], fill=NIGHT); d.ellipse([P(.8, .06), P(.9, .16)], fill=(230, 226, 200, 255))
        d.rectangle([P(0, .86), P(1, .92)], fill=GRASS)
        d.rectangle([P(.08, .4), P(.38, .86)], fill=(150, 130, 110, 255), outline=INK, width=lw)
        d.polygon([P(.04, .4), P(.23, .16), P(.42, .4)], fill=(90, 70, 60, 255), outline=INK)
        d.rectangle([P(.18, .02), P(.28, .2)], fill=(150, 130, 110, 255), outline=INK); d.polygon([P(.16, .04), P(.23, -.06), P(.3, .04)], fill=(90, 70, 60, 255))
        d.line([P(.23, .06), P(.23, .0)], fill=INK, width=lw); d.line([P(.21, .02), P(.25, .02)], fill=INK, width=lw)
        d.polygon([P(.17, .86), P(.17, .62), P(.23, .54), P(.29, .62), P(.29, .86)], fill=(60, 44, 34, 255))
        d.rectangle([P(.5, .46), P(.94, .86)], fill=(170, 120, 96, 255), outline=INK, width=lw)
        d.polygon([P(.46, .46), P(.72, .26), P(.98, .46)], fill=(100, 70, 56, 255), outline=INK)
        for x in (.56, .8):
            for y in (.52, .68): d.rectangle([P(x, y), P(x + .08, y + .1)], fill=((240, 210, 120, 255) if night and (x, y) == (.8, .52) else (210, 220, 220, 255)), outline=INK)
        d.rectangle([P(.68, .7), P(.76, .86)], fill=(70, 50, 36, 255))
        lab = "LA CHIESA E LA CANONICA · SCHEMA"
    elif name in ("pony90", "pony90_q"):
        d.rectangle([P(0, .78), P(1, .84)], fill=GRASS)
        d.ellipse([P(.26, .38), P(.72, .62)], fill=(120, 90, 64, 255), outline=INK, width=lw)
        d.polygon([P(.66, .44), P(.8, .22), P(.88, .26), P(.78, .5)], fill=(120, 90, 64, 255), outline=INK)
        d.ellipse([P(.8, .2), P(.94, .32)], fill=(120, 90, 64, 255), outline=INK)
        for x in (.32, .4, .58, .66): d.rectangle([P(x, .58), P(x + .04, .8)], fill=(100, 74, 52, 255), outline=INK)
        d.line([P(.27, .44), P(.16, .64)], fill=(70, 50, 36, 255), width=lw * 4)
        if name == "pony90_q": d.text(P(.5, .14), "?", font=f(.18), fill=GD, anchor="mm")
        lab = "UN PONY DELLA MINIERA · SCHEMA"
    elif name == "field90":
        d.rectangle([P(0, 0), P(1, .7)], fill=NIGHT); d.ellipse([P(.76, .08), P(.88, .2)], fill=(230, 226, 200, 255))
        d.rectangle([P(0, .7), P(1, 1)], fill=GRASS)
        for x in (.1, .3, .5, .7, .9): d.line([P(x, .6), P(x, .78)], fill=(120, 100, 80, 255), width=lw * 2)
        d.line([P(.05, .64), P(.95, .64)], fill=(120, 100, 80, 255), width=lw)
        d.rectangle([P(.6, .3), P(.66, .7)], fill=(60, 60, 66, 255)); d.polygon([P(.55, .3), P(.63, .2), P(.71, .3)], fill=(80, 80, 86, 255))
        d.text(P(.3, .3), "?", font=f(.2), fill=GD, anchor="mm")
        lab = "I CAMPI DI NOTTE · SCHEMA"
    elif name in ("anon90", "gang90"):
        d.rectangle([P(.18, .08), P(.82, .92)], fill=PAP, outline=INK, width=lw)
        if name == "anon90":
            for q in range(8):
                x0 = .24 + (q % 3) * .02; d.line([P(x0, .18 + .09 * q), P(.76 - (q % 2) * .1, .2 + .09 * q)], fill=(60, 50, 40, 255), width=lw * 2)
            d.text(P(.5, .86), "NESSUNA FIRMA", font=f(.05), fill=RD, anchor="mm"); lab = "LETTERA ANONIMA · RICOSTRUZIONE"
        else:
            d.text(P(.5, .2), "«LA BANDA", font=f(.08), fill=INK, anchor="mm"); d.text(P(.5, .32), "DI WYRLEY»", font=f(.08), fill=RD, anchor="mm")
            for q in range(5): d.line([P(.26, .46 + .08 * q), P(.74 - (q % 2) * .12, .46 + .08 * q)], fill=(60, 50, 40, 255), width=lw * 2)
            lab = "FIRMA FALSA · RICOSTRUZIONE"
    elif name == "key90":
        d.ellipse([P(.12, .34), P(.42, .64)], outline=GD, width=lw * 6)
        d.line([P(.42, .49), P(.88, .49)], fill=GD, width=lw * 6)
        for x in (.7, .8): d.line([P(x, .49), P(x, .62)], fill=GD, width=lw * 5)
        d.rectangle([P(.16, .76), P(.84, .86)], fill=(110, 72, 40, 255))
        lab = "UNA CHIAVE SULLO ZERBINO"
    elif name == "hoax90":
        for j in range(4):
            x = .12 + j * .2; d.rectangle([P(x, .3 + (j % 2) * .06), P(x + .18, .72 + (j % 2) * .06)], fill=(196, 168, 120, 255), outline=INK, width=lw)
            d.text(P(x + .09, .52 + (j % 2) * .06), "?", font=f(.1), fill=RD, anchor="mm")
        lab = "ORDINI FALSI A NOME DEL VICARIO"
    elif name == "railbook90":
        d.rectangle([P(.24, .08), P(.76, .9)], fill=(40, 70, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.24, .08), P(.3, .9)], fill=(30, 50, 44, 255))
        d.text(P(.53, .26), "RAILWAY", font=f(.07), fill=GD, anchor="mm"); d.text(P(.53, .36), "LAW", font=f(.09), fill=GD, anchor="mm")
        d.text(P(.53, .5), "1901", font=f(.07), fill=PAP, anchor="mm")
        d.rectangle([P(.34, .62), P(.72, .74)], fill=(60, 60, 66, 255)); d.ellipse([P(.38, .72), P(.44, .78)], fill=INK); d.ellipse([P(.62, .72), P(.68, .78)], fill=INK)
        lab = "IL SUO LIBRO · RICOSTRUZIONE"
    elif name == "office90":
        d.rectangle([P(.1, .14), P(.9, .86)], fill=(150, 120, 96, 255), outline=INK, width=lw)
        d.rectangle([P(.22, .22), P(.78, .36)], fill=(30, 30, 34, 255))
        d.text(P(.5, .29), "G. E. T. EDALJI · SOLICITOR", font=f(.04), fill=GD, anchor="mm")
        for x in (.18, .44, .7): d.rectangle([P(x, .44), P(x + .14, .62)], fill=(210, 220, 220, 255), outline=INK)
        d.rectangle([P(.44, .68), P(.58, .86)], fill=(70, 50, 36, 255))
        lab = "LO STUDIO A BIRMINGHAM · SCHEMA"
    elif name == "bedroom90":
        d.rectangle([P(.04, .1), P(.96, .9)], fill=(70, 60, 52, 255), outline=INK, width=lw)
        for x in (.12, .5):
            d.rectangle([P(x, .5), P(x + .3, .72)], fill=(220, 214, 200, 255), outline=INK); d.rectangle([P(x, .44), P(x + .06, .72)], fill=(110, 72, 40, 255))
        d.rectangle([P(.84, .22), P(.94, .82)], fill=(110, 72, 40, 255), outline=INK)
        d.ellipse([P(.85, .5), P(.88, .54)], fill=GD)
        d.rounded_rectangle([P(.78, .36), P(.9, .48)], 6, fill=GD); d.arc([P(.8, .26), P(.88, .42)], 180, 360, fill=GD, width=lw * 3)
        lab = "DUE LETTI E LA PORTA CHIUSA A CHIAVE"
    elif name == "coat90":
        d.polygon([P(.3, .1), P(.7, .1), P(.86, .3), P(.78, .92), P(.22, .92), P(.14, .3)], fill=(90, 80, 70, 255), outline=INK)
        d.line([P(.5, .1), P(.5, .92)], fill=INK, width=lw)
        for y in (.3, .45, .6): d.ellipse([P(.53, y), P(.57, y + .04)], fill=GD)
        d.ellipse([P(.74, .76), P(.8, .82)], fill=(150, 110, 90, 255))
        lab = "LA GIACCA DA CASA · SCHEMA"
    elif name == "hairs90":
        for q in range(29):
            x = .14 + (q % 10) * .08; y = .28 + (q // 10) * .18
            d.line([P(x, y), P(x + .03, y + .1)], fill=(160, 120, 80, 255), width=lw * 2)
        d.text(P(.5, .14), "29", font=f(.12), fill=GD, anchor="mm")
        lab = "29 PELI · SECONDO IL MEDICO"
    elif name == "boots90":
        for x in (.2, .52):
            d.polygon([P(x, .2), P(x + .14, .2), P(x + .16, .66), P(x + .3, .7), P(x + .3, .8), P(x, .8)], fill=(60, 44, 34, 255), outline=INK)
            d.ellipse([P(x + .02, .66), P(x + .26, .84)], fill=(110, 90, 60, 160))
        lab = "STIVALI INFANGATI · SCHEMA"
    elif name == "razor90":
        d.rounded_rectangle([P(.12, .3), P(.88, .7)], S // 30, fill=(110, 72, 40, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.18, .36), P(.82, .64)], S // 40, fill=(60, 40, 26, 255), outline=INK, width=lw)
        for q in range(4): d.rounded_rectangle([P(.22 + q * .15, .4), P(.32 + q * .15, .6)], 6, fill=(150, 150, 156, 255), outline=INK)
        d.text(P(.5, .2), "4 RASOI VECCHI", font=f(.07), fill=GD, anchor="mm")
        d.text(P(.5, .8), "RUGGINE, NON SANGUE", font=f(.06), fill=PAP, anchor="mm")
        lab = "LA CUSTODIA SEQUESTRATA · SCHEMA"
    elif name == "petition90":
        d.rectangle([P(.2, .06), P(.8, .94)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .14), "PETIZIONE", font=f(.07), fill=RD, anchor="mm")
        for q in range(10):
            d.line([P(.26, .24 + .065 * q), P(.48 + (q % 3) * .08, .22 + .065 * q)], fill=(40, 40, 90, 255), width=lw * 2)
        d.text(P(.5, .9), "10.000 FIRME", font=f(.06), fill=INK, anchor="mm")
        lab = "LA PETIZIONE · RICOSTRUZIONE"
    elif name == "telegraph90":
        d.rectangle([P(.1, .08), P(.9, .92)], fill=(226, 214, 186, 255), outline=INK, width=lw)
        d.text(P(.5, .17), "QUOTIDIANO · GENNAIO 1907", font=f(.05), fill=INK, anchor="mm")
        d.line([P(.14, .24), P(.86, .24)], fill=INK, width=lw * 2)
        d.text(P(.5, .34), "IL CASO", font=f(.08), fill=INK, anchor="mm"); d.text(P(.5, .46), "EDALJI", font=f(.12), fill=RD, anchor="mm")
        for q in range(4): d.line([P(.16, .6 + .07 * q), P(.84 if q % 2 else .6, .6 + .07 * q)], fill=(110, 100, 90, 255), width=lw)
        lab = "GLI ARTICOLI DI DOYLE · RICOSTRUZIONE"
    elif name == "nocomp90":
        d.ellipse([P(.16, .16), P(.84, .84)], fill=(196, 160, 70, 255), outline=INK, width=lw)
        d.text(P(.5, .5), "£", font=f(.36), fill=INK, anchor="mm")
        d.line([P(.12, .12), P(.88, .88)], fill=RD, width=lw * 6)
        lab = "NESSUN RISARCIMENTO"
    elif name == "cca90":
        d.rectangle([P(.06, .5), P(.94, .9)], fill=(150, 130, 110, 255), outline=INK, width=lw)
        d.polygon([P(.06, .5), P(.5, .2), P(.94, .5)], fill=(120, 100, 84, 255), outline=INK)
        for q in range(3):
            x = .3 + q * .2; d.ellipse([P(x - .05, .56), P(x + .05, .66)], fill=(220, 220, 220, 255), outline=INK); d.rectangle([P(x - .07, .66), P(x + .07, .86)], fill=(120, 20, 20, 255), outline=INK)
        d.text(P(.5, .4), "1907", font=f(.09), fill=PAP, anchor="mm")
        lab = "CORTE D'APPELLO PENALE · 1907"
    elif name == "prison90":
        d.rectangle([P(.1, .16), P(.9, .9)], fill=(110, 104, 96, 255), outline=INK, width=lw)
        for x in range(7): d.line([P(.18 + x * .107, .2), P(.18 + x * .107, .86)], fill=(40, 40, 44, 255), width=lw * 3)
        d.text(P(.5, .08), "1903 - 1906", font=f(.08), fill=GD, anchor="mm")
        lab = "TRE ANNI DIETRO LE SBARRE"
    elif name == "sailor90":
        d.ellipse([P(.4, .12), P(.6, .32)], fill=(150, 140, 130, 200), outline=INK, width=lw)
        d.polygon([P(.3, .9), P(.34, .4), P(.5, .34), P(.66, .4), P(.7, .9)], fill=(40, 50, 80, 255), outline=INK)
        d.polygon([P(.38, .36), P(.62, .36), P(.66, .48), P(.34, .48)], fill=(220, 220, 230, 255), outline=INK)
        d.text(P(.82, .2), "?", font=f(.2), fill=GD, anchor="mm")
        lab = "IL SOSPETTATO DI DOYLE · MAI ACCUSATO"
    elif name == "book90":
        d.rectangle([P(.24, .1), P(.76, .9)], fill=(120, 40, 40, 255), outline=INK, width=lw)
        d.text(P(.5, .4), "ARTHUR", font=f(.08), fill=GD, anchor="mm"); d.text(P(.5, .5), "&", font=f(.08), fill=GD, anchor="mm"); d.text(P(.5, .6), "GEORGE", font=f(.08), fill=GD, anchor="mm")
        lab = "IL ROMANZO DEL 2005 · SCHEMA"
    elif name == "hotel90":
        d.rectangle([P(.14, .16), P(.86, .9)], fill=(170, 150, 120, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .1), P(.9, .18)], fill=(90, 60, 50, 255), outline=INK)
        d.text(P(.5, .14), "HOTEL", font=f(.06), fill=GD, anchor="mm")
        for r in range(3):
            for c in range(4): d.rectangle([P(.2 + c * .16, .24 + r * .18), P(.3 + c * .16, .36 + r * .18)], fill=(230, 210, 140, 255) if (r + c) % 3 == 0 else (60, 70, 90, 255), outline=INK)
        d.rectangle([P(.42, .76), P(.58, .9)], fill=(70, 50, 36, 255))
        lab = "LA HALL DI UN ALBERGO · SCHEMA"
    elif name == "pardon90":
        d.rectangle([P(.2, .08), P(.8, .92)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "FREE PARDON", font=f(.08), fill=INK, anchor="mm"); d.text(P(.5, .32), "1907", font=f(.09), fill=RD, anchor="mm")
        for q in range(4): d.line([P(.28, .44 + .08 * q), P(.72, .44 + .08 * q)], fill=(120, 110, 90, 255), width=lw)
        d.ellipse([P(.42, .76), P(.58, .9)], fill=RD)
        lab = "LA GRAZIA · RICOSTRUZIONE"
    elif name == "commission90":
        d.rectangle([P(.06, .62), P(.94, .74)], fill=(110, 72, 40, 255), outline=INK, width=lw)
        for q in range(3):
            x = .26 + q * .24
            d.ellipse([P(x - .07, .22), P(x + .07, .36)], fill=(160, 150, 140, 255), outline=INK, width=lw)
            d.rectangle([P(x - .09, .36), P(x + .09, .62)], fill=(40, 40, 50, 255), outline=INK)
        for q in range(3): d.rectangle([P(.2 + q * .24, .56), P(.32 + q * .24, .62)], fill=PAP, outline=INK)
        d.text(P(.5, .86), "SOLO CARTE, NIENTE TESTIMONI", font=f(.05), fill=GD, anchor="mm")
        lab = "LA COMMISSIONE · TRE MEMBRI · SCHEMA"
    elif name == "train90":
        d.rectangle([P(.04, .34), P(.96, .7)], fill=(110, 40, 36, 255), outline=INK, width=lw)
        for x in (.1, .3, .5, .7): d.rectangle([P(x, .4), P(x + .14, .54)], fill=(220, 230, 230, 255), outline=INK)
        for x in (.2, .5, .8): d.ellipse([P(x - .06, .66), P(x + .06, .78)], fill=INK)
        d.rectangle([P(0, .78), P(1, .8)], fill=(120, 120, 120, 255))
        lab = "IL TRENO DEL MATTINO · SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .033)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c90[k] = out
    return out

_prev_icon_90 = fx.icon
def _icon_90(name, size, color=None):
    if isinstance(name, str):
        m = spic90(name, size)
        if m is not None: return m
    return _prev_icon_90(name, size, color)
fx.icon = _icon_90
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_90
        except Exception: pass
