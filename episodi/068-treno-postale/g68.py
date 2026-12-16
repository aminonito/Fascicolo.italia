# Elementi grafici del caso 068 (la grande rapina al treno postale Glasgow-Londra, 8 agosto 1963).
# Tutto disegnato da codice: persone, luoghi, veicoli e oggetti sono SCHEMI stilizzati. Nessuna foto, nessun marchio.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "067-van-meegeren"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g67 import *
import g67, fx, fi

WPL.update({"Glasgow": (-4.25, 55.86), "Londra": (-0.13, 51.51), "Euston": (-0.13, 51.53), "Crewe": (-2.44, 53.10), "Carlisle": (-2.93, 54.89),
            "Leighton Buzzard": (-0.66, 51.92), "Sears Crossing": (-0.68, 51.88), "Bridego Bridge": (-0.69, 51.87), "Cheddington": (-0.66, 51.85),
            "Leatherslade Farm": (-1.07, 51.79), "Oakley": (-1.08, 51.78), "Brill": (-1.05, 51.82), "Aylesbury": (-0.81, 51.82),
            "Bournemouth": (-1.88, 50.72), "Dorking": (-0.33, 51.23), "Birmingham": (-1.89, 52.48), "Wandsworth": (-0.19, 51.45),
            "Parigi": (2.35, 48.86), "Bruxelles": (4.35, 50.85), "Adelaide": (138.6, -34.93), "Melbourne": (144.96, -37.81), "Rio de Janeiro": (-43.2, -22.9),
            "Città del Messico": (-99.13, 19.43), "Montréal": (-73.57, 45.50), "Torquay": (-3.53, 50.46), "Barbados": (-59.6, 13.1), "Edimburgo": (-3.19, 55.95)})

_c68 = {}
INK8 = (24, 22, 20, 255); RED8 = (200, 50, 40, 255); GRN8 = (60, 170, 80, 255); GOLD8 = (214, 176, 80, 255); PAP8 = (236, 226, 200, 255)
GREY8 = (120, 120, 126, 255); DARK8 = (52, 48, 44, 255); MAR8 = (110, 36, 40, 255); OLIVE8 = (96, 110, 70, 255); BLUE8 = (60, 90, 150, 255)

