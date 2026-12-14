# Elementi grafici del caso 064 (la Tavola Doria e la Battaglia di Anghiari perduta, 1440 - 2012).
# Tutto disegnato da codice: persone, luoghi, documenti e opere sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessuna riproduzione del dipinto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "063-spaggiari"))
from g63 import *
import g63, fx, fi

WPL.update({"Napoli": (14.25, 40.85), "Genova": (8.93, 44.41), "Firenze": (11.25, 43.77), "Anghiari": (12.06, 43.54), "Roma": (12.50, 41.90),
            "Milano": (9.19, 45.46), "Locarno": (8.80, 46.17), "Lugano": (8.95, 46.00), "Ginevra": (6.14, 46.20), "Monaco di Baviera": (11.58, 48.14),
            "Tokyo": (139.69, 35.69), "New York": (-74.00, 40.71), "Pisa": (10.40, 43.72), "Siena": (11.33, 43.32)})

_c64 = {}
WOOD = (150, 110, 64, 255); WOOD_D = (100, 70, 40, 255); GOLD4 = (214, 176, 80, 255); OCHRE = (186, 140, 80, 255)

def _rider(d, P, x, y, s, col, lw, flip=1):
    """cavaliere stilizzato: cavallo (corpo, collo, zampe) + figura (schema, nessuna riproduzione)"""
    d.ellipse([P(x - .11 * s, y - .05 * s), P(x + .11 * s, y + .05 * s)], fill=col, outline=INK, width=lw)
    d.polygon([P(x + flip * .08 * s, y - .02 * s), P(x + flip * .16 * s, y - .13 * s), P(x + flip * .2 * s, y - .1 * s), P(x + flip * .12 * s, y + .02 * s)], fill=col, outline=INK)
    for dx in (-.08, -.03, .04, .09):
        d.line([P(x + dx * s, y + .04 * s), P(x + (dx + flip * .02) * s, y + .15 * s)], fill=INK, width=lw)
    d.line([P(x, y - .04 * s), P(x - flip * .01 * s, y - .14 * s)], fill=(90, 80, 70, 255), width=lw * 2)
    d.ellipse([P(x - .025 * s, y - .19 * s), P(x + .025 * s, y - .14 * s)], fill=(200, 170, 130, 255), outline=INK)

