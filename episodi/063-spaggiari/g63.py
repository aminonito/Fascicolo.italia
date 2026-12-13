# Elementi grafici del caso 063 (Albert Spaggiari, il colpo della Société Générale di Nizza, 1976 - 1989).
# Tutto disegnato da codice: persone, luoghi, documenti e oggetti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun ritratto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "062-lustig"))
from g62 import *
import g62, fx, fi

WPL.update({"Nizza": (7.27, 43.70), "Marsiglia": (5.37, 43.30), "Hyères": (6.13, 43.12), "Laragne": (5.82, 44.32), "Parigi": (2.35, 48.86),
            "Hanoi": (105.85, 21.03), "Algeri": (3.06, 36.75), "Belluno": (12.22, 46.14), "Milano": (9.19, 45.46), "Buenos Aires": (-58.38, -34.60),
            "Tokyo": (139.69, 35.69), "Roquefort-les-Pins": (7.06, 43.67)})

_c63 = {}
STEEL = (120, 128, 136, 255); STEEL_D = (70, 76, 84, 255); STEEL_L = (170, 178, 186, 255); WATER = (60, 100, 130, 255)
BRICK = (120, 84, 64, 255); BRICK_D = (86, 58, 44, 255); GOLDC = (222, 180, 60, 255)

