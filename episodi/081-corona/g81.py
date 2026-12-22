# Elementi grafici del caso 081 (i «gioielli della corona» irlandesi spariti dal castello di Dublino, 1907).
# Tutto disegnato da codice: luoghi, oggetti e persone sono SCHEMI e SAGOME stilizzate. Nessuna foto reale, nessun ritratto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "080-diari"))
sys.path.insert(0, os.path.join(HERE, "..", "079-hatton"))
from g80 import *
import g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Dublino": (-6.26, 53.35), "Londra": (-0.13, 51.51), "Amsterdam": (4.90, 52.37), "Belfast": (-5.93, 54.6),
            "Cork": (-8.47, 51.9), "Holyhead": (-4.63, 53.31), "Liverpool": (-2.98, 53.41), "Edimburgo": (-3.19, 55.95),
            "Parigi": (2.35, 48.86), "Leamington": (-1.53, 52.29), "Kerry": (-9.6, 52.15)})

_c81 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
NAVY = (36, 44, 78, 255); WHT = (238, 234, 226, 255); BLUE = (70, 120, 190, 255); EM = (40, 150, 80, 255); DIA = (220, 230, 240, 255)
STEEL = (110, 114, 122, 255); STONE = (150, 140, 124, 255); WOOD = (120, 84, 52, 255)

def _star(d, P, cx, cy, r, lw, n=8):
    pts = []
    for k in range(n * 2):
        ang = math.pi / n * k - math.pi / 2; rr = r if k % 2 == 0 else r * .55
        pts.append(P(cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=DIA, outline=INK)
    d.ellipse([P(cx - r * .42, cy - r * .42), P(cx + r * .42, cy + r * .42)], fill=BLUE, outline=GD, width=lw)
    d.line([P(cx - r * .3, cy - r * .3), P(cx + r * .3, cy + r * .3)], fill=RD, width=lw * 2)
    d.line([P(cx + r * .3, cy - r * .3), P(cx - r * .3, cy + r * .3)], fill=RD, width=lw * 2)
    for (dx, dy) in [(0, -.1), (-.08, .05), (.08, .05)]:
        d.ellipse([P(cx + r * dx - r * .07, cy + r * dy - r * .07), P(cx + r * dx + r * .07, cy + r * dy + r * .07)], fill=EM)

def _safe(d, P, lw, x0, y0, x1, y1, open_=False):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=STEEL, outline=INK, width=lw * 2)
    d.rectangle([P(x0 + .03, y0 + .03), P(x1 - .03, y1 - .03)], outline=(70, 74, 80, 255), width=lw)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if open_:
        d.rectangle([P(x0 + .04, y0 + .04), P(x1 - .04, y1 - .04)], fill=(30, 30, 34, 255))
    else:
        d.ellipse([P(cx - .06, cy - .06), P(cx + .06, cy + .06)], fill=GD, outline=INK, width=lw)
        d.rectangle([P(cx + .1, cy - .02), P(cx + .14, cy + .04)], fill=INK)

def _who(d, P, lw, body, hair=None, cap=None, extra=None):
    g79._fig(d, P, lw, .5, .14, 1.05, body=body, hair=hair, cap=cap)

