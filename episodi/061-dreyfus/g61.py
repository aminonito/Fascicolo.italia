# Elementi grafici del caso 061 (l'affare Dreyfus, 1894-1906).
# Tutto disegnato da codice: persone, luoghi, documenti e oggetti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun ritratto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "060-maschera"))
from g60 import *
import g60, fx, pon, fi

WPL.update({"Parigi": (2.35, 48.86), "Mulhouse": (7.34, 47.75), "Strasburgo": (7.75, 48.58), "Berlino": (13.40, 52.52), "Roma": (12.50, 41.90),
            "Rennes": (-1.68, 48.11), "Isola del Diavolo": (-52.59, 5.29), "Cayenna": (-52.33, 4.94), "Saint-Martin-de-Ré": (-1.37, 46.20),
            "Tunisi": (10.18, 36.81), "Londra": (-0.13, 51.51), "Carpentras": (5.05, 44.06), "Bruxelles": (4.35, 50.85), "Vienna": (16.37, 48.21),
            "Verdun": (5.38, 49.16), "Metz": (6.18, 49.12), "Marsiglia": (5.37, 43.30)})

_c61 = {}
INK = (36, 30, 28, 255); PAPER = (236, 228, 208, 255); PAPER_D = (206, 196, 172, 255); BLUE = (38, 56, 110, 255); BLUE_L = (110, 150, 205, 255)
RED_ = (190, 44, 38, 255); GLD = (222, 178, 70, 255); SEA = (52, 96, 140, 255); SEA_L = (80, 128, 170, 255); SAND = (210, 186, 130, 255)
GREEN = (70, 118, 70, 255); STONE = (150, 140, 124, 255); WOOD = (120, 82, 50, 255); STEEL = (190, 196, 204, 255); SKIN = (222, 190, 160, 255)

