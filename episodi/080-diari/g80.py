# Elementi grafici del caso 080 (i falsi diari di Hitler: Kujau, Heidemann e il settimanale Stern, 1980-1985).
# Tutto disegnato da codice: oggetti e persone sono SCHEMI e SAGOME stilizzate. Nessuna foto reale,
# nessun simbolo nazista, nessun ritratto: il dittatore non viene mai raffigurato.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "079-hatton"))
from g79 import *
import g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Löbau": (14.67, 51.09), "Stoccarda": (9.18, 48.78), "Amburgo": (9.99, 53.55), "Berlino": (13.40, 52.52),
            "Börnersdorf": (13.85, 50.84), "Dresda": (13.74, 51.05), "Coblenza": (7.59, 50.36), "Zurigo": (8.54, 47.37),
            "Berchtesgaden": (13.0, 47.63), "Londra": (-0.13, 51.51), "New York": (-74.0, 40.71), "Ditzingen": (9.07, 48.83),
            "Bonn": (7.10, 50.73), "Monaco": (11.58, 48.14), "Ulm": (9.99, 48.40), "Vienna": (16.37, 48.21), "Parigi": (2.35, 48.86)})

_c80 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
BLK = (34, 32, 34, 255); NAVY = (36, 44, 78, 255); WHT = (238, 234, 226, 255); UV = (120, 140, 255, 255); TEA = (176, 130, 70, 255)

def _diary(d, P, lw, x, y, w, h, f, letters="FH", seal=True, tea=False):
    d.rectangle([P(x, y), P(x + w, y + h)], fill=(TEA if tea else BLK), outline=INK, width=lw)
    d.rectangle([P(x, y), P(x + w * .08, y + h)], fill=(60, 56, 58, 255))
    if letters:
        d.text(P(x + w * .55, y + h * .3), letters, font=f(w * .32), fill=GD, anchor="mm")
    if seal:
        d.line([P(x + w * .5, y + h * .62), P(x + w * .5, y + h * 1.05)], fill=RD, width=lw * 2)
        d.ellipse([P(x + w * .38, y + h * .55), P(x + w * .62, y + h * .72)], fill=RD, outline=INK)