def spic81(name, size):
    k = (name, size)
    if k in _c81: return _c81[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    lab = None
    if name == "star81":
        _star(d, P, .5, .46, .36, lw); lab = "LA STELLA · SCHEMA"
    elif name == "badge81":
        d.ellipse([P(.26, .2), P(.74, .76)], fill=DIA, outline=INK, width=lw)
        d.ellipse([P(.33, .28), P(.67, .68)], fill=BLUE, outline=GD, width=lw)
        d.line([P(.4, .36), P(.6, .6)], fill=RD, width=lw * 3); d.line([P(.6, .36), P(.4, .6)], fill=RD, width=lw * 3)
        for (x, y) in [(.5, .4), (.45, .5), (.55, .5)]: d.ellipse([P(x - .03, y - .03), P(x + .03, y + .03)], fill=EM)
        d.rectangle([P(.44, .08), P(.56, .2)], fill=BLUE, outline=INK)
        lab = "IL DISTINTIVO · SCHEMA"
    elif name == "jewels81":
        _star(d, P, .3, .44, .22, lw)
        d.ellipse([P(.56, .24), P(.88, .64)], fill=DIA, outline=INK, width=lw); d.ellipse([P(.61, .3), P(.83, .58)], fill=BLUE, outline=GD, width=lw)
        d.line([P(.66, .36), P(.78, .52)], fill=RD, width=lw * 2); d.line([P(.78, .36), P(.66, .52)], fill=RD, width=lw * 2)
        d.text(P(.5, .8), "394 PIETRE", font=f(.07), fill=GD, anchor="mm")
        lab = "STELLA E DISTINTIVO · SCHEMA"
    elif name == "collar81":
        for j in range(11):
            a = math.pi * (0.1 + 0.8 * j / 10)
            x, y = .5 + .34 * math.cos(a), .3 + .4 * math.sin(a)
            d.ellipse([P(x - .04, y - .04), P(x + .04, y + .04)], fill=GD, outline=INK)
        lab = "I 5 COLLARI DEI CAVALIERI"
    elif name == "safe81":
        _safe(d, P, lw, .24, .2, .76, .8); lab = "LA CASSAFORTE · SCHEMA"
    elif name == "safeopen81":
        _safe(d, P, lw, .24, .2, .76, .8, open_=True)
        for (x, y) in [(.36, .5), (.56, .62)]: d.rectangle([P(x, y), P(x + .12, y + .08)], fill=(90, 30, 40, 255), outline=GD, width=lw)
        lab = "ASTUCCI VUOTI"
    elif name == "nofit81":            # la cassaforte non passa dalla porta della camera blindata
        d.rectangle([P(.08, .16), P(.42, .82)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.16, .36), P(.34, .82)], fill=(60, 60, 64, 255), outline=INK, width=lw)
        _safe(d, P, lw, .5, .3, .92, .82)
        d.line([P(.34, .3), P(.5, .3)], fill=RD, width=lw * 2); d.text(P(.42, .24), "X", font=f(.08), fill=RD, anchor="mm")
        lab = "TROPPO GRANDE PER LA PORTA"
    elif name == "tower81":            # la Bedford Tower: palazzina con torre dell'orologio
        d.rectangle([P(.1, .5), P(.9, .86)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.38, .22), P(.62, .5)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.36, .22), P(.5, .06), P(.64, .22)], fill=(80, 110, 100, 255), outline=INK)
        d.ellipse([P(.44, .28), P(.56, .4)], fill=WHT, outline=INK, width=lw)
        d.line([P(.5, .34), P(.5, .3)], fill=INK, width=lw); d.line([P(.5, .34), P(.53, .34)], fill=INK, width=lw)
        for x in (.16, .28, .68, .8): d.rectangle([P(x, .58), P(x + .07, .7)], fill=(70, 80, 100, 255))
        d.rectangle([P(.45, .66), P(.55, .86)], fill=WOOD, outline=INK)
        lab = "LA BEDFORD TOWER · SCHEMA"
    elif name == "castle81":
        d.rectangle([P(.1, .42), P(.9, .84)], fill=STONE, outline=INK, width=lw)
        for x in (.1, .74):
            d.rectangle([P(x, .24), P(x + .16, .84)], fill=STONE, outline=INK, width=lw)
            for j in range(3): d.rectangle([P(x + j * .055, .2), P(x + j * .055 + .035, .24)], fill=STONE, outline=INK)
        d.rectangle([P(.44, .62), P(.56, .84)], fill=WOOD, outline=INK)
        d.line([P(.5, .42), P(.5, .14)], fill=INK, width=lw); d.polygon([P(.5, .14), P(.64, .18), P(.5, .22)], fill=EM)
        lab = "IL CASTELLO DI DUBLINO · SCHEMA"
    elif name == "keys81":
        for j in range(7):
            x = .12 + j * .11
            d.ellipse([P(x, .26), P(x + .08, .34)], outline=GD, width=lw * 2)
            d.line([P(x + .04, .34), P(x + .04, .62)], fill=GD, width=lw * 2)
            d.line([P(x + .04, .58), P(x + .07, .58)], fill=GD, width=lw * 2)
        d.text(P(.5, .76), "7 CHIAVI DELLA PORTA", font=f(.06), fill=PAP, anchor="mm")
        lab = None
    elif name == "key281":
        for j, x in enumerate((.3, .62)):
            d.ellipse([P(x - .08, .22), P(x + .08, .38)], outline=RD, width=lw * 3)
            d.line([P(x, .38), P(x, .7)], fill=RD, width=lw * 3)
            d.line([P(x, .64), P(x + .06, .64)], fill=RD, width=lw * 3); d.line([P(x, .56), P(x + .05, .56)], fill=RD, width=lw * 3)
        d.text(P(.5, .82), "2 CHIAVI DELLA CASSAFORTE", font=f(.055), fill=PAP, anchor="mm")
        lab = None
    elif name == "ribbon81":
        d.rectangle([P(.18, .5), P(.82, .78)], fill=(90, 30, 40, 255), outline=INK, width=lw)
        d.polygon([P(.3, .2), P(.5, .3), P(.7, .2), P(.62, .5), P(.38, .5)], fill=BLUE, outline=INK)
        d.line([P(.5, .3), P(.5, .5)], fill=INK, width=lw)
        lab = "IL NASTRO LASCIATO NELL'ASTUCCIO"
    elif name == "vicars81":
        _who(d, P, lw, body=NAVY, hair=(90, 70, 50, 255))
        d.ellipse([P(.46, .38), P(.54, .46)], fill=GD, outline=INK)
        lab = "VICARS · SAGOMA"
    elif name == "shack81":
        _who(d, P, lw, body=(110, 90, 70, 255), hair=(40, 34, 30, 255)); lab = "SHACKLETON · SAGOMA"
    elif name == "kane81":
        _who(d, P, lw, body=(70, 70, 76, 255), cap=(50, 50, 56, 255))
        d.ellipse([P(.6, .4), P(.74, .54)], outline=GD, width=lw * 2); d.line([P(.72, .52), P(.8, .62)], fill=GD, width=lw * 3)
        lab = "L'ISPETTORE · SAGOMA"
    elif name == "herald81":           # araldo con tabarro
        g79._fig(d, P, lw, .5, .14, 1.05, body=RD, hair=(60, 50, 40, 255))
        d.rectangle([P(.42, .36), P(.58, .56)], fill=GD, outline=INK)
        d.rectangle([P(.48, .4), P(.52, .52)], fill=RD)
        lab = "UN ARALDO · SAGOMA"
    elif name == "cleaner81":
        g79._fig(d, P, lw, .45, .14, 1.0, body=(90, 110, 90, 255), hair=(120, 100, 80, 255))
        d.polygon([P(.62, .62), P(.78, .62), P(.75, .8), P(.65, .8)], fill=STEEL, outline=INK)
        d.arc([P(.62, .54), P(.78, .7)], 180, 360, fill=INK, width=lw)
        lab = "LA DONNA DELLE PULIZIE"
    elif name == "doorkey81":          # porta d'ingresso aperta
        d.rectangle([P(.24, .12), P(.76, .86)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.34, .26), P(.66, .86)], fill=(30, 30, 34, 255))
        d.polygon([P(.34, .26), P(.5, .32), P(.5, .92), P(.34, .86)], fill=WOOD, outline=INK)
        d.ellipse([P(.45, .56), P(.49, .6)], fill=GD)
        lab = "LA PORTA TROVATA APERTA"
    elif name == "grille81":           # cancello interno della camera blindata con chiave nella serratura
        d.rectangle([P(.2, .14), P(.8, .84)], fill=(40, 40, 44, 255), outline=INK, width=lw)
        for x in range(7): d.line([P(.24 + x * .088, .16), P(.24 + x * .088, .82)], fill=STEEL, width=lw * 2)
        d.rectangle([P(.6, .44), P(.7, .54)], fill=GD, outline=INK)
        d.line([P(.65, .49), P(.82, .49)], fill=GD, width=lw * 2); d.ellipse([P(.8, .45), P(.88, .53)], outline=GD, width=lw * 2)
        lab = "LA CHIAVE LASCIATA NELLA SERRATURA"
    elif name == "expo81":             # padiglione dell'esposizione
        d.rectangle([P(.1, .5), P(.9, .84)], fill=WHT, outline=INK, width=lw)
        d.chord([P(.28, .2), P(.72, .8)], 180, 360, fill=WHT, outline=INK, width=lw)
        for x in (.18, .34, .62, .78): d.line([P(x, .1), P(x, .5)], fill=INK, width=lw); d.polygon([P(x, .1), P(x + .08, .14), P(x, .18)], fill=[RD, EM, BLUE, GD][int(x * 10) % 4])
        d.text(P(.5, .7), "1907", font=f(.08), fill=NAVY, anchor="mm")
        lab = "ESPOSIZIONE INTERNAZIONALE"
    elif name == "royal81":            # la visita reale: corona su carrozza stilizzata
        d.rectangle([P(.2, .44), P(.8, .7)], fill=(60, 30, 40, 255), outline=GD, width=lw)
        for x in (.3, .7): d.ellipse([P(x - .08, .64), P(x + .08, .8)], outline=INK, width=lw * 2)
        d.polygon([P(.36, .38), P(.4, .24), P(.46, .32), P(.5, .2), P(.54, .32), P(.6, .24), P(.64, .38)], fill=GD, outline=INK)
        lab = "LA VISITA DEL RE · 10 LUGLIO"
    elif name == "reward81":
        d.rectangle([P(.2, .12), P(.8, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .24), "RICOMPENSA", font=f(.07), fill=RD, anchor="mm")
        d.text(P(.5, .44), "£ 1.000", font=f(.12), fill=INK, anchor="mm")
        for y in (.58, .66, .74): d.line([P(.28, y), P(.72, y)], fill=(120, 110, 100, 255), width=lw)
        lab = "MAI RISCOSSA"
    elif name == "seance81":           # candela e tavolino
        d.ellipse([P(.18, .56), P(.82, .7)], fill=WOOD, outline=INK, width=lw)
        d.line([P(.5, .7), P(.5, .86)], fill=INK, width=lw * 3)
        d.rectangle([P(.46, .36), P(.54, .58)], fill=WHT, outline=INK)
        d.polygon([P(.5, .2), P(.46, .34), P(.54, .34)], fill=GD)
        lab = "UNA SEDUTA SPIRITICA"
    elif name == "shovel81":
        d.line([P(.3, .16), P(.6, .62)], fill=WOOD, width=lw * 4)
        d.polygon([P(.54, .58), P(.72, .56), P(.78, .8), P(.62, .84)], fill=STEEL, outline=INK)
        d.line([P(.1, .86), P(.9, .86)], fill=(100, 80, 60, 255), width=lw * 3)
        lab = "SCAVI: NIENTE"
    elif name == "commission81":       # tavolo della commissione
        d.rectangle([P(.1, .5), P(.9, .58)], fill=WOOD, outline=INK, width=lw)
        for x in (.22, .5, .78):
            g79._fig(d, P, lw, x, .18, .5, body=(50, 50, 60, 255), hair=(180, 180, 180, 255))
        d.line([P(.14, .58), P(.14, .8)], fill=INK, width=lw * 2); d.line([P(.86, .58), P(.86, .8)], fill=INK, width=lw * 2)
        lab = "LA COMMISSIONE · 1908"
    elif name == "empty81":            # sedia vuota: Vicars esce
        d.rectangle([P(.34, .46), P(.66, .52)], fill=WOOD, outline=INK)
        d.rectangle([P(.34, .2), P(.4, .46)], fill=WOOD, outline=INK)
        for x in (.35, .62): d.line([P(x, .52), P(x, .82)], fill=INK, width=lw * 2)
        lab = "LA SEDIA VUOTA"
    elif name == "letter81":
        d.rectangle([P(.16, .26), P(.84, .76)], fill=PAP, outline=INK, width=lw)
        d.line([P(.16, .26), P(.5, .54), P(.84, .26)], fill=INK, width=lw)
        d.ellipse([P(.44, .5), P(.56, .62)], fill=RD)
        lab = "LA LETTERA DI LICENZIAMENTO"
    elif name == "book81":
        d.rectangle([P(.2, .14), P(.8, .82)], fill=(40, 60, 90, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .14), P(.27, .82)], fill=(30, 40, 60, 255))
        d.text(P(.54, .4), "1908", font=f(.1), fill=GD, anchor="mm"); d.text(P(.54, .56), "RACCONTO", font=f(.05), fill=GD, anchor="mm")
        lab = "UN RACCONTO ISPIRATO AL CASO"
    elif name == "parl81":             # aula del parlamento stilizzata
        for r in range(3):
            d.arc([P(.12 + r * .07, .3 + r * .07), P(.88 - r * .07, 1.0 - r * .07)], 180, 360, fill=EM, width=lw * 5)
        d.rectangle([P(.44, .7), P(.56, .82)], fill=WOOD, outline=INK)
        lab = "LA CAMERA DEI COMUNI"
    elif name == "news81":
        d.rectangle([P(.14, .14), P(.86, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .24), "IL QUOTIDIANO", font=f(.06), fill=INK, anchor="mm")
        d.line([P(.18, .3), P(.82, .3)], fill=INK, width=lw)
        d.text(P(.5, .42), "GIOIELLI", font=f(.08), fill=RD, anchor="mm"); d.text(P(.5, .52), "SPARITI", font=f(.08), fill=RD, anchor="mm")
        for y in (.62, .68, .74): d.line([P(.2, y), P(.8, y)], fill=(120, 110, 100, 255), width=lw)
        lab = "LE PRIME PAGINE · RICOSTRUZIONE"
    elif name == "court81":
        d.rectangle([P(.14, .36), P(.86, .84)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.1, .36), P(.5, .14), P(.9, .36)], fill=STONE, outline=INK)
        for x in (.22, .38, .54, .7): d.rectangle([P(x, .42), P(x + .06, .8)], fill=WHT, outline=INK)
        lab = "IL TRIBUNALE DI LONDRA"
    elif name == "jeweller81":
        d.rectangle([P(.12, .26), P(.88, .84)], fill=(60, 50, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .16), P(.88, .3)], fill=NAVY, outline=INK, width=lw)
        d.text(P(.5, .23), "GIOIELLIERE", font=f(.055), fill=WHT, anchor="mm")
        d.rectangle([P(.2, .4), P(.6, .7)], fill=(90, 120, 150, 255), outline=INK, width=lw)
        for x in (.28, .4, .5): d.ellipse([P(x, .5), P(x + .06, .56)], fill=DIA, outline=INK)
        lab = "UN GIOIELLIERE DI DUBLINO"
    elif name == "folder81":
        d.rectangle([P(.14, .2), P(.86, .8)], fill=(196, 160, 104, 255), outline=INK, width=lw)
        d.text(P(.5, .4), "1927", font=f(.12), fill=INK, anchor="mm"); d.text(P(.5, .58), "APPUNTO RISERVATO", font=f(.05), fill=RD, anchor="mm")
        lab = "ARCHIVI NAZIONALI · SCHEMA"
    elif name == "box81":              # cofanetto di mogano con rinforzi d'ottone
        d.rectangle([P(.14, .4), P(.86, .76)], fill=(110, 50, 30, 255), outline=INK, width=lw)
        d.rectangle([P(.14, .3), P(.86, .42)], fill=(130, 60, 36, 255), outline=INK, width=lw)
        for x in (.14, .8): d.rectangle([P(x, .3), P(x + .06, .76)], fill=GD, outline=INK)
        d.rectangle([P(.46, .42), P(.54, .52)], fill=GD, outline=INK)
        lab = "IL COFANETTO DI MOGANO · SCHEMA"
    elif name == "report81":
        d.rectangle([P(.14, .2), P(.86, .8)], fill=(196, 160, 104, 255), outline=INK, width=lw)
        d.text(P(.5, .4), "1907", font=f(.12), fill=INK, anchor="mm"); d.text(P(.5, .58), "RAPPORTO · SCOTLAND YARD", font=f(.045), fill=RD, anchor="mm")
        lab = "IL RAPPORTO DI KANE · SCHEMA"
    elif name == "question81":
        d.text(P(.5, .46), "?", font=f(.6), fill=GD, anchor="mm"); lab = None
    elif name == "pound81":
        for j, (x, y) in enumerate([(.14, .52), (.42, .52), (.28, .36), (.56, .36)]):
            d.rectangle([P(x, y), P(x + .3, y + .14)], fill=(230, 226, 214, 255), outline=INK, width=lw)
            d.text(P(x + .15, y + .07), "£", font=f(.07), fill=INK, anchor="mm")
        lab = "STERLINE · SCHEMA"
    elif name == "ship81":
        d.polygon([P(.08, .6), P(.92, .6), P(.82, .76), P(.16, .76)], fill=(40, 40, 46, 255), outline=INK)
        d.rectangle([P(.3, .46), P(.64, .6)], fill=WHT, outline=INK, width=lw)
        d.rectangle([P(.4, .3), P(.48, .46)], fill=RD, outline=INK)
        for j in range(3): d.arc([P(.06 + j * .3, .76), P(.36 + j * .3, .86)], 0, 180, fill=(70, 120, 180, 255), width=lw)
        lab = "IL MARE D'IRLANDA"
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c81[k] = out
    return out

