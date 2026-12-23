# Elementi grafici del caso 082 (lo schema Madoff, New York 1960-2008, condanne 2009-2014, rimborsi fino al 2024).
# Tutto disegnato da codice: luoghi, oggetti e persone sono SCHEMI e SAGOME stilizzate. Nessuna foto reale, nessun ritratto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "081-corona"))
sys.path.insert(0, os.path.join(HERE, "..", "080-diari"))
sys.path.insert(0, os.path.join(HERE, "..", "079-hatton"))
from g81 import *
import g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"New York": (-74.0, 40.71), "Boston": (-71.06, 42.36), "Washington": (-77.04, 38.9), "Palm Beach": (-80.04, 26.7),
            "Butner": (-78.76, 36.13), "Miami": (-80.19, 25.76), "Londra": (-0.13, 51.51), "Milano": (9.19, 45.46), "Vienna": (16.37, 48.21),
            "Ginevra": (6.14, 46.2), "Madrid": (-3.7, 40.42), "Parigi": (2.35, 48.86), "Long Island": (-73.13, 40.79), "Montauk": (-71.95, 41.04),
            "Philadelphia": (-75.16, 39.95), "Tuscaloosa": (-87.57, 33.21), "Roma": (12.5, 41.9)})

_c82 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
NAVY = (36, 44, 78, 255); WHT = (238, 234, 226, 255); GRN = (60, 170, 90, 255); STEEL = (110, 114, 122, 255)
BRICK = (150, 70, 56, 255); SKIN = (210, 170, 140, 255); SUIT = (52, 56, 68, 255); DARK = (30, 34, 40, 255)

def _man(d, P, lw, cx, base, h, body=SUIT, hair=(200, 200, 205, 255), tie=RD):
    r = h * .13
    d.ellipse([P(cx - r, base - h), P(cx + r, base - h + 2 * r)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(cx - r, base - h - r * .1), P(cx + r, base - h + r * 1.1)], 180, 360, fill=hair)
    d.rounded_rectangle([P(cx - h * .24, base - h + 2.2 * r), P(cx + h * .24, base)], radius=int(h * 40), fill=body, outline=INK, width=lw)
    if tie:
        d.polygon([P(cx, base - h + 2.3 * r), P(cx - h * .03, base - h * .45), P(cx, base - h * .38), P(cx + h * .03, base - h * .45)], fill=tie)