def spic80(name, size):
    k = (name, size)
    if k in _c80: return _c80[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    lab = None
    if name == "diary80":            # quaderno nero con iniziali di plastica e sigillo
        _diary(d, P, lw, .26, .1, .48, .7, f); lab = "UN «DIARIO» · SCHEMA"
    elif name == "fh80":             # le iniziali: F al posto di A
        _diary(d, P, lw, .08, .14, .38, .58, f, letters="FH", seal=False)
        _diary(d, P, lw, .54, .14, .38, .58, f, letters="AH", seal=False)
        d.line([P(.58, .2), P(.88, .66)], fill=RD, width=lw * 3)
        d.text(P(.27, .8), "SULLA COPERTINA", font=f(.04), fill=GD, anchor="mm"); d.text(P(.73, .8), "COSA SERVIVA", font=f(.04), fill=GD, anchor="mm")
        lab = "LE INIZIALI SBAGLIATE"
    elif name == "stack80":          # pila di quaderni
        for j in range(7):
            y = .74 - j * .085; x = .2 + (j % 2) * .03
            d.rectangle([P(x, y), P(x + .58, y + .075)], fill=BLK, outline=(90, 90, 96, 255), width=lw)
            d.rectangle([P(x + .5, y), P(x + .53, y + .075)], fill=RD)
        lab = "UNA SESSANTINA DI QUADERNI"
    elif name == "plane80":          # aereo da trasporto stilizzato nel bosco (nessun dettaglio dell'incidente)
        for x in (.08, .2, .74, .86):
            d.polygon([P(x, .7), P(x + .06, .42), P(x + .12, .7)], fill=(50, 90, 60, 255), outline=INK)
        d.ellipse([P(.22, .44), P(.78, .56)], fill=(150, 150, 156, 255), outline=INK, width=lw)
        d.polygon([P(.42, .5), P(.3, .3), P(.38, .3), P(.56, .5)], fill=(130, 130, 136, 255), outline=INK)
        d.polygon([P(.7, .48), P(.78, .38), P(.8, .48)], fill=(130, 130, 136, 255), outline=INK)
        for x in (.32, .4, .48): d.rectangle([P(x, .46), P(x + .04, .5)], fill=(60, 70, 90, 255))
        d.line([P(.05, .72), P(.95, .72)], fill=(90, 70, 50, 255), width=lw * 2)
        lab = "UN AEREO DA TRASPORTO · 1945"
    elif name == "crate80":          # cassa di metallo
        d.rectangle([P(.18, .36), P(.82, .76)], fill=(110, 112, 100, 255), outline=INK, width=lw)
        d.rectangle([P(.16, .3), P(.84, .4)], fill=(130, 132, 120, 255), outline=INK, width=lw)
        d.rectangle([P(.46, .4), P(.54, .5)], fill=GD, outline=INK)
        d.text(P(.5, .2), "?", font=f(.14), fill=GD, anchor="mm")
        lab = "LA «CASSA» DELLA LEGGENDA"
    elif name == "barn80":           # fienile
        d.polygon([P(.14, .44), P(.5, .16), P(.86, .44)], fill=(150, 60, 40, 255), outline=INK)
        d.rectangle([P(.2, .44), P(.8, .8)], fill=(170, 80, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.4, .56), P(.6, .8)], fill=(90, 50, 30, 255), outline=INK, width=lw)
        d.line([P(.4, .56), P(.6, .8)], fill=PAP, width=lw); d.line([P(.6, .56), P(.4, .8)], fill=PAP, width=lw)
        lab = "UN FIENILE · SECONDO IL RACCONTO"
    elif name == "shop80":           # negozio di cimeli
        d.rectangle([P(.14, .26), P(.86, .82)], fill=(120, 96, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.14, .18), P(.86, .3)], fill=NAVY, outline=INK, width=lw)
        d.text(P(.5, .24), "CIMELI MILITARI", font=f(.05), fill=WHT, anchor="mm")
        d.rectangle([P(.2, .38), P(.56, .7)], fill=(70, 90, 110, 255), outline=INK, width=lw)
        for (x, y) in [(.26, .5), (.36, .56), (.46, .48)]: d.ellipse([P(x, y), P(x + .06, y + .06)], fill=GD, outline=INK)
        d.rectangle([P(.62, .44), P(.8, .82)], fill=(70, 50, 36, 255), outline=INK, width=lw)
        lab = "STOCCARDA · DAL 1974 · SCHEMA"
    elif name == "yacht80":
        d.polygon([P(.08, .6), P(.92, .6), P(.82, .74), P(.16, .74)], fill=WHT, outline=INK)
        d.rectangle([P(.3, .48), P(.66, .6)], fill=WHT, outline=INK, width=lw)
        for x in (.34, .44, .54): d.rectangle([P(x, .51), P(x + .06, .56)], fill=(60, 80, 110, 255))
        d.line([P(.5, .2), P(.5, .48)], fill=INK, width=lw)
        d.text(P(.6, .67), "CARIN II", font=f(.045), fill=NAVY, anchor="mm")
        for j in range(3): d.arc([P(.06 + j * .3, .74), P(.36 + j * .3, .84)], 0, 180, fill=(70, 120, 180, 255), width=lw)
        lab = "LO YACHT · SCHEMA"
    elif name == "mag80":            # settimanale generico (nessun logo reale)
        d.rectangle([P(.24, .08), P(.76, .86)], fill=WHT, outline=INK, width=lw)
        d.rectangle([P(.24, .08), P(.76, .2)], fill=RD)
        d.text(P(.5, .14), "SETTIMANALE", font=f(.05), fill=WHT, anchor="mm")
        d.rectangle([P(.3, .26), P(.7, .58)], fill=BLK)
        d.text(P(.5, .42), "FH", font=f(.1), fill=GD, anchor="mm")
        d.text(P(.5, .66), "DIARI", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .75), "SCOPERTI!", font=f(.06), fill=RD, anchor="mm")
        lab = "LA COPERTINA · RICOSTRUZIONE"
    elif name == "cash80":           # mazzette di banconote
        for j, (x, y) in enumerate([(.14, .52), (.42, .52), (.28, .36), (.56, .36), (.42, .2)]):
            d.rectangle([P(x, y), P(x + .3, y + .14)], fill=(150, 170, 140, 255), outline=INK, width=lw)
            d.rectangle([P(x + .12, y), P(x + .18, y + .14)], fill=GD)
        lab = "MARCHI IN CONTANTI"
    elif name == "case80":           # valigetta
        d.rounded_rectangle([P(.14, .34), P(.86, .76)], radius=int(S * .04), fill=(70, 50, 36, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.4, .24), P(.6, .34)], outline=INK, width=lw * 2)
        d.rectangle([P(.3, .44), P(.36, .5)], fill=GD); d.rectangle([P(.64, .44), P(.7, .5)], fill=GD)
        lab = "CONSEGNE IN VALIGETTA"
    elif name == "uv80":             # pagina sotto la lampada UV
        d.rectangle([P(.2, .4), P(.8, .86)], fill=(170, 190, 255, 255), outline=INK, width=lw)
        for y in (.5, .58, .66, .74): d.line([P(.28, y), P(.72, y)], fill=(80, 90, 180, 255), width=lw)
        d.polygon([P(.36, .1), P(.64, .1), P(.72, .3), P(.28, .3)], fill=(60, 60, 70, 255), outline=INK)
        for x in (.3, .42, .58, .7): d.line([P(.5, .3), P(x, .42)], fill=UV, width=lw)
        lab = "LA CARTA BRILLA AI RAGGI UV"
    elif name == "thread80":         # filo della rilegatura
        d.rectangle([P(.2, .2), P(.8, .78)], fill=BLK, outline=INK, width=lw)
        d.line([P(.5, .2), P(.5, .78)], fill=(70, 70, 76, 255), width=lw * 2)
        for y in (.3, .45, .6): d.ellipse([P(.47, y), P(.53, y + .05)], fill=RD)
        d.ellipse([P(.56, .4), P(.9, .74)], outline=GD, width=lw * 2); d.line([P(.86, .7), P(.96, .84)], fill=GD, width=lw * 3)
        lab = "FILI SINTETICI DEL DOPOGUERRA"
    elif name == "ink80":            # boccetta d'inchiostro
        d.rectangle([P(.34, .4), P(.66, .78)], fill=(30, 30, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.42, .3), P(.58, .4)], fill=(60, 60, 64, 255), outline=INK)
        d.line([P(.6, .12), P(.78, .5)], fill=INK, width=lw * 2)
        lab = "INCHIOSTRO RECENTE"
    elif name == "tea80":            # tazza di tè
        d.ellipse([P(.18, .62), P(.82, .74)], fill=WHT, outline=INK, width=lw)
        d.polygon([P(.28, .36), P(.72, .36), P(.66, .66), P(.34, .66)], fill=WHT, outline=INK)
        d.ellipse([P(.28, .32), P(.72, .4)], fill=TEA, outline=INK)
        d.arc([P(.66, .4), P(.82, .56)], 270, 90, fill=INK, width=lw * 2)
        for x in (.4, .5, .6): d.arc([P(x - .04, .12), P(x + .04, .3)], 90, 270, fill=(200, 200, 200, 255), width=lw)
        lab = "INVECCHIATI COL TÈ"
    elif name == "book80":           # raccolta di discorsi usata come fonte
        d.rectangle([P(.2, .14), P(.8, .82)], fill=(120, 40, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .14), P(.27, .82)], fill=(90, 30, 30, 255))
        d.text(P(.54, .36), "DISCORSI", font=f(.07), fill=GD, anchor="mm")
        d.text(P(.54, .48), "1932-1945", font=f(.06), fill=GD, anchor="mm")
        lab = "LA FONTE COPIATA"
    elif name == "hand80":           # confronto calligrafico Kujau contro Kujau
        for x in (.08, .54):
            d.rectangle([P(x, .2), P(x + .38, .7)], fill=PAP, outline=INK, width=lw)
            for j in range(4):
                y = .3 + j * .1
                d.line([P(x + .04, y), P(x + .12, y - .03), P(x + .2, y + .02), P(x + .32, y - .02)], fill=INK, width=lw)
        d.text(P(.5, .45), "=", font=f(.12), fill=RD, anchor="mm")
        d.text(P(.27, .78), "«DIARIO»", font=f(.045), fill=GD, anchor="mm"); d.text(P(.73, .78), "«CONFRONTO»", font=f(.045), fill=GD, anchor="mm")
        lab = "STESSA MANO: KUJAU"
    elif name == "mics80":           # conferenza stampa
        d.rectangle([P(.1, .56), P(.9, .64)], fill=(90, 70, 50, 255), outline=INK, width=lw)
        for j, x in enumerate((.24, .36, .5, .64, .76)):
            d.line([P(x, .56), P(x + (j - 2) * .03, .34)], fill=INK, width=lw * 2)
            d.ellipse([P(x + (j - 2) * .03 - .035, .28), P(x + (j - 2) * .03 + .035, .38)], fill=[RD, NAVY, GD, (60, 120, 80, 255), RD][j], outline=INK)
        d.rectangle([P(.42, .64), P(.58, .86)], fill=(90, 70, 50, 255), outline=INK)
        lab = "CONFERENZA STAMPA"
    elif name == "archive80":        # scaffali dell'archivio federale
        for r in range(3):
            y = .2 + r * .2
            d.rectangle([P(.12, y + .16), P(.88, y + .18)], fill=(110, 100, 90, 255))
            for j in range(9): d.rectangle([P(.14 + j * .082, y + .02), P(.2 + j * .082, y + .16)], fill=[(180, 160, 120, 255), (150, 130, 100, 255)][j % 2], outline=INK)
        lab = "ARCHIVIO FEDERALE · SCHEMA"
    elif name == "lab80":            # microscopio / laboratorio
        d.rectangle([P(.3, .76), P(.76, .82)], fill=(70, 74, 82, 255), outline=INK)
        d.line([P(.62, .76), P(.62, .4)], fill=(150, 156, 166, 255), width=lw * 4)
        d.line([P(.62, .42), P(.46, .2)], fill=(150, 156, 166, 255), width=lw * 5)
        d.rectangle([P(.38, .56), P(.64, .6)], fill=(150, 156, 166, 255), outline=INK)
        d.line([P(.46, .3), P(.46, .54)], fill=(90, 96, 106, 255), width=lw * 3)
        lab = "ANALISI DI LABORATORIO"
    elif name == "border80":         # sbarra di confine
        d.rectangle([P(.14, .4), P(.2, .8)], fill=(120, 120, 126, 255), outline=INK)
        for j in range(6): d.rectangle([P(.2 + j * .12, .44), P(.32 + j * .12, .5)], fill=(RD if j % 2 == 0 else WHT), outline=INK)
        d.rectangle([P(.64, .52), P(.86, .8)], fill=(200, 200, 190, 255), outline=INK, width=lw)
        lab = "IL CONFINE CON L'AUSTRIA"
    elif name == "gallery80":        # galleria dei falsi
        for (x, y, w, h, c) in [(.08, .2, .26, .32, (90, 130, 170)), (.38, .16, .26, .4, (190, 140, 80)), (.68, .22, .26, .3, (120, 160, 110))]:
            d.rectangle([P(x, y), P(x + w, y + h)], fill=GD, outline=INK, width=lw)
            d.rectangle([P(x + .03, y + .03), P(x + w - .03, y + h - .03)], fill=c + (255,))
        d.text(P(.5, .7), "«FALSI AUTENTICI»", font=f(.06), fill=PAP, anchor="mm")
        lab = "LA GALLERIA DEI FALSI"
    elif name == "ballot80":         # urna elettorale
        d.rectangle([P(.24, .4), P(.76, .82)], fill=(200, 200, 210, 255), outline=INK, width=lw)
        d.rectangle([P(.4, .38), P(.6, .42)], fill=INK)
        d.rectangle([P(.42, .16), P(.58, .4)], fill=WHT, outline=INK)
        d.text(P(.5, .6), "VOTO", font=f(.07), fill=NAVY, anchor="mm")
        lab = "CANDIDATO SINDACO · 1996"
    elif name == "license80":        # patente falsa
        d.rounded_rectangle([P(.12, .3), P(.88, .7)], radius=int(S * .03), fill=(220, 160, 170, 255), outline=INK, width=lw)
        d.rectangle([P(.18, .38), P(.38, .62)], fill=(170, 170, 176, 255), outline=INK)
        for y in (.42, .5, .58): d.line([P(.44, y), P(.8, y)], fill=INK, width=lw)
        lab = "PATENTI FALSE"
    elif name == "hess80":           # piccolo aereo verso la Scozia
        d.ellipse([P(.2, .44), P(.8, .54)], fill=(150, 150, 156, 255), outline=INK, width=lw)
        d.polygon([P(.44, .48), P(.36, .24), P(.46, .24), P(.58, .48)], fill=(130, 130, 136, 255), outline=INK)
        d.polygon([P(.44, .5), P(.36, .74), P(.46, .74), P(.58, .5)], fill=(130, 130, 136, 255), outline=INK)
        d.text(P(.5, .84), "1941 · IL VOLO DI HESS", font=f(.05), fill=GD, anchor="mm")
        lab = None
    elif name == "phone80":
        d.rounded_rectangle([P(.2, .4), P(.8, .78)], radius=int(S * .06), fill=(60, 60, 66, 255), outline=INK, width=lw)
        d.arc([P(.18, .16), P(.82, .56)], 200, 340, fill=(60, 60, 66, 255), width=lw * 6)
        d.ellipse([P(.38, .48), P(.62, .72)], fill=PAP, outline=INK, width=lw)
        lab = "AL TELEFONO"
    elif name == "pie80":            # soldi mai ritrovati
        d.ellipse([P(.15, .12), P(.85, .82)], fill=(60, 64, 72, 255), outline=INK)
        d.pieslice([P(.15, .12), P(.85, .82)], -90, 104, fill=GD, outline=INK)
        d.text(P(.62, .4), "5+", font=f(.09), fill=INK, anchor="mm")
        lab = "OLTRE 5 MLN DI MARCHI SPARITI"
    elif name == "uniform80":        # giacca d'uniforme generica appesa (nessuna insegna)
        d.line([P(.3, .16), P(.7, .16)], fill=INK, width=lw * 2); d.arc([P(.44, .06), P(.56, .18)], 180, 360, fill=INK, width=lw * 2)
        d.polygon([P(.3, .18), P(.7, .18), P(.78, .82), P(.22, .82)], fill=(190, 190, 196, 255), outline=INK)
        d.line([P(.5, .2), P(.5, .82)], fill=INK, width=lw)
        for y in (.34, .46, .58, .7): d.ellipse([P(.52, y), P(.56, y + .04)], fill=GD)
        lab = "UN'UNIFORME COME ESCA"
    elif name == "kujau80":          # sagoma del falsario con penna
        g79._fig(d, P, lw, .5, .14, 1.05, body=(90, 70, 60, 255), hair=(60, 50, 40, 255))
        d.line([P(.62, .5), P(.78, .36)], fill=GD, width=lw * 3)
        lab = "KUJAU · SAGOMA"
    elif name == "heid80":           # sagoma del reporter con macchina fotografica
        g79._fig(d, P, lw, .5, .14, 1.05, body=(60, 70, 90, 255), hair=(150, 140, 120, 255))
        d.rectangle([P(.4, .42), P(.6, .54)], fill=INK); d.ellipse([P(.46, .44), P(.54, .52)], fill=(120, 140, 170, 255))
        lab = "HEIDEMANN · SAGOMA"
    elif name == "prof80":           # sagoma dello storico
        g79._fig(d, P, lw, .5, .14, 1.05, body=(70, 60, 50, 255), hair=(200, 200, 200, 255))
        d.rectangle([P(.44, .2), P(.49, .23)], outline=INK, width=lw); d.rectangle([P(.51, .2), P(.56, .23)], outline=INK, width=lw)
        lab = "LO STORICO · SAGOMA"
    elif name == "tv80":             # televisore
        d.rounded_rectangle([P(.14, .2), P(.86, .74)], radius=int(S * .04), fill=(60, 60, 66, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .26), P(.7, .68)], fill=(100, 140, 170, 255))
        d.ellipse([P(.74, .3), P(.82, .38)], fill=GD); d.line([P(.4, .2), P(.3, .06)], fill=INK, width=lw); d.line([P(.5, .2), P(.6, .06)], fill=INK, width=lw)
        lab = "IN TV A NEW YORK"
    elif name == "tvg80":            # televisore generico
        d.rounded_rectangle([P(.14, .2), P(.86, .74)], radius=int(S * .04), fill=(60, 60, 66, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .26), P(.7, .68)], fill=(100, 140, 170, 255))
        d.ellipse([P(.74, .3), P(.82, .38)], fill=GD); d.line([P(.4, .2), P(.3, .06)], fill=INK, width=lw); d.line([P(.5, .2), P(.6, .06)], fill=INK, width=lw)
        lab = "TV E DOCUMENTARI"
    elif name == "satire80":         # maschere del teatro per film e satira
        d.ellipse([P(.12, .22), P(.52, .66)], fill=WHT, outline=INK, width=lw)
        d.ellipse([P(.48, .3), P(.88, .74)], fill=GD, outline=INK, width=lw)
        d.arc([P(.22, .4), P(.42, .56)], 20, 160, fill=INK, width=lw * 2)
        d.arc([P(.58, .56), P(.78, .7)], 200, 340, fill=INK, width=lw * 2)
        lab = "LIBRI, FILM E SERIE"
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c80[k] = out
    return out