_prev_icon_81 = fx.icon
def _icon_81(name, size, color=None):
    if isinstance(name, str):
        m = spic81(name, size)
        if m is not None: return m
    return _prev_icon_81(name, size, color)
fx.icon = _icon_81
for _m in (g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_81
    except Exception: pass

def cover_folder81(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 81, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 081", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "I GIOIELLI\nDEL CASTELLO", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "DUBLINO · LUGLIO 1907", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

# ---------------- SCENOGRAFIA PRINCIPALE: la pianta dell'Ufficio delle armi nella Bedford Tower, che si riempie
PSTEPS = [
    ("LA BEDFORD TOWER · PIANO TERRA · SCHEMA", ""),
    ("1903 · LA CASSAFORTE NON ENTRA", "resta in biblioteca"),
    ("LE CHIAVI", "7 porta · 4 camera blindata · 2 cassaforte"),
    ("11 GIUGNO 1907 · ULTIMA VOLTA VISTI", "mostrati a un visitatore"),
    ("28 GIUGNO · SPARISCE UNA CHIAVE", "la chiave della porta d'ingresso"),
    ("3 LUGLIO · PORTA D'INGRESSO APERTA", "alle 7 del mattino"),
    ("6 LUGLIO · CAMERA BLINDATA APERTA", "chiave nel cancello interno"),
    ("6 LUGLIO · CASSAFORTE VUOTA", "astucci vuoti, nastro lasciato"),
]
_plan = {}
def plan81_img(n):
    if n in _plan: return _plan[n]
    tit, note = PSTEPS[n]
    W_, H_ = 1500, 820
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fs = font(COURR, 22); fl = font(OSW, 30, 700); fb = font(OSW, 34, 700)
    d.text((50, 46), tit, font=fb, fill=GD, anchor="lm")
    if note: d.text((50, 92), note, font=fs, fill=(200, 190, 170, 255), anchor="lm")
    wall = (200, 190, 170, 255)
    # perimetro
    d.rectangle([120, 150, 1380, 720], outline=wall, width=6)
    # stanze: ingresso (sx), biblioteca (centro), camera blindata (dx), uffici (alto)
    d.line([(520, 150), (520, 720)], fill=wall, width=5); d.line([(1000, 150), (1000, 720)], fill=wall, width=5)
    d.line([(120, 430), (520, 430)], fill=wall, width=5)
    # porte (vuoti nel muro)
    d.rectangle([110, 560, 130, 650], fill=(30, 34, 40, 255))      # porta d'ingresso
    d.rectangle([515, 560, 525, 640], fill=(30, 34, 40, 255))      # ingresso -> biblioteca
    d.rectangle([995, 600, 1005, 650], fill=(30, 34, 40, 255))     # porta stretta camera blindata
    d.text((320, 300), "UFFICI", font=fl, fill=(160, 150, 130, 255), anchor="mm")
    d.text((320, 690), "INGRESSO", font=fl, fill=(160, 150, 130, 255), anchor="mm")
    d.text((760, 190), "BIBLIOTECA", font=fl, fill=(160, 150, 130, 255), anchor="mm")
    d.text((1190, 190), "CAMERA BLINDATA", font=fl, fill=(160, 150, 130, 255), anchor="mm")
    # cassaforte in biblioteca
    sc = (200, 60, 50, 255) if n >= 7 else (150, 156, 166, 255)
    d.rectangle([700, 380, 820, 500], fill=sc, outline=INK, width=3)
    d.text((760, 440), "CASSAFORTE", font=font(OSW, 20, 700), fill=INK, anchor="mm")
    if n >= 1:
        d.line([(830, 440), (990, 620)], fill=RD, width=4); d.text((910, 500), "NON PASSA", font=font(OSW, 24, 700), fill=RD, anchor="mm")
        d.rectangle([1080, 380, 1300, 560], outline=(120, 120, 126, 255), width=3)
        d.text((1190, 470), "VUOTA", font=font(OSW, 26, 700), fill=(120, 120, 126, 255), anchor="mm")
    if n >= 2:
        d.text((60, 605), "7", font=font(OSW, 40, 700), fill=GD, anchor="mm")
        d.text((1040, 625), "4", font=font(OSW, 40, 700), fill=GD, anchor="mm")
        d.text((760, 540), "2 CHIAVI · ENTRAMBE A VICARS", font=font(OSW, 24, 700), fill=GD, anchor="mm")
    if n >= 3:
        d.text((760, 330), "11/6: CI SONO", font=font(OSW, 26, 700), fill=(120, 200, 120, 255), anchor="mm")
    if n >= 4:
        d.ellipse([40, 520, 80, 560], outline=RD, width=4); d.text((60, 500), "28/6", font=fs, fill=RD, anchor="mm")
    if n >= 5:
        d.polygon([(130, 560), (190, 540), (190, 670), (130, 650)], fill=(200, 60, 50, 160)); d.text((250, 610), "3/7 APERTA", font=font(OSW, 24, 700), fill=RD, anchor="lm")
    if n >= 6:
        d.rectangle([1005, 600, 1060, 650], fill=(200, 60, 50, 160)); d.text((1190, 620), "6/7 APERTA", font=font(OSW, 24, 700), fill=RD, anchor="mm")
    if n >= 7:
        st = stamp_img("VUOTA", size=120, rot=-12); im.alpha_composite(st, (760 - st.width // 2, 630 - st.height // 2))
    d.text((W_ - 20, H_ - 20), "schema semplificato · non in scala · disposizione indicativa", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    _plan[n] = im
    return im