def spic64(name, size):
    k = (name, size)
    if k in _c64: return _c64[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 80)
    if name in ("tavola", "tavola_q"):                 # la tavola: pannello di legno con un groviglio di cavalieri (schema, non il dipinto)
        d.rectangle([P(.04, .16), P(.96, .84)], fill=WOOD_D, outline=INK, width=lw * 2)
        d.rectangle([P(.08, .2), P(.92, .8)], fill=(176, 150, 104, 255), outline=INK, width=lw)
        d.line([P(.5, .2), P(.5, .8)], fill=(150, 124, 84, 255), width=max(1, lw // 2))
        _rider(d, P, .34, .58, 1.25, (170, 120, 80, 255), lw, 1)
        _rider(d, P, .66, .58, 1.25, (120, 110, 100, 255), lw, -1)
        d.line([P(.42, .3), P(.6, .26)], fill=INK, width=lw * 2)
        d.polygon([P(.6, .26), P(.7, .22), P(.68, .3)], fill=(200, 60, 50, 255), outline=INK)
        if name == "tavola_q":
            d.text(P(.5, .5), "?", font=font(SERIF, int(S * .34), 700), fill=RED_, anchor="mm")
        d.text(P(.5, .92), "SCHEMA · NON È IL DIPINTO", font=font(OSW, int(S * .05), 700), fill=(200, 190, 170, 255), anchor="mm")
    elif name == "flagcerca":                          # la bandierina verde con la scritta (schema)
        d.line([P(.2, .1), P(.2, .92)], fill=WOOD_D, width=lw * 3)
        d.polygon([P(.2, .14), P(.86, .2), P(.8, .36), P(.88, .52), P(.2, .5)], fill=(60, 130, 70, 255), outline=INK)
        d.text(P(.5, .33), "CERCA TROVA", font=font(OSW, int(S * .08), 700), fill=(245, 240, 220, 255), anchor="mm")
        d.text(P(.55, .7), "12 M D'ALTEZZA", font=font(OSW, int(S * .06), 700), fill=(220, 210, 190, 255), anchor="mm")
    elif name == "salone":                             # il Salone dei Cinquecento: sala lunga con due pareti affrescate (schema)
        d.polygon([P(.04, .2), P(.96, .2), P(.8, .36), P(.2, .36)], fill=(120, 90, 60, 255), outline=INK)
        d.polygon([P(.04, .2), P(.2, .36), P(.2, .74), P(.04, .9)], fill=(190, 170, 140, 255), outline=INK)
        d.polygon([P(.96, .2), P(.8, .36), P(.8, .74), P(.96, .9)], fill=(190, 170, 140, 255), outline=INK)
        d.rectangle([P(.2, .36), P(.8, .74)], fill=(210, 196, 170, 255), outline=INK)
        d.polygon([P(.04, .9), P(.2, .74), P(.8, .74), P(.96, .9)], fill=(150, 120, 90, 255), outline=INK)
        d.polygon([P(.07, .34), P(.17, .42), P(.17, .66), P(.07, .74)], fill=(170, 120, 80, 255))
        d.polygon([P(.93, .34), P(.83, .42), P(.83, .66), P(.93, .74)], fill=(120, 120, 130, 255))
        d.text(P(.5, .55), "500", font=font(OSW, int(S * .14), 700), fill=(120, 90, 60, 255), anchor="mm")
    elif name == "doublewall":                         # muro di Vasari davanti a un muro più antico, con intercapedine (schema)
        d.rectangle([P(.1, .1), P(.4, .9)], fill=(170, 120, 80, 255), outline=INK, width=lw)
        d.rectangle([P(.5, .1), P(.8, .9)], fill=(206, 190, 160, 255), outline=INK, width=lw)
        for j in range(8): d.line([P(.1, .1 + j * .1), P(.4, .1 + j * .1)], fill=(130, 90, 60, 255), width=max(1, lw // 2))
        d.rectangle([P(.4, .1), P(.5, .9)], fill=(30, 30, 34, 255))
        d.text(P(.45, .5), "?", font=font(SERIF, int(S * .12), 700), fill=GOLD4, anchor="mm")
        d.text(P(.25, .96), "ANTICO", font=font(OSW, int(S * .055), 700), fill=(230, 220, 200, 255), anchor="mm")
        d.text(P(.65, .96), "VASARI", font=font(OSW, int(S * .055), 700), fill=(230, 220, 200, 255), anchor="mm")
    elif name == "probe":                              # sonda endoscopica in un piccolo foro (schema)
        d.rectangle([P(.5, .1), P(.9, .9)], fill=(206, 190, 160, 255), outline=INK, width=lw)
        d.ellipse([P(.47, .46), P(.53, .54)], fill=(30, 30, 34, 255))
        d.line([P(.08, .5), P(.5, .5)], fill=(60, 60, 64, 255), width=lw * 3)
        d.rectangle([P(.06, .42), P(.2, .58)], fill=(80, 90, 110, 255), outline=INK)
        d.ellipse([P(.46, .47), P(.52, .53)], fill=(240, 220, 120, 255))
    elif name == "drip":                               # parete con il colore che cola (schema)
        d.rectangle([P(.12, .08), P(.88, .92)], fill=(214, 200, 176, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .08), P(.88, .4)], fill=(170, 110, 70, 255))
        import random; R = random.Random(64)
        for j in range(9):
            x = .16 + j * .085; L = R.uniform(.12, .42)
            d.rectangle([P(x, .38), P(x + .03, .4 + L)], fill=(170, 110, 70, 255))
            d.ellipse([P(x - .012, .38 + L), P(x + .042, .44 + L)], fill=(170, 110, 70, 255))
    elif name == "museum_jp":                          # museo moderno (schema, nome generico)
        d.rectangle([P(.08, .3), P(.92, .86)], fill=(220, 220, 224, 255), outline=INK, width=lw)
        for j in range(5): d.rectangle([P(.14 + j * .16, .42), P(.24 + j * .16, .7)], fill=(120, 150, 180, 255), outline=INK)
        d.rectangle([P(.04, .24), P(.96, .3)], fill=(90, 90, 100, 255))
        d.rectangle([P(.42, .74), P(.58, .86)], fill=(60, 60, 70, 255))
        d.text(P(.5, .16), "MUSEO · TOKYO", font=font(OSW, int(S * .08), 700), fill=(230, 220, 200, 255), anchor="mm")
    elif name == "notifica":                           # il vincolo: foglio con timbro e lucchetto (schema)
        d.rectangle([P(.16, .06), P(.8, .9)], fill=PAPER, outline=INK, width=lw)
        d.text(P(.48, .16), "NOTIFICA", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
        for j in range(6): d.line([P(.24, .28 + j * .07), P(.72, .28 + j * .07)], fill=(120, 110, 100, 255), width=lw)
        d.ellipse([P(.5, .66), P(.94, .98)], fill=(200, 60, 50, 230), outline=INK)
        d.text(P(.72, .82), "VIETATA\nL'USCITA", font=font(OSW, int(S * .055), 700), fill=(255, 245, 230, 255), anchor="mm", align="center")
    elif name == "border":                             # frontiera: sbarra e cartello (schema)
        d.rectangle([P(.1, .5), P(.18, .9)], fill=(90, 90, 96, 255))
        d.line([P(.14, .52), P(.92, .52)], fill=(220, 60, 50, 255), width=lw * 5)
        for j in range(4): d.line([P(.24 + j * .18, .48), P(.3 + j * .18, .56)], fill=(245, 245, 245, 255), width=lw * 4)
        d.rectangle([P(.56, .14), P(.9, .36)], fill=(40, 70, 140, 255), outline=INK)
        d.text(P(.73, .25), "CONFINE", font=font(OSW, int(S * .07), 700), fill=WHITE + (255,), anchor="mm")
    else:
        _c64[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    _c64[k] = out
    return out

_prev_icon_64 = fx.icon
def _icon_64(name, size, color=None):
    if isinstance(name, str):
        m = spic64(name, size)
        if m is not None: return m
    return _prev_icon_64(name, size, color)
fx.icon = _icon_64
try:
    import pon; pon.icon = _icon_64
except Exception:
    pass

def cover_folder64(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 64, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 064", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA TAVOLA\nSPARITA", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "NAPOLI · MONACO · TOKYO · ROMA", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