def spic82(name, size):
    k = (name, size)
    if k in _c82: return _c82[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    fm = lambda r: font(COURR, max(8, int(S * r)))
    lab = None
    if name == "lipstick82":           # torre ovale a gradoni (schema)
        for j, (w_, y0) in enumerate([(.36, .14), (.30, .36), (.24, .56)][::-1]):
            pass
        d.rounded_rectangle([P(.3, .12), P(.7, .86)], radius=int(S * .12), fill=BRICK, outline=INK, width=lw)
        d.rounded_rectangle([P(.34, .06), P(.66, .4)], radius=int(S * .1), fill=(170, 84, 66, 255), outline=INK, width=lw)
        for y in [x / 100 for x in range(16, 84, 6)]:
            d.line([P(.31, y), P(.69, y)], fill=(110, 50, 40, 255), width=lw)
        lab = "IL «LIPSTICK BUILDING» · SCHEMA"
    elif name == "floor17_82":
        d.rectangle([P(.24, .12), P(.76, .84)], fill=(90, 70, 52, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.3, .18), P(.7, .5)], fill=(70, 54, 40, 255), outline=INK, width=lw)
        d.ellipse([P(.62, .52), P(.68, .58)], fill=GD)
        d.rectangle([P(.32, .58), P(.68, .74)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .66), "RAMO\nINVESTIMENTI", font=f(.05), fill=RD, anchor="mm", align="center")
        d.text(P(.5, .33), "$", font=f(.18), fill=GD, anchor="mm")
        lab = "IL RAMO D'INVESTIMENTO · SCHEMA"
    elif name == "statement82":
        d.rectangle([P(.2, .08), P(.8, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .15), "ESTRATTO CONTO", font=f(.055), fill=INK, anchor="mm")
        for j in range(7):
            y = .25 + j * .07
            d.line([P(.26, y), P(.5, y)], fill=(120, 110, 90, 255), width=lw)
            d.text(P(.74, y), "+ ok", font=fm(.04), fill=GRN, anchor="rm")
        d.rectangle([P(.24, .76), P(.76, .84)], fill=(220, 208, 176, 255))
        d.text(P(.5, .8), "SALDO: $ ••••••", font=f(.045), fill=INK, anchor="mm")
        lab = "ESTRATTO CONTO · RICOSTRUZIONE"
    elif name == "line45_82":
        d.rectangle([P(.1, .12), P(.9, .82)], fill=DARK, outline=(120, 110, 90, 255), width=lw)
        for x in [.2, .35, .5, .65, .8]: d.line([P(x, .14), P(x, .8)], fill=(50, 56, 64, 255), width=lw // 2 or 1)
        pts = [(.14, .6), (.22, .48), (.3, .66), (.38, .44), (.46, .7), (.54, .4), (.62, .62), (.7, .34), (.78, .58), (.86, .46)]
        d.line([P(*q) for q in pts], fill=(150, 150, 160, 255), width=lw * 2)
        d.line([P(.14, .74), P(.86, .2)], fill=GRN, width=lw * 4)
        d.text(P(.16, .2), "MADOFF", font=f(.05), fill=GRN, anchor="lm")
        d.text(P(.6, .76), "MERCATO", font=f(.045), fill=(170, 170, 180, 255), anchor="lm")
        lab = "SEMPRE SU · SCHEMA"
    elif name == "ponzi82":
        cols = [(.5, .16)] + [(.3 + .4 * j, .42) for j in range(2)] + [(.18 + .21 * j, .7) for j in range(4)]
        for (x, y) in cols:
            d.ellipse([P(x - .05, y - .05), P(x + .05, y + .05)], fill=SKIN, outline=INK, width=lw)
            d.rectangle([P(x - .06, y + .05), P(x + .06, y + .14)], fill=SUIT)
        for a_, b_ in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]:
            d.line([P(cols[b_][0], cols[b_][1] - .06), P(cols[a_][0], cols[a_][1] + .16)], fill=GD, width=lw * 2)
        d.text(P(.5, .9), "I NUOVI PAGANO I VECCHI", font=f(.05), fill=GD, anchor="mm")
        lab = None
    elif name == "feeder82":
        for j, x in enumerate([.22, .5, .78]):
            d.polygon([P(x - .13, .14), P(x + .13, .14), P(x + .03, .4), P(x - .03, .4)], fill=STEEL, outline=INK)
            for q in range(3): d.ellipse([P(x - .08 + q * .06, .06), P(x - .04 + q * .06, .1)], fill=GD)
            d.line([P(x, .4), P(.5, .62)], fill=STEEL, width=lw * 4)
        d.rectangle([P(.38, .62), P(.62, .82)], fill=RD, outline=INK, width=lw)
        d.text(P(.5, .72), "MADOFF", font=f(.05), fill=WHT, anchor="mm")
        lab = "FONDI «FEEDER» · SCHEMA"
    elif name == "madoff82":
        _man(d, P, lw, .5, .86, .76); lab = "BERNARD MADOFF · SAGOMA"
    elif name == "markop82":
        _man(d, P, lw, .4, .86, .7, body=(70, 90, 120, 255), hair=(60, 50, 40, 255), tie=None)
        d.rectangle([P(.58, .46), P(.84, .82)], fill=(60, 64, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.62, .5), P(.8, .58)], fill=(150, 200, 150, 255))
        for r_ in range(3):
            for c_ in range(3): d.rectangle([P(.62 + c_ * .065, .62 + r_ * .065), P(.67 + c_ * .065, .67 + r_ * .065)], fill=PAP)
        lab = "HARRY MARKOPOLOS · SAGOMA"
    elif name == "sec82":
        d.polygon([P(.14, .3), P(.5, .1), P(.86, .3)], fill=PAP, outline=INK)
        d.rectangle([P(.14, .3), P(.86, .36)], fill=PAP, outline=INK, width=lw)
        for x in [.2, .34, .48, .62, .76]: d.rectangle([P(x, .38), P(x + .05, .74)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.1, .74), P(.9, .82)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .24), "SEC", font=f(.07), fill=INK, anchor="mm")
        lab = "SEC · AUTORITÀ DI BORSA USA"
    elif name == "lifeguard82":
        d.rectangle([P(0, .72), P(1, .9)], fill=(230, 210, 150, 255))
        for x in [x / 10 for x in range(0, 10)]: d.arc([P(x, .62), P(x + .1, .72)], 180, 360, fill=(70, 120, 190, 255), width=lw * 2)
        d.line([P(.36, .74), P(.46, .3)], fill=WHT, width=lw * 3); d.line([P(.64, .74), P(.54, .3)], fill=WHT, width=lw * 3)
        d.line([P(.4, .55), P(.6, .55)], fill=WHT, width=lw * 2)
        d.rectangle([P(.42, .26), P(.58, .32)], fill=RD)
        d.ellipse([P(.7, .08), P(.86, .24)], fill=GD)
        lab = "BAGNINO D'ESTATE"
    elif name == "sprinkler82":
        d.rectangle([P(0, .74), P(1, .9)], fill=(70, 140, 70, 255))
        d.rectangle([P(.47, .56), P(.53, .76)], fill=STEEL, outline=INK)
        for a in range(200, 341, 20):
            r = .34; x = .5 + r * math.cos(math.radians(a)); y = .56 + r * math.sin(math.radians(a))
            d.line([P(.5, .56), P(x, y)], fill=(120, 170, 230, 255), width=lw)
            d.ellipse([P(x - .015, y - .015), P(x + .015, y + .015)], fill=(120, 170, 230, 255))
        lab = "IMPIANTI DI IRRIGAZIONE"
    elif name == "screen82":
        d.rectangle([P(.12, .14), P(.88, .7)], fill=DARK, outline=STEEL, width=lw * 2)
        rows = ["ABC  12 1/4  +", "XYZ  31 1/2  -", "KLM   8 3/4  +", "QRS  44 1/8  +"]
        for j, r_ in enumerate(rows):
            d.text(P(.18, .22 + j * .11), r_, font=fm(.05), fill=(GRN if r_.endswith("+") else RD), anchor="lm")
        d.rectangle([P(.42, .7), P(.58, .8)], fill=STEEL); d.rectangle([P(.3, .8), P(.7, .84)], fill=STEEL)
        lab = "SCAMBI AL COMPUTER · SCHEMA"
    elif name == "sons82":
        _man(d, P, lw, .32, .86, .62, hair=(70, 60, 50, 255)); _man(d, P, lw, .68, .86, .66, hair=(90, 70, 50, 255))
        lab = "I DUE FIGLI · SAGOME"
    elif name == "brother82":
        _man(d, P, lw, .5, .86, .7, hair=(170, 170, 175, 255), tie=(40, 80, 160, 255)); lab = "IL FRATELLO · SAGOMA"
    elif name == "penthouse82":
        d.rectangle([P(.2, .3), P(.8, .9)], fill=(60, 64, 76, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .18), P(.7, .3)], fill=(80, 84, 96, 255), outline=INK, width=lw)
        for r_ in range(5):
            for c_ in range(4):
                lit = (r_ * 4 + c_) % 5 == 0
                d.rectangle([P(.26 + c_ * .14, .36 + r_ * .1), P(.34 + c_ * .14, .42 + r_ * .1)], fill=(GD if lit else (40, 44, 54, 255)))
        d.rectangle([P(.36, .21), P(.64, .27)], fill=GD)
        d.ellipse([P(.76, .04), P(.9, .18)], fill=(220, 220, 200, 255))
        lab = "L'ATTICO A MANHATTAN · SCHEMA"
    elif name == "auditor82":
        d.rectangle([P(.2, .3), P(.8, .84)], fill=(200, 180, 150, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .22), P(.8, .32)], fill=NAVY, outline=INK, width=lw)
        d.text(P(.5, .27), "STUDIO CONTABILE", font=f(.045), fill=WHT, anchor="mm")
        d.rectangle([P(.28, .42), P(.48, .6)], fill=(150, 190, 220, 255), outline=INK, width=lw)
        d.rectangle([P(.56, .5), P(.72, .84)], fill=(110, 80, 60, 255), outline=INK, width=lw)
        d.text(P(.5, .93), "", font=f(.04), fill=PAP)
        lab = "UN PICCOLO STUDIO · SCHEMA"
    elif name == "printer82":
        d.rectangle([P(.18, .4), P(.82, .66)], fill=(200, 196, 186, 255), outline=INK, width=lw)
        d.rectangle([P(.28, .2), P(.72, .42)], fill=PAP, outline=INK, width=lw)
        for j in range(3): d.line([P(.32, .26 + j * .05), P(.66, .26 + j * .05)], fill=(130, 120, 100, 255), width=lw)
        d.rectangle([P(.28, .64), P(.72, .9)], fill=PAP, outline=INK, width=lw)
        for j in range(4): d.line([P(.32, .7 + j * .045), P(.68, .7 + j * .045)], fill=(130, 120, 100, 255), width=lw)
        d.ellipse([P(.7, .48), P(.76, .54)], fill=GRN)
        lab = "CARTE STAMPATE IN UFFICIO"
    elif name == "account82":
        d.rectangle([P(.16, .2), P(.84, .8)], fill=STEEL, outline=INK, width=lw * 2)
        d.ellipse([P(.38, .34), P(.62, .58)], fill=GD, outline=INK, width=lw)
        d.text(P(.5, .46), "$", font=f(.12), fill=INK, anchor="mm")
        d.text(P(.5, .7), "UN SOLO CONTO", font=f(.055), fill=WHT, anchor="mm")
        lab = "IL CONTO IN BANCA · SCHEMA"
    elif name == "globe82":
        d.ellipse([P(.16, .12), P(.84, .8)], fill=(50, 90, 150, 255), outline=INK, width=lw * 2)
        for a in (.3, .5, .7): d.arc([P(.16, .12 + (a - .5) * .0), P(.84, .8)], 0, 360, fill=(80, 120, 180, 255))
        d.line([P(.5, .12), P(.5, .8)], fill=(90, 130, 190, 255), width=lw); d.line([P(.16, .46), P(.84, .46)], fill=(90, 130, 190, 255), width=lw)
        d.ellipse([P(.33, .12), P(.67, .8)], outline=(90, 130, 190, 255), width=lw)
        for (x, y) in [(.32, .32), (.58, .28), (.66, .54), (.42, .62), (.5, .42), (.74, .38)]:
            d.ellipse([P(x - .025, y - .025), P(x + .025, y + .025)], fill=RD, outline=INK)
        lab = "VITTIME IN TUTTO IL MONDO"
    elif name == "fund82":
        for j in range(4):
            x0 = .14 + j * .05; y0 = .18 + j * .1
            d.rectangle([P(x0, y0), P(x0 + .56, y0 + .26)], fill=(220, 236, 220, 255), outline=INK, width=lw)
            d.text(P(x0 + .04, y0 + .08), "RIMBORSO", font=f(.04), fill=INK, anchor="lm")
            d.line([P(x0 + .3, y0 + .19), P(x0 + .52, y0 + .19)], fill=INK, width=lw)
        lab = "I RIMBORSI · SCHEMA"
    elif name == "trustee82":
        d.rounded_rectangle([P(.2, .36), P(.8, .78)], radius=int(S * .03), fill=(110, 80, 50, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.42, .28), P(.58, .36)], outline=INK, width=lw * 2)
        d.line([P(.2, .52), P(.8, .52)], fill=INK, width=lw)
        for (x, y) in [(.1, .2), (.86, .18), (.9, .6), (.06, .66)]:
            d.ellipse([P(x - .04, y - .04), P(x + .04, y + .04)], fill=GD, outline=INK)
            d.line([P(x, y), P(.5, .56)], fill=GD, width=lw)
        lab = "IL CURATORE · RECUPERI"
    elif name == "redflag82":
        d.line([P(.3, .12), P(.3, .88)], fill=INK, width=lw * 3)
        d.polygon([P(.3, .14), P(.8, .26), P(.3, .4)], fill=RD, outline=INK)
        d.text(P(.62, .6), "29", font=f(.2), fill=RD, anchor="mm")
        lab = "29 SEGNALI D'ALLARME"
    elif name == "nofix82":            # nessuna verifica con l'esterno
        d.rectangle([P(.12, .3), P(.4, .7)], fill=PAP, outline=INK, width=lw)
        d.text(P(.26, .5), "MADOFF", font=f(.045), fill=INK, anchor="mm")
        d.rectangle([P(.6, .3), P(.88, .7)], fill=PAP, outline=INK, width=lw)
        d.text(P(.74, .5), "ARCHIVIO\nTITOLI", font=f(.045), fill=INK, anchor="mm", align="center")
        d.line([P(.42, .5), P(.58, .5)], fill=GREY + (255,), width=lw * 2)
        d.text(P(.5, .4), "?", font=f(.12), fill=RD, anchor="mm")
        lab = "MAI CONTROLLATO ALL'ESTERNO"
    elif name == "cash82":
        for j in range(5):
            d.rectangle([P(.2 + j * .03, .5 - j * .07), P(.66 + j * .03, .7 - j * .07)], fill=(120, 170, 110, 255), outline=INK, width=lw)
            d.ellipse([P(.38 + j * .03, .55 - j * .07), P(.48 + j * .03, .65 - j * .07)], outline=INK, width=lw)
        lab = "SOLDI VERI · POCHI"
    elif name == "envelope_cash82":
        d.rectangle([P(.16, .3), P(.84, .74)], fill=PAP, outline=INK, width=lw)
        d.polygon([P(.16, .3), P(.5, .54), P(.84, .3)], outline=INK, fill=(220, 208, 176, 255))
        d.text(P(.5, .64), "BONUS?", font=f(.07), fill=RD, anchor="mm")
        lab = "I BONUS IN ANTICIPO"
    elif name == "bank_it82":
        d.polygon([P(.14, .32), P(.5, .14), P(.86, .32)], fill=PAP, outline=INK)
        for x in [.2, .38, .56, .74]: d.rectangle([P(x, .36), P(x + .06, .72)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.12, .72), P(.88, .8)], fill=PAP, outline=INK, width=lw)
        for j, c in enumerate([(0, 140, 70, 255), WHT, (200, 40, 50, 255)]): d.rectangle([P(.44 + j * .04, .2), P(.48 + j * .04, .28)], fill=c)
        lab = "BANCHE ITALIANE ESPOSTE"
    elif name == "hourglass82":
        d.polygon([P(.3, .14), P(.7, .14), P(.52, .48), P(.7, .84), P(.3, .84), P(.48, .48)], fill=(230, 220, 190, 255), outline=INK)
        d.polygon([P(.36, .2), P(.64, .2), P(.5, .44)], fill=GD); d.polygon([P(.38, .8), P(.62, .8), P(.5, .62)], fill=GD)
        lab = None
    elif name == "court82":
        d.polygon([P(.14, .3), P(.5, .1), P(.86, .3)], fill=(200, 190, 170, 255), outline=INK)
        d.rectangle([P(.14, .3), P(.86, .36)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        for x in [.2, .34, .48, .62, .76]: d.rectangle([P(x, .38), P(x + .05, .74)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .74), P(.9, .82)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.line([P(.5, .14), P(.5, .27)], fill=INK, width=lw); d.line([P(.42, .18), P(.58, .18)], fill=INK, width=lw)
        d.arc([P(.39, .17), P(.45, .25)], 0, 180, fill=INK, width=lw); d.arc([P(.55, .17), P(.61, .25)], 0, 180, fill=INK, width=lw)
        lab = "TRIBUNALE FEDERALE · SCHEMA"
    elif name == "prison82":
        d.rectangle([P(.16, .2), P(.84, .82)], fill=(70, 74, 82, 255), outline=INK, width=lw * 2)
        for x in [.24, .34, .44, .54, .64, .74]: d.line([P(x, .22), P(x, .8)], fill=(170, 174, 182, 255), width=lw * 3)
        d.line([P(.16, .4), P(.84, .4)], fill=(170, 174, 182, 255), width=lw * 2)
        lab = "IL CARCERE · SCHEMA"
    elif name == "question82":
        d.ellipse([P(.2, .14), P(.8, .74)], fill=(60, 64, 76, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .44), "?", font=f(.36), fill=GD, anchor="mm"); lab = None
    elif name == "book82":
        d.polygon([P(.14, .26), P(.5, .32), P(.5, .82), P(.14, .76)], fill=PAP, outline=INK)
        d.polygon([P(.86, .26), P(.5, .32), P(.5, .82), P(.86, .76)], fill=(226, 216, 190, 255), outline=INK)
        for j in range(5):
            d.line([P(.2, .38 + j * .07), P(.44, .42 + j * .07)], fill=(130, 120, 100, 255), width=lw)
            d.line([P(.56, .42 + j * .07), P(.8, .38 + j * .07)], fill=(130, 120, 100, 255), width=lw)
        lab = None
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c82[k] = out
    return out

_prev_icon_82 = fx.icon
def _icon_82(name, size, color=None):
    if isinstance(name, str):
        m = spic82(name, size)
        if m is not None: return m
    return _prev_icon_82(name, size, color)
fx.icon = _icon_82
for _m in (g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_82
    except Exception: pass

def cover_folder82(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 82, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 082", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LO SCHEMA\nMADOFF", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "NEW YORK · 1960-2008", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

# ---------------- SCENOGRAFIA PRINCIPALE: lo schema del ramo d'investimento, che si riempie scena dopo scena
FSTEPS = [
    ("IL RAMO D'INVESTIMENTO · COME FUNZIONAVA · SCHEMA", "schema semplificato"),
    ("1 · ENTRANO I SOLDI DEI CLIENTI", "versamenti"),
    ("2 · NESSUN INVESTIMENTO", "i soldi restano su un conto in banca"),
    ("3 · ESTRATTI CONTO INVENTATI", "guadagni scritti, mai realizzati"),
    ("4 · CHI CHIEDE I SOLDI INDIETRO", "pagato con i soldi dei nuovi clienti"),
    ("5 · I FONDI «FEEDER»", "portano clienti da tutto il mondo"),
    ("6 · AUTUNNO 2008", "la crisi: richieste di rimborso per miliardi"),
    ("7 · DICEMBRE 2008", "i soldi non bastano più"),
]
_flow = {}
def flow82_img(n):
    if n in _flow: return _flow[n]
    tit, note = FSTEPS[n]
    W_, H_ = 1500, 820
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fs = font(COURR, 22); fl = font(OSW, 30, 700); fb = font(OSW, 36, 700)
    d.text((50, 46), tit, font=fb, fill=GD, anchor="lm")
    if note: d.text((50, 94), note, font=fs, fill=(200, 190, 170, 255), anchor="lm")
    def box(x0, y0, x1, y1, txt, on, col=(70, 76, 90, 255)):
        d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=(col if on else (44, 48, 56, 255)), outline=((200, 190, 170, 255) if on else (80, 84, 92, 255)), width=3)
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), txt, font=fl, fill=(WHT if on else (100, 104, 112, 255)), anchor="mm", align="center")
    def arr(p, q, on, col=GD, lab=None):
        if not on: return
        d.line([p, q], fill=col, width=7)
        a = math.atan2(q[1] - p[1], q[0] - p[0])
        d.polygon([q, (q[0] - 26 * math.cos(a - .4), q[1] - 26 * math.sin(a - .4)), (q[0] - 26 * math.cos(a + .4), q[1] - 26 * math.sin(a + .4))], fill=col)
        if lab: d.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 24), lab, font=font(OSW, 24, 700), fill=col, anchor="mm")
    box(80, 200, 380, 320, "NUOVI\nCLIENTI", n >= 1)
    box(600, 330, 900, 470, "RAMO\nINVESTIMENTI", n >= 0, col=(120, 50, 44, 255))
    box(1120, 200, 1420, 320, "CONTO IN\nBANCA", n >= 2)
    box(1120, 560, 1420, 680, "ESTRATTI\nCONTO FALSI", n >= 3)
    box(80, 560, 380, 680, "VECCHI CLIENTI\nCHE RITIRANO", n >= 4)
    box(80, 380, 380, 480, "FONDI FEEDER", n >= 5, col=(60, 90, 70, 255))
    arr((380, 270), (600, 380), n >= 1, lab="$")
    arr((900, 380), (1120, 280), n >= 2, lab="$")
    arr((900, 440), (1120, 600), n >= 3, col=(120, 200, 120, 255), lab="GUADAGNI COSTANTI")
    arr((1125, 322), (385, 632), n >= 4, col=RD)
    if n >= 4: d.text((640, 600), "RIMBORSI", font=font(OSW, 26, 700), fill=RD, anchor="mm")
    arr((380, 430), (600, 420), n >= 5, lab="$$$")
    if n >= 6:
        d.text((1270, 760), "RICHIESTE PER MILIARDI", font=font(OSW, 30, 700), fill=RD, anchor="mm")
    if n >= 7:
        st = stamp_img("SOLDI FINITI", size=110, rot=-10); im.alpha_composite(st, (750 - st.width // 2, 640 - st.height // 2))
    d.text((W_ - 20, H_ - 20), "schema semplificato · non in scala · ricostruzione a scopo divulgativo", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    _flow[n] = im
    return im