def _lines(d, P, x0, y0, x1, y1, n, lw, col=(70, 60, 90, 255), seed=0):
    import random
    r = random.Random(seed)
    for j in range(n):
        y = y0 + (y1 - y0) * (j + .5) / n
        xe = x1 - (x1 - x0) * r.random() * .25
        d.line([P(x0, y), P(xe, y)], fill=col, width=max(1, lw // 2))

def spic61(name, size):
    k = (name, size)
    if k in _c61: return _c61[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 70)
    if name == "bordereau":                          # foglio strappato e ricomposto (schema)
        pcs = [[(.18, .1), (.52, .12), (.48, .4), (.2, .44)], [(.54, .1), (.84, .14), (.8, .42), (.5, .4)],
               [(.2, .46), (.48, .42), (.5, .66), (.16, .7)], [(.5, .42), (.8, .44), (.84, .68), (.52, .66)],
               [(.16, .72), (.5, .68), (.48, .92), (.2, .9)], [(.52, .68), (.84, .7), (.8, .92), (.5, .94)]]
        for j, pc in enumerate(pcs):
            d.polygon([P(*q) for q in pc], fill=PAPER, outline=INK)
            xs = [q[0] for q in pc]; ys = [q[1] for q in pc]
            _lines(d, P, min(xs) + .03, min(ys) + .04, max(xs) - .04, max(ys) - .04, 4, lw, seed=j)
        for x0, y0, x1, y1 in [(.5, .1, .5, .94), (.16, .44, .84, .44), (.16, .69, .84, .69)]:
            d.line([P(x0, y0), P(x1, y1)], fill=(150, 130, 100, 255), width=lw)
    elif name == "basket":                           # cestino con fogli appallottolati
        d.polygon([P(.22, .38), P(.78, .38), P(.7, .92), P(.3, .92)], fill=WOOD, outline=INK)
        for x in (.32, .42, .52, .62): d.line([P(x + .02, .4), P(x, .9)], fill=(90, 60, 36, 255), width=lw)
        for (x, y, r) in [(.36, .34, .08), (.5, .3, .09), (.62, .35, .07)]:
            d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=PAPER, outline=INK, width=lw)
        d.polygon([P(.44, .08), P(.62, .1), P(.6, .3), P(.42, .28)], fill=PAPER, outline=INK)
        d.line([P(.53, .09), P(.51, .29)], fill=(150, 130, 100, 255), width=lw)
    elif name == "island":                           # isolotto con capanna di pietra e palma (schema)
        d.rectangle([P(0, .6), P(1, 1)], fill=SEA)
        for y in (.7, .8, .9): d.line([P(.05, y), P(.3, y)], fill=SEA_L, width=lw); d.line([P(.65, y + .03), P(.95, y + .03)], fill=SEA_L, width=lw)
        d.chord([P(.08, .44), P(.92, .82)], 180, 360, fill=SAND, outline=INK, width=lw)
        d.rectangle([P(.4, .44), P(.6, .6)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.37, .45), P(.5, .36), P(.63, .45)], fill=(120, 110, 100, 255), outline=INK)
        d.rectangle([P(.47, .5), P(.53, .6)], fill=(50, 44, 40, 255))
        d.line([P(.24, .6), P(.27, .3)], fill=WOOD, width=lw * 2)
        for a_ in (200, 240, 290, 330): d.line([P(.27, .3), P(.27 + .14 * math.cos(math.radians(a_)), .3 + .1 * math.sin(math.radians(a_)) + .06)], fill=GREEN, width=lw * 2)
    elif name == "hut":                              # capanna con doppia palizzata (schema)
        d.rectangle([P(.05, .86), P(.95, .92)], fill=SAND)
        for x in [.1 + .05 * j for j in range(17)]: d.line([P(x, .5), P(x, .88)], fill=WOOD, width=lw * 2)
        d.rectangle([P(.34, .5), P(.66, .82)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.3, .52), P(.5, .36), P(.7, .52)], fill=(120, 110, 100, 255), outline=INK)
        d.rectangle([P(.46, .64), P(.54, .82)], fill=(50, 44, 40, 255))
        for x in [.1 + .05 * j for j in range(17)]: d.line([P(x, .6), P(x, .9)], fill=(140, 100, 64, 255), width=lw * 2)
    elif name == "sword_broken":                     # sciabola spezzata (simbolo della degradazione)
        d.line([P(.18, .78), P(.48, .48)], fill=STEEL, width=lw * 4)
        d.line([P(.56, .4), P(.84, .12)], fill=STEEL, width=lw * 4)
        d.line([P(.1, .72), P(.26, .88)], fill=GLD, width=lw * 4)
        d.line([P(.08, .9), P(.18, .8)], fill=(80, 60, 40, 255), width=lw * 5)
        for (x, y) in [(.5, .44), (.54, .46), (.52, .4)]: d.line([P(x - .03, y), P(x + .03, y)], fill=RED_, width=lw)
    elif name == "epaulette":                        # spalline e gradi strappati (schema)
        for s in (-1, 1):
            cx = .5 + s * .22
            d.rounded_rectangle([P(cx - .16, .3), P(cx + .16, .5)], radius=S // 20, fill=GLD, outline=INK, width=lw)
            for j in range(6): d.line([P(cx - .14 + .056 * j, .5), P(cx - .14 + .056 * j, .66 + .02 * (j % 2))], fill=GLD, width=lw * 2)
        d.line([P(.12, .24), P(.88, .76)], fill=RED_, width=lw * 3)
    elif name == "jaccuse":                          # prima pagina di giornale (ricostruzione, non originale)
        d.rectangle([P(.12, .06), P(.88, .94)], fill=PAPER, outline=INK, width=lw)
        d.text(P(.5, .14), "L'AURORE", font=font(SERIF, int(S * .09)), fill=INK, anchor="mm")
        d.line([P(.16, .21), P(.84, .21)], fill=INK, width=lw)
        d.text(P(.5, .33), "J'ACCUSE...!", font=font(OSW, int(S * .13), 700), fill=INK, anchor="mm")
        d.line([P(.16, .43), P(.84, .43)], fill=INK, width=lw)
        for c in range(3): _lines(d, P, .17 + c * .23, .47, .17 + c * .23 + .2, .9, 12, lw, col=(110, 100, 90, 255), seed=c)
    elif name == "telegram":                         # telegramma cifrato (numeri inventati)
        d.rectangle([P(.1, .2), P(.9, .82)], fill=(232, 222, 190, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .2), P(.9, .3)], fill=(180, 60, 50, 255))
        d.text(P(.5, .25), "TELEGRAMMA", font=font(OSW, int(S * .06), 700), fill=(250, 240, 230, 255), anchor="mm")
        f_ = font(COURR, int(S * .06))
        for j, row in enumerate(["913 44 7808", "527 3 98 12", "6 7228 431"]):
            d.text(P(.5, .42 + .12 * j), row, font=f_, fill=INK, anchor="mm")
    elif name == "petitbleu":                        # cartolina pneumatica blu (schema)
        d.rectangle([P(.12, .26), P(.88, .74)], fill=BLUE_L, outline=BLUE, width=lw)
        d.line([P(.12, .26), P(.5, .52), P(.88, .26)], fill=BLUE, width=lw)
        d.line([P(.12, .74), P(.4, .5)], fill=BLUE, width=lw); d.line([P(.88, .74), P(.6, .5)], fill=BLUE, width=lw)
        d.rectangle([P(.7, .32), P(.82, .42)], fill=RED_)
    elif name == "kepi":                             # képi da ufficiale (schema)
        d.polygon([P(.28, .3), P(.72, .3), P(.76, .7), P(.24, .7)], fill=(150, 30, 40, 255), outline=INK)
        d.rectangle([P(.24, .62), P(.76, .72)], fill=BLUE, outline=INK, width=lw)
        for y in (.4, .48, .56): d.line([P(.28, y), P(.72, y)], fill=GLD, width=lw)
        d.chord([P(.2, .66), P(.6, .84)], 0, 180, fill=(30, 30, 34, 255))
    elif name == "tricolor_it":
        for j, c in enumerate([(30, 140, 70, 255), (245, 245, 240, 255), (205, 40, 50, 255)]):
            d.rectangle([P(.18 + .22 * j, .24), P(.4 + .22 * j, .72)], fill=c)
        d.rectangle([P(.18, .24), P(.84, .72)], outline=INK, width=lw)
        d.line([P(.16, .2), P(.16, .94)], fill=WOOD, width=lw * 2)
    elif name == "legion":                           # croce a cinque bracci con nastro rosso (schema generico)
        d.rectangle([P(.4, .06), P(.6, .34)], fill=RED_, outline=INK, width=lw)
        cx, cy, R = .5, .6, .26
        for j in range(5):
            a_ = math.radians(-90 + 72 * j)
            p1 = (cx + R * math.cos(a_ - .3), cy + R * math.sin(a_ - .3)); p2 = (cx + R * math.cos(a_ + .3), cy + R * math.sin(a_ + .3))
            d.polygon([P(cx, cy), P(*p1), P(*p2)], fill=(240, 240, 240, 255), outline=INK)
        d.ellipse([P(cx - .08, cy - .08), P(cx + .08, cy + .08)], fill=GLD, outline=INK, width=lw)
    elif name == "dossier_secret":                   # cartella chiusa con lacci e timbro SEGRETO
        d.rectangle([P(.14, .22), P(.86, .82)], fill=(196, 160, 104, 255), outline=INK, width=lw)
        d.line([P(.5, .82), P(.5, .92)], fill=RED_, width=lw * 2); d.line([P(.5, .82), P(.6, .92)], fill=RED_, width=lw * 2)
        d.text(P(.5, .5), "SEGRETO", font=font(OSW, int(S * .11), 700), fill=RED_, anchor="mm")
        d.rectangle([P(.24, .41), P(.76, .59)], outline=RED_, width=lw * 2)
    elif name == "inkpen":                           # dettato: foglio e penna
        d.rectangle([P(.16, .2), P(.7, .88)], fill=PAPER, outline=INK, width=lw)
        _lines(d, P, .2, .28, .66, .8, 8, lw)
        d.line([P(.58, .66), P(.9, .2)], fill=(40, 40, 46, 255), width=lw * 3)
        d.polygon([P(.58, .66), P(.6, .58), P(.64, .62)], fill=GLD)
    elif name == "ship":                             # piroscafo (schema)
        d.rectangle([P(0, .74), P(1, 1)], fill=SEA)
        d.polygon([P(.1, .56), P(.92, .56), P(.82, .76), P(.18, .76)], fill=(40, 40, 46, 255), outline=INK)
        d.rectangle([P(.3, .42), P(.7, .56)], fill=(230, 226, 214, 255), outline=INK, width=lw)
        d.rectangle([P(.44, .22), P(.54, .42)], fill=(180, 50, 40, 255), outline=INK, width=lw)
        for x in (.36, .46, .56, .64): d.ellipse([P(x - .02, .47), P(x + .02, .51)], fill=(60, 70, 90, 255))
    else:
        _c61[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    _c61[k] = out
    return out

_prev_icon_61 = fx.icon
def _icon_61(name, size, color=None):
    if isinstance(name, str):
        m = spic61(name, size)
        if m is not None: return m
    return _prev_icon_61(name, size, color)
fx.icon = _icon_61
pon.icon = _icon_61

def cover_folder61(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 61, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 061", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "L'AFFARE\nDREYFUS", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1894 · 1895 · 1898 · 1899 · 1906", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
