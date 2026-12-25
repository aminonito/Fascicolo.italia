# Elementi grafici del caso 087 (il tentato colpo al Millennium Dome, Londra, 7 novembre 2000).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessuna immagine dei diamanti veri.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "086-codice"))
from g86 import *
import g86, fx, fi

WPL.update({"Greenwich": (0.003, 51.503), "Londra": (-0.12, 51.51), "Plumstead": (0.08, 51.49), "Isle of Dogs": (-0.015, 51.495),
            "Nine Elms": (-0.135, 51.481), "Aylesford": (0.48, 51.30), "Maidstone": (0.52, 51.27), "Horsmonden": (0.43, 51.14),
            "Brenchley": (0.40, 51.15), "Whitstable": (1.03, 51.36), "Chatham": (0.53, 51.37), "Swanley": (0.17, 51.40),
            "Mbuji-Mayi": (23.6, -6.13), "Anversa": (4.40, 51.22), "Johannesburg": (28.05, -26.2), "New York": (-74.0, 40.71),
            "Tokyo": (139.7, 35.68), "Mosca": (37.62, 55.75), "Puerto Banús": (-4.95, 36.49), "Old Bailey": (-0.102, 51.515),
            "Collier Street": (0.47, 51.20), "Bermondsey": (-0.07, 51.497), "Catford": (-0.02, 51.445), "Brighton": (-0.14, 50.82)})

_c87 = {}
YEL = (236, 190, 40, 255); DOMEW = (232, 232, 226, 255); GLASS = (150, 200, 230, 200); DIA = (210, 235, 250, 255)
BLUE_D = (60, 110, 200, 255); WATER = (50, 80, 120, 255); NAVY = (40, 50, 80, 255)