def spic68(name, size):
    k = (name, size)
    if k in _c68: return _c68[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 80)
    if name in ("signal", "signal_red", "signal_green"):     # semaforo ferroviario stilizzato
        d.rectangle([P(.47, .35), P(.53, .95)], fill=GREY8, outline=INK8, width=lw)
        d.rounded_rectangle([P(.34, .06), P(.66, .52)], S // 20, fill=DARK8, outline=INK8, width=lw)
        on_r = name != "signal_green"; on_g = name == "signal_green"
        d.ellipse([P(.41, .12), P(.59, .28)], fill=(RED8 if on_r else (70, 30, 30, 255)), outline=INK8, width=lw)
        d.ellipse([P(.41, .31), P(.59, .47)], fill=(GRN8 if on_g else (30, 60, 36, 255)), outline=INK8, width=lw)
        if on_r: d.ellipse([P(.36, .07), P(.64, .33)], outline=(255, 120, 100, 120), width=lw * 2)
    elif name == "mailbag":                                # sacco postale
        d.polygon([P(.3, .2), P(.7, .2), P(.82, .88), P(.18, .88)], fill=(180, 170, 140, 255), outline=INK8)
        d.rectangle([P(.28, .14), P(.72, .24)], fill=(140, 120, 90, 255), outline=INK8, width=lw)
        d.text(P(.5, .58), "POSTA", font=font(OSW, int(S * .12), 700), fill=INK8, anchor="mm")
    elif name == "sacks":                                  # mucchio di sacchi
        for j, (x, y) in enumerate([(.28, .62), (.5, .58), (.72, .62), (.39, .36), (.61, .36)]):
            d.polygon([P(x - .12, y - .14), P(x + .12, y - .14), P(x + .15, y + .2), P(x - .15, y + .2)], fill=(185 - 8 * j, 172 - 6 * j, 140, 255), outline=INK8)
    elif name in ("boardgame", "boardgame_fp"):           # gioco da tavolo generico (nessun marchio)
        d.rectangle([P(.1, .14), P(.9, .86)], fill=(214, 228, 200, 255), outline=INK8, width=lw * 2)
        cols = [RED8, BLUE8, GOLD8, GRN8, (160, 80, 160, 255), (230, 140, 40, 255)]
        for j in range(8):
            for (x0, y0) in [(.1 + .1 * j, .14), (.1 + .1 * j, .79), (.1, .14 + .081 * j), (.83, .14 + .081 * j)]:
                d.rectangle([P(x0, y0), P(x0 + .07, y0 + .07)], fill=cols[j % 6], outline=INK8)
        d.rectangle([P(.3, .36), P(.52, .48)], fill=(120, 170, 110, 255), outline=INK8)   # banconote sul tavolo
        d.rectangle([P(.36, .5), P(.58, .62)], fill=(150, 110, 170, 255), outline=INK8)
        d.rounded_rectangle([P(.6, .52), P(.7, .62)], S // 60, fill=PAP8, outline=INK8, width=lw)
        d.ellipse([P(.635, .555), P(.665, .585)], fill=INK8)
        if name == "boardgame_fp":
            place(im, fingerprint_img(int(S * .3), seed=8, color=(160, 40, 30)), (S * .72, S * .3), "mm")
    elif name in ("ketchup", "ketchup_fp"):                # bottiglia di salsa
        d.rounded_rectangle([P(.34, .32), P(.66, .92)], S // 14, fill=RED8, outline=INK8, width=lw)
        d.rectangle([P(.43, .12), P(.57, .34)], fill=RED8, outline=INK8, width=lw)
        d.rectangle([P(.41, .06), P(.59, .14)], fill=PAP8, outline=INK8, width=lw)
        d.rectangle([P(.37, .52), P(.63, .7)], fill=PAP8, outline=INK8)
        d.text(P(.5, .61), "SALSA", font=font(OSW, int(S * .07), 700), fill=INK8, anchor="mm")
        if name == "ketchup_fp":
            place(im, fingerprint_img(int(S * .28), seed=3, color=(30, 30, 30)), (S * .72, S * .42), "mm")
    elif name in ("jeep", "jeep2"):                         # fuoristrada generico
        c = OLIVE8 if name == "jeep" else (90, 100, 110, 255)
        d.rectangle([P(.1, .42), P(.9, .7)], fill=c, outline=INK8, width=lw)
        d.polygon([P(.3, .42), P(.36, .24), P(.7, .24), P(.74, .42)], fill=c, outline=INK8)
        d.rectangle([P(.4, .28), P(.52, .4)], fill=(170, 200, 210, 255)); d.rectangle([P(.56, .28), P(.68, .4)], fill=(170, 200, 210, 255))
        for x in (.27, .73):
            d.ellipse([P(x - .1, .6), P(x + .1, .8)], fill=INK8); d.ellipse([P(x - .04, .66), P(x + .04, .74)], fill=GREY8)
    elif name in ("loco", "loco_hvp"):                     # locomotiva diesel + carrozza (schema)
        d.rectangle([P(.04, .78), P(.96, .8)], fill=GREY8)
        d.rounded_rectangle([P(.05, .38), P(.5, .72)], S // 30, fill=(46, 92, 70, 255), outline=INK8, width=lw)
        d.rectangle([P(.1, .44), P(.2, .54)], fill=(180, 210, 220, 255), outline=INK8)
        d.rectangle([P(.52, .4), P(.95, .72)], fill=MAR8, outline=INK8, width=lw)
        for x in (.56, .66, .76, .86): d.rectangle([P(x, .46), P(x + .06, .54)], fill=(230, 210, 160, 255))
        if name == "loco_hvp":
            d.rectangle([P(.6, .58), P(.88, .68)], fill=GOLD8); d.text(P(.74, .63), "VALORI", font=font(OSW, int(S * .06), 700), fill=INK8, anchor="mm")
        for x in (.12, .22, .34, .44, .6, .88):
            d.ellipse([P(x - .04, .7), P(x + .04, .78)], fill=INK8)
    elif name == "bridge":                                 # ponte ferroviario con lenzuolo bianco (schema)
        d.rectangle([P(.05, .5), P(.95, .58)], fill=(150, 130, 110, 255), outline=INK8, width=lw)
        for x in (.15, .85): d.rectangle([P(x - .05, .58), P(x + .05, .9)], fill=(140, 120, 100, 255), outline=INK8)
        d.rectangle([P(.05, .46), P(.95, .5)], fill=GREY8)
        d.line([P(.6, .2), P(.6, .46)], fill=INK8, width=lw); d.line([P(.8, .2), P(.8, .46)], fill=INK8, width=lw)
        d.rectangle([P(.6, .22), P(.8, .34)], fill=(250, 250, 245, 255), outline=INK8)
        d.rectangle([P(.3, .78), P(.5, .9)], fill=(120, 110, 60, 255), outline=INK8)
    elif name == "chain":                                  # catena umana: sagome che si passano i sacchi
        for j in range(5):
            x = .12 + .19 * j
            d.ellipse([P(x - .04, .3), P(x + .04, .38)], fill=(30, 30, 34, 255))
            d.rectangle([P(x - .05, .39), P(x + .05, .7)], fill=(50, 60, 90, 255))
            d.polygon([P(x + .05, .45), P(x + .14, .4), P(x + .17, .52), P(x + .08, .56)], fill=(185, 172, 140, 255), outline=INK8)
    elif name == "hood":                                   # passamontagna (schema)
        d.ellipse([P(.25, .12), P(.75, .82)], fill=(30, 30, 34, 255), outline=INK8, width=lw)
        d.rectangle([P(.34, .36), P(.66, .46)], fill=(214, 180, 140, 255))
        d.ellipse([P(.38, .38), P(.46, .44)], fill=INK8); d.ellipse([P(.54, .38), P(.62, .44)], fill=INK8)
    elif name == "rope_ladder":                             # muro del carcere con scala di corda
        d.rectangle([P(.1, .2), P(.9, .9)], fill=(150, 140, 130, 255), outline=INK8, width=lw)
        for y in range(5):
            for x in range(4):
                d.rectangle([P(.1 + .2 * x + (.1 if y % 2 else 0), .2 + .14 * y), P(.3 + .2 * x + (.1 if y % 2 else 0), .34 + .14 * y)], outline=(110, 100, 92, 255))
        d.line([P(.45, .1), P(.45, .9)], fill=(190, 150, 90, 255), width=lw * 2); d.line([P(.58, .1), P(.58, .9)], fill=(190, 150, 90, 255), width=lw * 2)
        for y in range(8): d.line([P(.45, .14 + .1 * y), P(.58, .14 + .1 * y)], fill=(190, 150, 90, 255), width=lw * 2)
    elif name == "flowers":                                # banco dei fiori
        d.rectangle([P(.15, .55), P(.85, .85)], fill=(140, 100, 60, 255), outline=INK8, width=lw)
        for j in range(9):
            x = .2 + .075 * j; d.line([P(x, .55), P(x, .35)], fill=GRN8, width=lw)
            d.ellipse([P(x - .04, .27), P(x + .04, .37)], fill=[RED8, GOLD8, (230, 120, 170, 255)][j % 3], outline=INK8)
    elif name == "pound":                                  # banconote in sterline (generiche)
        for j in range(3):
            d.rectangle([P(.12 + .05 * j, .28 + .1 * j), P(.82 + .05 * j, .62 + .1 * j)], fill=[(150, 110, 170, 255), (110, 160, 110, 255), (120, 140, 190, 255)][j], outline=INK8, width=lw)
        d.text(P(.55, .63), "£", font=font(SERIF, int(S * .3), 700), fill=PAP8, anchor="mm")
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS)
    _c68[k] = out
    return out

_prev_icon_68 = fx.icon
def _icon_68(name, size, color=None):
    if isinstance(name, str):
        m = spic68(name, size)
        if m is not None: return m
    return _prev_icon_68(name, size, color)
fx.icon = _icon_68
try:
    import pon; pon.icon = _icon_68
except Exception:
    pass

def cover_folder68(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 68, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 068", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL TRENO\nSVUOTATO IN 15 MINUTI", font=font(SERIF, int(w * 0.075), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "GLASGOW · LONDRA · 8 AGOSTO 1963", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