_prev_icon_80 = fx.icon
def _icon_80(name, size, color=None):
    if isinstance(name, str):
        m = spic80(name, size)
        if m is not None: return m
    return _prev_icon_80(name, size, color)
fx.icon = _icon_80
for _m in (g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_80
    except Exception: pass

def cover_folder80(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 80, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 080", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "I DIARI\nCHE NON ERANO", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "AMBURGO · APRILE 1983", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

# ---------------- SCENOGRAFIA PRINCIPALE: lo scaffale dei quaderni e il contatore dei marchi che si riempiono
STEPS = [  # (quaderni arrivati, milioni di marchi pagati, titolo, nota)
    (0, 0.0, "LO SCAFFALE DEI DIARI · SCHEMA", ""),
    (1, 0.0, "1980 · IL PRIMO QUADERNO", "visto da un collezionista"),
    (0, 0.2, "27 GENNAIO 1981 · IL PRIMO ACCONTO", "200.000 marchi in contanti"),
    (18, 1.81, "29 LUGLIO 1981 · 18 VOLUMI", "1,81 milioni di marchi"),
    (35, 1.81, "GIUGNO 1982 · 35 VOLUMI", "il prezzo per volume sale"),
    (58, 9.3, "APRILE 1983 · UNA SESSANTINA", "circa 9,3 milioni di marchi"),
    (58, 9.3, "6 MAGGIO 1983 · TUTTO FALSO", "materiali del dopoguerra"),
]
_shelf = {}
def shelf_img(n):
    if n in _shelf: return _shelf[n]
    vols, mln, tit, note = STEPS[n]
    W_, H_ = 1500, 820
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fs = font(COURR, 22)
    d.text((60, 50), tit, font=font(OSW, 34, 700), fill=GD, anchor="lm")
    # scaffale con 62 posti (6 file)
    for r in range(6):
        y = 110 + r * 105
        d.rectangle([60, y + 90, 940, y + 98], fill=(110, 90, 70, 255))
        for j in range(11):
            k = r * 11 + j
            if k >= 62: break
            x = 70 + j * 78
            if k < vols:
                c = (200, 60, 50, 255) if n == 6 else (34, 32, 34, 255)
                d.rectangle([x, y + 10, x + 62, y + 90], fill=c, outline=(150, 140, 120, 255), width=2)
                d.text((x + 31, y + 36), "FH", font=font(OSW, 20, 700), fill=GD, anchor="mm")
            else:
                d.rectangle([x, y + 10, x + 62, y + 90], outline=(70, 74, 80, 255), width=2)
    d.text((500, 770), f"QUADERNI CONSEGNATI: {vols if vols < 58 else 'UNA SESSANTINA'}", font=font(OSW, 30, 700), fill=WHITE + (255,), anchor="mm")
    # contatore marchi
    d.text((1210, 110), "MARCHI PAGATI\nDALL'EDITORE", font=font(OSW, 30, 700), fill=GD, anchor="ma", align="center")
    d.rectangle([1130, 220, 1290, 700], outline=(200, 190, 170, 255), width=3)
    hh = int(476 * min(1, mln / 9.3))
    if hh: d.rectangle([1133, 697 - hh, 1287, 697], fill=(200, 50, 40, 255))
    txt = "—" if mln == 0 else ((f"{mln:.2f}".rstrip("0").rstrip(".").replace(".", ",")) + " MLN")
    d.text((1210, 740), txt, font=font(OSW, 44, 700), fill=WHITE + (255,), anchor="mm")
    if note: d.text((1210, 790), note, font=fs, fill=(200, 190, 170, 255), anchor="mm")
    d.text((W_ - 20, 40), "schema · non in scala · cifre dalle fonti", font=fs, fill=(170, 160, 140, 255), anchor="rm")
    if n == 6:
        st = stamp_img("FALSO", size=170, rot=-12); im.alpha_composite(st, (500 - st.width // 2, 420 - st.height // 2))
    _shelf[n] = im
    return im