def _dome(d, P, lw, cx=.5, base=.78, w=.8, night=False):
    r = w / 2
    d.chord([P(cx - r, base - r * .62), P(cx + r, base + r * .62)], 180, 360, fill=DOMEW, outline=INK, width=lw)
    for k in range(1, 8):
        a = math.pi * k / 8
        x = cx - r * math.cos(a)
        d.line([P(x, base), P(cx + (x - cx) * .3, base - r * .62 * .98)], fill=(190, 190, 186, 255), width=max(1, lw // 2))
    for k in range(12):
        a = math.pi * (k + .5) / 12
        x = cx - r * .78 * math.cos(a); top = base - r * .62 * math.sin(a) * .78 - .12
        d.line([P(x, base - r * .62 * math.sin(a) * .7), P(x, top)], fill=YEL, width=lw * 2)
    d.line([P(cx - r - .04, base), P(cx + r + .04, base)], fill=INK, width=lw)

def spic87(name, size):
    k = (name, size)
    if k in _c87: return _c87[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    lab = None
    if name in ("dome87", "dome87_night"):
        if name == "dome87_night": d.rectangle([P(0, .1), P(1, .82)], fill=NAVY)
        d.rectangle([P(0, .78), P(1, .9)], fill=WATER)
        _dome(d, P, lw)
        lab = "IL MILLENNIUM DOME · SCHEMA"
    elif name == "jcb87":
        d.rectangle([P(.2, .5), P(.62, .72)], fill=YEL, outline=INK, width=lw)
        d.rectangle([P(.42, .3), P(.6, .52)], fill=YEL, outline=INK, width=lw)
        d.rectangle([P(.45, .33), P(.57, .45)], fill=GLASS, outline=INK, width=lw)
        for x in (.28, .55):
            d.ellipse([P(x - .08, .66), P(x + .08, .82)], fill=BLK, outline=INK, width=lw)
            d.ellipse([P(x - .03, .71), P(x + .03, .77)], fill=STEEL)
        d.line([P(.62, .52), P(.8, .3)], fill=YEL, width=lw * 5); d.line([P(.8, .3), P(.9, .55)], fill=YEL, width=lw * 4)
        d.polygon([P(.84, .55), P(.96, .55), P(.92, .68), P(.86, .66)], fill=STEEL, outline=INK)
        d.rectangle([P(.04, .58), P(.2, .66)], fill=STEEL, outline=INK, width=lw)
        lab = "LA RUSPA · SCHEMA"
    elif name in ("star87", "star87_fake", "star87_blue"):
        col = DIA if name != "star87_blue" else BLUE_D
        pts = [P(.5, .12)] + [P(.5 + .26 * math.sin(a), .55 - .3 * math.cos(a)) for a in [math.pi * q / 10 for q in range(3, 18)]]
        d.polygon([P(.5, .12), P(.77, .5), P(.72, .72), P(.5, .84), P(.28, .72), P(.23, .5)], fill=col, outline=INK, width=lw)
        for (a, b) in [((.5, .12), (.5, .84)), ((.23, .5), (.77, .5)), ((.36, .3), (.5, .5)), ((.64, .3), (.5, .5)), ((.28, .72), (.5, .5)), ((.72, .72), (.5, .5))]:
            d.line([P(*a), P(*b)], fill=(120, 160, 190, 255), width=lw)
        for (x, y) in [(.3, .25), (.72, .22), (.8, .62)]:
            d.line([P(x - .04, y), P(x + .04, y)], fill=WHT, width=lw); d.line([P(x, y - .04), P(x, y + .04)], fill=WHT, width=lw)
        if name == "star87_fake":
            d.rounded_rectangle([P(.2, .4), P(.8, .56)], radius=8, fill=RD, outline=INK, width=lw)
            d.text(P(.5, .48), "COPIA", font=f(.11), fill=WHT, anchor="mm"); lab = "UNA COPIA DI CRISTALLO"
        elif name == "star87_blue": lab = "I DIAMANTI BLU · SCHEMA"
        else: lab = "LA MILLENNIUM STAR · SCHEMA"
    elif name in ("vault87", "vault87_fake", "vault87_broken"):
        d.rectangle([P(.06, .1), P(.94, .86)], fill=(40, 44, 52, 255), outline=INK, width=lw)
        d.rectangle([P(.06, .72), P(.94, .86)], fill=(70, 66, 60, 255))
        d.rectangle([P(.3, .48), P(.7, .72)], fill=(60, 60, 66, 255), outline=INK, width=lw)
        d.rectangle([P(.32, .2), P(.68, .5)], fill=(120, 170, 210, 90), outline=(180, 220, 240, 255), width=lw)
        dd = .5
        d.polygon([P(dd, .26), P(dd + .07, .36), P(dd + .05, .43), P(dd, .46), P(dd - .05, .43), P(dd - .07, .36)], fill=DIA, outline=INK)
        if name == "vault87_fake":
            d.text(P(.5, .58), "COPIA", font=f(.07), fill=RD, anchor="mm")
        if name == "vault87_broken":
            for q in range(9):
                a = q * .7
                d.line([P(.45, .32), P(.45 + .2 * math.cos(a), .32 + .16 * math.sin(a))], fill=WHT, width=lw)
            d.ellipse([P(.42, .29), P(.48, .35)], fill=INK)
        lab = "LA TECA NEL CAVEAU · SCHEMA"
    elif name == "speed87":
        d.rectangle([P(0, .6), P(1, .9)], fill=WATER)
        d.polygon([P(.12, .5), P(.86, .5), P(.74, .64), P(.2, .64)], fill=WHT, outline=INK, width=lw)
        d.polygon([P(.4, .5), P(.52, .38), P(.64, .5)], fill=GLASS, outline=INK)
        d.rectangle([P(.1, .46), P(.16, .62)], fill=BLK, outline=INK)
        for q in range(4): d.arc([P(.0 + q * .05, .6), P(.14 + q * .05, .7)], 180, 360, fill=WHT, width=lw)
        lab = "IL MOTOSCAFO · SCHEMA"
    elif name == "tide87":
        d.rectangle([P(.06, .14), P(.94, .82)], fill=PAP, outline=INK, width=lw)
        pts = [P(.1 + q * .008, .5 - .22 * math.sin(q * .08)) for q in range(101)]
        d.line(pts, fill=BLU, width=lw * 2)
        for x in (.1 + 20 * .008, .1 + 98 * .008):
            d.ellipse([P(x - .025, .26), P(x + .025, .31)], fill=RD)
        d.text(P(.5, .76), "ALTA MAREA = GIORNO A RISCHIO", font=f(.045), fill=INK, anchor="mm")
        lab = "LE MAREE DEL TAMIGI · SCHEMA"
    elif name == "smoke87":
        for q in range(14):
            x = .2 + (q * 37 % 60) / 100; y = .3 + (q * 53 % 45) / 100; r = .1 + (q % 3) * .04
            d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(90, 120, 190, 150))
        d.ellipse([P(.44, .72), P(.56, .84)], fill=STEEL, outline=INK, width=lw)
        lab = "FUMOGENI BLU"
    elif name == "mask87":
        d.ellipse([P(.25, .15), P(.75, .75)], fill=(60, 64, 60, 255), outline=INK, width=lw)
        for x in (.38, .62):
            d.ellipse([P(x - .08, .3), P(x + .08, .46)], fill=GLASS, outline=INK, width=lw)
        d.ellipse([P(.42, .52), P(.58, .7)], fill=STEEL, outline=INK, width=lw)
        d.rectangle([P(.46, .7), P(.54, .86)], fill=BLK)
        lab = "MASCHERE ANTIGAS"
    elif name == "inch87":
        d.rectangle([P(.08, .42), P(.92, .58)], fill=YEL, outline=INK, width=lw)
        for q in range(13):
            x = .1 + q * .0667
            d.line([P(x, .42), P(x, .5 if q % 3 else .55)], fill=INK, width=lw)
        d.text(P(.5, .3), "30 cm", font=f(.12), fill=WHT, anchor="mm")
        d.text(P(.5, .7), "12 POLLICI", font=f(.07), fill=GD, anchor="mm")
    elif name == "sleep87":
        d.rectangle([P(.1, .62), P(.9, .86)], fill=(110, 70, 40, 255), outline=INK, width=lw)
        d.ellipse([P(.38, .26), P(.62, .5)], fill=SKIN, outline=INK, width=lw)
        d.rectangle([P(.34, .2), P(.66, .3)], fill=WHT, outline=INK)
        d.polygon([P(.3, .5), P(.7, .5), P(.76, .64), P(.24, .64)], fill=RD, outline=INK)
        for q, (x, y) in enumerate([(.7, .24), (.78, .14), (.86, .05)]):
            d.text(P(x, y), "z", font=f(.07 + q * .02), fill=WHT, anchor="mm")
        lab = "IL GIUDICE SI ADDORMENTA"
    else:
        return None
    if lab: d.text(P(.5, .96), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c87[k] = out
    return out

_prev_icon_87 = fx.icon
def _icon_87(name, size, color=None):
    if isinstance(name, str):
        m = spic87(name, size)
        if m is not None: return m
    return _prev_icon_87(name, size, color)
fx.icon = _icon_87
import g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68
for _m in (g86, g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_87
    except Exception: pass
