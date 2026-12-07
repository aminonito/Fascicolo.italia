# Elementi grafici del caso 051 (l'attacco alla Banca d'Italia del 1979: Paolo Baffi e Mario Sarcinelli).
# Tutto disegnato da codice: persone, luoghi e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "050-nemi"))
from g50 import *
import g50, fx

WPL.update({"Broni": (9.26, 45.06), "Roma": (12.50, 41.90), "Milano": (9.19, 45.46), "Basilea": (7.59, 47.56),
            "Cagliari": (9.11, 39.22), "Porto Torres": (8.40, 40.84), "Pavia": (9.16, 45.19), "Piacenza": (9.69, 45.05)})
_c51 = {}

def spic51(name, size):
    k = (name, size)
    if k in _c51: return _c51[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255)
    if name == "insprep":                     # rapporto di ispezione chiuso (schema)
        d.rectangle([P(.2, .1), P(.8, .9)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.2, .1), P(.8, .26)], fill=(150, 40, 36, 255))
        d.text(P(.5, .18), "ISPEZIONE", font=font(OSW, int(S * .075), 700), fill=(250, 240, 220, 255), anchor="mm")
        for r in range(6): d.line([P(.28, .36 + r * .08), P(.72 - (r % 2) * .1, .36 + r * .08)], fill=(120, 110, 96, 255), width=lw)
        d.ellipse([P(.56, .7), P(.74, .86)], outline=(150, 40, 36, 255), width=lw)
    elif name == "insprep_arrow":            # rapporto che non arriva al tribunale (schema)
        d.rectangle([P(.04, .3), P(.34, .72)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.04, .3), P(.34, .4)], fill=(150, 40, 36, 255))
        d.line([P(.38, .51), P(.62, .51)], fill=(200, 60, 50, 255), width=lw * 2)
        d.polygon([P(.62, .45), P(.7, .51), P(.62, .57)], fill=(200, 60, 50, 255))
        d.polygon([P(.72, .4), P(.85, .3), P(.98, .4)], fill=(170, 160, 140, 255), outline=INK)
        d.rectangle([P(.74, .4), P(.96, .72)], fill=(200, 192, 170, 255), outline=INK, width=lw)
        for c in range(4): d.rectangle([P(.77 + c * .05, .44), P(.79 + c * .05, .68)], fill=(150, 140, 120, 255))
        d.text(P(.5, .82), "?", font=font(OSW, int(S * .16), 700), fill=(230, 190, 60, 255), anchor="mm")
    elif name == "cbank":                     # palazzo della banca centrale (schema generico)
        d.rectangle([P(.08, .4), P(.92, .86)], fill=(214, 204, 182, 255), outline=INK, width=lw)
        d.polygon([P(.04, .4), P(.5, .14), P(.96, .4)], fill=(190, 178, 152, 255), outline=INK)
        for c in range(6): d.rectangle([P(.14 + c * .13, .46), P(.2 + c * .13, .8)], fill=(170, 158, 134, 255))
        d.rectangle([P(.04, .86), P(.96, .92)], fill=(150, 140, 120, 255))
        d.ellipse([P(.44, .24), P(.56, .36)], fill=(230, 190, 60, 255))
    elif name == "economists":                # firme di un appello (schema)
        d.rectangle([P(.18, .08), P(.82, .92)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "APPELLO", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
        import random; rnd = random.Random(5)
        for r in range(9):
            y = .3 + r * .065; x = .26
            pts = [P(x + j * .05, y + rnd.uniform(-.015, .015)) for j in range(9)]
            d.line(pts, fill=(40, 60, 130, 255), width=lw)
    elif name == "dial_lira":                 # termometro dell'inflazione (schema)
        d.rectangle([P(.42, .08), P(.58, .74)], fill=(240, 236, 226, 255), outline=INK, width=lw)
        d.ellipse([P(.34, .68), P(.66, .94)], fill=(200, 60, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.46, .3), P(.54, .76)], fill=(200, 60, 50, 255))
        for r in range(6): d.line([P(.58, .14 + r * .1), P(.66, .14 + r * .1)], fill=INK, width=lw)
        d.text(P(.78, .22), "%", font=font(OSW, int(S * .18), 700), fill=(230, 190, 60, 255), anchor="mm")
    elif name == "chemplant":                 # impianto chimico (schema generico)
        d.rectangle([P(.05, .55), P(.95, .88)], fill=(150, 150, 156, 255), outline=INK, width=lw)
        for x in (.15, .35): d.rectangle([P(x, .2), P(x + .08, .55)], fill=(120, 120, 128, 255), outline=INK, width=lw)
        for x in (.55, .78): d.ellipse([P(x - .1, .3), P(x + .1, .55)], fill=(190, 190, 196, 255), outline=INK, width=lw)
        d.ellipse([P(.12, .06), P(.26, .18)], fill=(200, 200, 205, 160))
        d.rectangle([P(.1, .66), P(.9, .7)], fill=(90, 90, 96, 255))
    elif name == "badge_v":                   # cartellino "vigilanza" (schema)
        d.rounded_rectangle([P(.15, .25), P(.85, .75)], radius=S // 20, fill=(240, 232, 210, 255), outline=INK, width=lw)
        d.rectangle([P(.15, .25), P(.85, .38)], fill=(40, 70, 130, 255))
        d.text(P(.5, .315), "VIGILANZA", font=font(OSW, int(S * .075), 700), fill=(250, 245, 230, 255), anchor="mm")
        d.ellipse([P(.22, .45), P(.4, .66)], fill=(170, 160, 140, 255))
        for r in range(3): d.line([P(.46, .48 + r * .07), P(.78, .48 + r * .07)], fill=(120, 110, 96, 255), width=lw)
    elif name in ("person51", "person51b"):      # sagoma generica di una persona (non un ritratto)
        body = (90, 90, 96, 255) if name == "person51" else (50, 56, 72, 255)
        d.ellipse([P(.38, .1), P(.62, .36)], fill=(200, 176, 150, 255))
        d.rounded_rectangle([P(.24, .4), P(.76, .92)], radius=S // 10, fill=body)
        if name == "person51b":
            d.polygon([P(.44, .4), P(.5, .62), P(.56, .4)], fill=(236, 230, 220, 255))
            d.polygon([P(.48, .42), P(.52, .42), P(.53, .6), P(.5, .66), P(.47, .6)], fill=(150, 40, 36, 255))
    elif name == "chalk51":                   # lavagna d'università con formule generiche
        d.rectangle([P(.08, .12), P(.92, .72)], fill=(40, 80, 60, 255), outline=(120, 84, 50, 255), width=lw * 2)
        for r, w_ in enumerate((.6, .45, .55)): d.line([P(.18, .26 + r * .14), P(.18 + w_, .26 + r * .14)], fill=(230, 230, 220, 255), width=lw)
        d.line([P(.3, .72), P(.2, .92)], fill=(120, 84, 50, 255), width=lw * 2); d.line([P(.7, .72), P(.8, .92)], fill=(120, 84, 50, 255), width=lw * 2)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c51[k] = m
    return m

_prev_icon_51 = fx.icon
def _icon_51(name, size, color=None):
    if isinstance(name, str):
        m = spic51(name, size)
        if m is not None: return m
    return _prev_icon_51(name, size, color)
fx.icon = _icon_51
import pon
pon.icon = _icon_51

def cover_folder51(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 51, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 051", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "L'ATTACCO\nALLA BANCA\nD'ITALIA", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "24.3.1979 · 11.6.1981", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