def spic63(name, size):
    k = (name, size)
    if k in _c63: return _c63[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 70)
    if name == "sewer":                               # galleria fognaria a volta con acqua e scaletta (schema)
        d.rectangle([P(.06, .1), P(.94, .92)], fill=BRICK_D)
        for r in range(9):
            for c in range(6):
                x0 = .06 + c * .15 + (.075 if r % 2 else 0); y0 = .1 + r * .092
                d.rectangle([P(x0, y0), P(x0 + .14, y0 + .085)], outline=(70, 46, 34, 255), width=max(1, lw // 2))
        d.chord([P(.18, .2), P(.82, .9)], 180, 360, fill=(26, 24, 26, 255))
        d.rectangle([P(.18, .55), P(.82, .9)], fill=(26, 24, 26, 255))
        d.rectangle([P(.18, .74), P(.82, .9)], fill=WATER)
        for x in (.28, .44, .6, .72): d.line([P(x, .78), P(x + .06, .78)], fill=(140, 180, 210, 255), width=lw)
        for y in (.3, .42, .54, .66): d.line([P(.86, y), P(.92, y)], fill=STEEL_L, width=lw)
        d.line([P(.86, .24), P(.86, .7)], fill=STEEL_L, width=lw); d.line([P(.92, .24), P(.92, .7)], fill=STEEL_L, width=lw)
    elif name in ("boxes", "boxes_open"):            # parete di cassette di sicurezza; versione aperta: sportelli spalancati
        d.rectangle([P(.06, .08), P(.94, .92)], fill=STEEL_D, outline=INK, width=lw)
        for r in range(6):
            for c in range(5):
                x0 = .1 + c * .168; y0 = .12 + r * .132
                op = name == "boxes_open" and (r * 5 + c) % 3 != 1
                d.rectangle([P(x0, y0), P(x0 + .15, y0 + .115)], fill=((30, 30, 34, 255) if op else STEEL), outline=INK, width=max(1, lw // 2))
                if op:
                    d.polygon([P(x0, y0), P(x0 - .04, y0 + .02), P(x0 - .04, y0 + .1), P(x0, y0 + .115)], fill=STEEL_L, outline=INK)
                else:
                    d.ellipse([P(x0 + .06, y0 + .045), P(x0 + .09, y0 + .075)], fill=GOLDC)
    elif name == "vaultdoor":                         # porta rotonda del caveau (schema)
        d.rectangle([P(.04, .06), P(.96, .94)], fill=(150, 146, 138, 255))
        d.ellipse([P(.12, .1), P(.88, .86)], fill=STEEL_D, outline=INK, width=lw * 2)
        d.ellipse([P(.2, .18), P(.8, .78)], fill=STEEL, outline=INK, width=lw)
        cx, cy = .5, .48
        for j in range(6):
            a = j * math.pi / 3
            d.line([P(cx, cy), P(cx + .2 * math.cos(a), cy + .2 * math.sin(a))], fill=STEEL_L, width=lw * 2)
        d.ellipse([P(cx - .06, cy - .06), P(cx + .06, cy + .06)], fill=GOLDC, outline=INK, width=lw)
    elif name == "motorbike":                          # moto stilizzata
        for x in (.24, .76):
            d.ellipse([P(x - .15, .52), P(x + .15, .82)], outline=INK, width=lw * 3)
            d.ellipse([P(x - .03, .64), P(x + .03, .7)], fill=STEEL_L)
        d.polygon([P(.3, .56), P(.46, .44), P(.66, .44), P(.72, .6), P(.5, .64)], fill=(190, 60, 50, 255), outline=INK)
        d.line([P(.66, .44), P(.76, .67)], fill=INK, width=lw * 2); d.line([P(.62, .36), P(.72, .34)], fill=INK, width=lw * 2)
        d.line([P(.66, .44), P(.64, .36)], fill=INK, width=lw * 2); d.rectangle([P(.36, .4), P(.52, .45)], fill=INK)
    elif name == "window":                             # finestra del tribunale aperta (schema)
        d.rectangle([P(.1, .04), P(.9, .96)], fill=(200, 186, 160, 255))
        d.rectangle([P(.24, .14), P(.76, .74)], fill=(150, 190, 220, 255), outline=INK, width=lw * 2)
        d.polygon([P(.24, .14), P(.1, .2), P(.1, .68), P(.24, .74)], fill=(230, 226, 214, 255), outline=INK)
        d.polygon([P(.76, .14), P(.9, .2), P(.9, .68), P(.76, .74)], fill=(230, 226, 214, 255), outline=INK)
        d.rectangle([P(.2, .74), P(.8, .79)], fill=(150, 140, 120, 255), outline=INK)
        d.text(P(.5, .87), "LA FINESTRA", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
    elif name == "alarmclock":                         # sveglia
        d.ellipse([P(.18, .2), P(.82, .84)], fill=(220, 70, 60, 255), outline=INK, width=lw * 2)
        d.ellipse([P(.26, .28), P(.74, .76)], fill=(245, 240, 230, 255))
        d.line([P(.5, .52), P(.5, .34)], fill=INK, width=lw * 2); d.line([P(.5, .52), P(.62, .58)], fill=INK, width=lw * 2)
        for x in (.22, .78): d.ellipse([P(x - .1, .08), P(x + .1, .26)], fill=GOLDC, outline=INK, width=lw)
        d.line([P(.3, .82), P(.22, .94)], fill=INK, width=lw * 2); d.line([P(.7, .82), P(.78, .94)], fill=INK, width=lw * 2)
    elif name == "wallmsg":                            # la scritta sul muro del caveau (testo in italiano, ricostruzione)
        d.rectangle([P(.04, .1), P(.96, .9)], fill=(176, 170, 160, 255), outline=INK, width=lw)
        f_ = font(TYPE, int(S * .085))
        for j, t in enumerate(("SENZA ARMI", "SENZA ODIO", "SENZA VIOLENZA")):
            d.text(P(.5, .3 + j * .17), t, font=f_, fill=(150, 30, 30, 255), anchor="mm")
        d.text(P(.5, .84), "TRADUZIONE · RICOSTRUZIONE", font=font(OSW, int(S * .045), 700), fill=(80, 76, 70, 255), anchor="mm")
    elif name == "jackhammer":                         # martello pneumatico
        d.rectangle([P(.38, .14), P(.62, .64)], fill=(230, 180, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .1), P(.8, .18)], fill=INK)
        d.rectangle([P(.47, .64), P(.53, .9)], fill=STEEL_L, outline=INK)
        for j in range(4): d.line([P(.28 + j * .14, .94), P(.34 + j * .14, .86)], fill=(160, 150, 140, 255), width=lw)
    elif name == "rain":                               # pioggia: nuvola e gocce
        d.ellipse([P(.14, .2), P(.5, .5)], fill=(150, 156, 170, 255)); d.ellipse([P(.36, .1), P(.8, .5)], fill=(170, 176, 190, 255))
        d.rectangle([P(.24, .34), P(.74, .5)], fill=(160, 166, 180, 255))
        for j in range(7): d.line([P(.2 + j * .09, .58 + (j % 2) * .06), P(.16 + j * .09, .72 + (j % 2) * .06)], fill=(110, 170, 220, 255), width=lw * 2)
        d.rectangle([P(.1, .86), P(.9, .92)], fill=WATER)
    elif name == "jewels":                             # gioielli: collana e anello
        pts = [(.2 + .6 * j / 10, .3 + .3 * math.sin(math.pi * j / 10)) for j in range(11)]
        for p_, q_ in zip(pts, pts[1:]): d.line([P(*p_), P(*q_)], fill=GOLDC, width=lw * 2)
        for p_ in pts[::2]: d.ellipse([P(p_[0] - .03, p_[1] - .03), P(p_[0] + .03, p_[1] + .03)], fill=(240, 240, 250, 255), outline=INK)
        d.polygon([P(.5, .66), P(.44, .74), P(.5, .84), P(.56, .74)], fill=(120, 200, 220, 255), outline=INK)
        d.ellipse([P(.64, .62), P(.84, .82)], outline=GOLDC, width=lw * 3)
    elif name == "bonds":                              # titoli al portatore numerati (schema)
        for j in range(3):
            x0 = .12 + j * .08; y0 = .16 + j * .1
            d.rectangle([P(x0, y0), P(x0 + .6, y0 + .5)], fill=(226, 214, 180, 255), outline=INK, width=lw)
            d.rectangle([P(x0 + .04, y0 + .04), P(x0 + .56, y0 + .46)], outline=(120, 100, 60, 255), width=lw)
        d.text(P(.58, .5), "TITOLO", font=font(OSW, int(S * .07), 700), fill=(90, 70, 40, 255), anchor="mm")
        d.text(P(.58, .62), "N. 00…", font=font(TYPE, int(S * .06)), fill=RED_, anchor="mm")
    elif name == "lamppost":                           # lampione con cavo
        d.line([P(.3, .94), P(.3, .2)], fill=INK, width=lw * 3)
        d.line([P(.3, .2), P(.5, .14)], fill=INK, width=lw * 3); d.polygon([P(.44, .14), P(.6, .14), P(.56, .24), P(.48, .24)], fill=GOLDC, outline=INK)
        pts = [(.32, .7), (.5, .78), (.64, .7), (.8, .82), (.94, .76)]
        for p_, q_ in zip(pts, pts[1:]): d.line([P(*p_), P(*q_)], fill=(220, 80, 40, 255), width=lw * 2)
    elif name == "plane":                              # aereo di linea stilizzato
        d.polygon([P(.08, .5), P(.86, .44), P(.94, .5), P(.86, .56)], fill=(230, 232, 236, 255), outline=INK)
        d.polygon([P(.4, .48), P(.6, .2), P(.66, .2), P(.56, .48)], fill=(200, 204, 210, 255), outline=INK)
        d.polygon([P(.4, .52), P(.6, .8), P(.66, .8), P(.56, .52)], fill=(200, 204, 210, 255), outline=INK)
        d.polygon([P(.1, .5), P(.08, .34), P(.16, .34), P(.22, .48)], fill=(200, 204, 210, 255), outline=INK)
    elif name == "wine":                               # bottiglia e piatto (avanzi)
        d.rectangle([P(.24, .34), P(.38, .84)], fill=(70, 30, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.28, .18), P(.34, .34)], fill=(70, 30, 40, 255), outline=INK)
        d.ellipse([P(.46, .66), P(.9, .86)], fill=(236, 232, 224, 255), outline=INK, width=lw)
        d.ellipse([P(.56, .7), P(.8, .82)], outline=(190, 186, 176, 255), width=lw)
    elif name == "scribble":                           # foglio con uno schema incomprensibile
        d.rectangle([P(.16, .08), P(.84, .92)], fill=PAPER, outline=INK, width=lw)
        import random; R = random.Random(63)
        pts = [(R.uniform(.24, .76), R.uniform(.16, .84)) for _ in range(14)]
        for p_, q_ in zip(pts, pts[1:]): d.line([P(*p_), P(*q_)], fill=(50, 60, 120, 255), width=lw)
        d.text(P(.5, .5), "?", font=font(SERIF, int(S * .3), 700), fill=RED_, anchor="mm")
    elif name == "chalet":                             # casetta di montagna (la latitanza)
        d.polygon([P(.1, .5), P(.5, .16), P(.9, .5)], fill=BRICK, outline=INK)
        d.rectangle([P(.18, .5), P(.82, .9)], fill=(160, 120, 80, 255), outline=INK, width=lw)
        d.rectangle([P(.44, .64), P(.58, .9)], fill=BRICK_D); d.rectangle([P(.24, .58), P(.36, .7)], fill=(240, 220, 140, 255), outline=INK)
        d.polygon([P(.0, .96), P(.28, .7), P(.5, .96)], fill=(220, 226, 234, 255))
    else:
        _c63[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    _c63[k] = out
    return out

_prev_icon_63 = fx.icon
def _icon_63(name, size, color=None):
    if isinstance(name, str):
        m = spic63(name, size)
        if m is not None: return m
    return _prev_icon_63(name, size, color)
fx.icon = _icon_63
try:
    import pon; pon.icon = _icon_63
except Exception:
    pass

def cover_folder63(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 63, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 063", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL COLPO\nDALLE FOGNE", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "NIZZA · 1976 · 1977 · 1989", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
