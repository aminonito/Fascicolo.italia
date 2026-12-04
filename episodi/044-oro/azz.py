# Elementi grafici del caso 044 (l'oro della Banca d'Italia, 1943-1958, e il processo al governatore Vincenzo Azzolini).
# Tutto disegnato da codice: lingotti, treni, edifici, documenti e persone sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo, nessun simbolo politico.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "043-galileo"))
from gal import *
import gal, fx

WPL.update({"Roma": (12.50, 41.90), "Milano": (9.19, 45.46), "Fortezza": (11.61, 46.79), "Berlino": (13.40, 52.52),
            "Berna": (7.45, 46.95), "Chiasso": (9.03, 45.83), "Fasano": (10.59, 45.63), "Napoli": (14.27, 40.85),
            "Brennero": (11.51, 47.00), "Potenza": (15.80, 40.64), "Brindisi": (17.94, 40.63), "Parigi": (2.35, 48.86), "New York": (-74.0, 40.71)})

GOLDC = (232, 184, 60, 255); GOLDD = (170, 120, 30, 255); GOLDL = (252, 226, 140, 255)
BRICK = (150, 70, 50, 255); MORTAR = (200, 180, 160, 255); STONE = (150, 145, 135, 255)
INK4 = (40, 36, 34, 255); PAPER4 = (236, 226, 200, 255)
_c44 = {}

def _bar(d, P, x, y, w, h, lw):
    # lingotto in prospettiva semplice
    d.polygon([P(x, y + h), P(x + w, y + h), P(x + w * .86, y), P(x + w * .14, y)], fill=GOLDC, outline=GOLDD)
    d.line([P(x + w * .2, y + h * .3), P(x + w * .8, y + h * .3)], fill=GOLDL, width=max(1, lw // 2))

def _doc(d, P, S, title, sub, lw, seal=True):
    d.rectangle([P(.18, .06), P(.82, .94)], fill=PAPER4, outline=(130, 110, 80, 255), width=lw)
    f = font(OSW, int(S * (.085 if len(title) <= 11 else .065)), 700)
    d.text(P(.5, .18), title, font=f, fill=INK4, anchor="mm")
    if sub:
        ys = .32
        for ln in sub.split("/"):
            d.text(P(.5, ys), ln, font=font(OSW, int(S * (.07 if len(ln) <= 12 else .05)), 700), fill=(150, 40, 30, 255), anchor="mm"); ys += .1
        y0 = ys + .02
    else:
        y0 = .32
    for j in range(5):
        y = y0 + j * .08
        if y > .8: break
        d.line([P(.26, y), P(.74, y)], fill=(150, 130, 100, 255), width=lw)
    if seal: d.ellipse([P(.6, .76), P(.74, .9)], fill=RED4)
    d.text(P(.5, .965), "RICOSTRUZIONE", font=font(OSW, int(S * .035), 700), fill=(150, 40, 30, 255), anchor="mm")

def spic44(name, size):
    k = (name, size)
    if k in _c44: return _c44[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 45)
    if name.startswith("td:"):           # documento ricostruito con titolo libero: td:TITOLO/riga1/riga2
        q = name[3:].split("/")
        _doc(d, P, S, q[0], "/".join(q[1:]), lw)
    elif name == "bars44":               # pila di lingotti
        for r, n in ((0, 4), (1, 3), (2, 2), (3, 1)):
            for j in range(n):
                x = .5 - n * .1 + j * .2
                _bar(d, P, x, .74 - r * .13, .19, .12, lw)
    elif name == "bar1":                 # un lingotto grande con punzonatura generica
        _bar(d, P, .14, .36, .72, .3, lw)
        d.text(P(.5, .55), "999,9", font=font(OSW, int(S * .09), 700), fill=GOLDD, anchor="mm")
    elif name == "wallgold":             # muro di mattoni nuovo che nasconde i lingotti (schema)
        d.rectangle([P(.05, .12), P(.95, .9)], fill=MORTAR)
        for r in range(8):
            off = .06 if r % 2 else 0
            for c in range(-1, 8):
                x = .05 + off + c * .13
                if x > .95 or x + .12 < .05: continue
                d.rectangle([P(max(.05, x), .12 + r * .1), P(min(.95, x + .12), .2 + r * .1)], fill=BRICK)
        d.polygon([P(.62, .5), P(.95, .5), P(.95, .9), P(.55, .9)], fill=(40, 34, 30, 255))
        for j in range(3): _bar(d, P, .62 + j * .1, .78, .1, .08, lw)
        for j in range(2): _bar(d, P, .67 + j * .1, .7, .1, .08, lw)
    elif name == "wagon":                # vagone merci chiuso con lingotti (schema)
        d.rectangle([P(.06, .3), P(.94, .72)], fill=(110, 80, 60, 255), outline=(60, 40, 30, 255), width=lw)
        d.rectangle([P(.38, .36), P(.62, .66)], fill=(80, 56, 40, 255))
        for x in (.2, .34, .66, .8): d.ellipse([P(x - .07, .7), P(x + .07, .84)], fill=(40, 40, 44, 255))
        d.line([P(0, .84), P(1, .84)], fill=(90, 90, 96, 255), width=lw * 2)
        for j in range(3): _bar(d, P, .4 + (j % 2) * .1, .5 - (j // 2) * .08 + .06, .1, .07, lw)
    elif name == "forte44":              # fortezza bassa tra le montagne (schema generico)
        d.polygon([P(0, .7), P(.22, .2), P(.42, .62), P(.62, .16), P(.84, .58), P(1, .3), P(1, .7)], fill=(110, 120, 135, 255))
        for (x, y) in ((.22, .2), (.62, .16)):
            d.polygon([P(x - .06, y + .1), P(x, y), P(x + .06, y + .1)], fill=(240, 240, 245, 255))
        d.rectangle([P(.12, .56), P(.88, .86)], fill=STONE, outline=(90, 86, 80, 255), width=lw)
        for x in range(7): d.rectangle([P(.12 + x * .12, .5), P(.18 + x * .12, .56)], fill=STONE)
        for x in (.24, .44, .64): d.rectangle([P(x, .64), P(x + .06, .72)], fill=(50, 46, 44, 255))
        d.rectangle([P(.46, .74), P(.54, .86)], fill=(50, 46, 44, 255))
        d.line([P(0, .92), P(1, .92)], fill=(90, 90, 96, 255), width=lw * 2)
    elif name == "rails":                # binari verso nord (schema)
        d.polygon([P(.42, .05), P(.58, .05), P(.95, .95), P(.05, .95)], fill=(120, 110, 100, 255))
        for j in range(9):
            y = .1 + j * .1; w = .1 + y * .4
            d.line([P(.5 - w, y), P(.5 + w, y)], fill=(90, 60, 40, 255), width=lw)
        d.line([P(.46, .05), P(.2, .95)], fill=(200, 200, 210, 255), width=lw); d.line([P(.54, .05), P(.8, .95)], fill=(200, 200, 210, 255), width=lw)
        d.text(P(.5, .03), "NORD", font=font(OSW, int(S * .07), 700), fill=GOLDC, anchor="mt")
    elif name == "palazzo44":            # palazzo della banca in città (schema generico, non la facciata reale)
        d.rectangle([P(.08, .3), P(.92, .9)], fill=(214, 200, 176, 255), outline=(140, 120, 90, 255), width=lw)
        d.rectangle([P(.08, .24), P(.92, .3)], fill=(180, 166, 140, 255))
        for r in range(3):
            for c in range(7):
                d.rectangle([P(.14 + c * .11, .36 + r * .16), P(.2 + c * .11, .46 + r * .16)], fill=(90, 80, 70, 255))
        d.rectangle([P(.44, .74), P(.56, .9)], fill=(70, 50, 40, 255))
    elif name == "sacrestia":            # sotterraneo con casseforti (schema)
        d.rectangle([P(.05, .1), P(.95, .9)], fill=(70, 70, 78, 255), outline=(40, 40, 44, 255), width=lw)
        for c in range(3):
            x = .12 + c * .28
            d.rectangle([P(x, .2), P(x + .22, .8)], fill=(120, 124, 130, 255), outline=(60, 60, 66, 255), width=lw)
            d.ellipse([P(x + .06, .42), P(x + .16, .52)], outline=(60, 60, 66, 255), width=lw)
        for j in range(3): _bar(d, P, .3 + j * .14, .82, .13, .06, lw)
    elif name == "scale_t":              # bilancia con lingotti e tonnellate
        d.line([P(.5, .14), P(.5, .82)], fill=(120, 120, 126, 255), width=lw * 2)
        d.line([P(.16, .3), P(.84, .3)], fill=(120, 120, 126, 255), width=lw * 2)
        d.rectangle([P(.34, .82), P(.66, .88)], fill=(120, 120, 126, 255))
        for x in (.2, .8):
            d.line([P(x, .3), P(x - .1, .52)], fill=(150, 150, 156, 255), width=lw); d.line([P(x, .3), P(x + .1, .52)], fill=(150, 150, 156, 255), width=lw)
            d.chord([P(x - .14, .44), P(x + .14, .6)], 0, 180, fill=(150, 150, 156, 255))
        _bar(d, P, .1, .42, .2, .08, lw)
        d.text(P(.8, .42), "t", font=font(OSW, int(S * .12), 700), fill=GOLDC, anchor="mm")
    elif name == "pool3":                # tre mani che dividono un mucchio di lingotti (commissione: schema)
        for j in range(3):
            a = -math.pi / 2 + j * 2 * math.pi / 3
            x, y = .5 + .36 * math.cos(a), .5 + .36 * math.sin(a)
            d.ellipse([P(x - .1, y - .1), P(x + .1, y + .1)], fill=(226, 220, 206, 255))
            d.text(P(x, y), str(j + 1), font=font(OSW, int(S * .1), 700), fill=INK4, anchor="mm")
            d.line([P(x, y), P(.5 + .16 * math.cos(a), .5 + .16 * math.sin(a))], fill=(226, 220, 206, 255), width=lw * 2)
        for j in range(3): _bar(d, P, .36 + (j % 2) * .12, .5 - (j // 2) * .08, .14, .07, lw)
    elif name == "missing25":            # sagoma vuota di lingotti tratteggiata
        for r, n in ((0, 3), (1, 2), (2, 1)):
            for j in range(n):
                x = .5 - n * .12 + j * .24
                y = .7 - r * .16
                for q in range(6):
                    d.line([P(x + q * .04, y + .14), P(x + q * .04 + .02, y + .14)], fill=GOLDC, width=lw)
                    d.line([P(x + q * .04, y), P(x + q * .04 + .02, y)], fill=GOLDC, width=lw)
                d.line([P(x, y), P(x, y + .14)], fill=GOLDC, width=lw); d.line([P(x + .22, y), P(x + .22, y + .14)], fill=GOLDC, width=lw)
        d.text(P(.5, .2), "?", font=font(SERIF, int(S * .25), 700), fill=RED4, anchor="mm")
    elif name == "hammerwall":           # muro abbattuto: mattoni a terra (schema)
        d.rectangle([P(.05, .12), P(.45, .9)], fill=MORTAR)
        for r in range(8):
            for c in range(3):
                x = .05 + (.06 if r % 2 else 0) + c * .13
                if x + .12 > .45: continue
                d.rectangle([P(x, .12 + r * .1), P(x + .12, .2 + r * .1)], fill=BRICK)
        for (x, y, a) in ((.55, .82, 0), (.7, .86, 0), (.62, .74, 0), (.82, .84, 0), (.76, .72, 0)):
            d.rectangle([P(x, y), P(x + .12, y + .07)], fill=BRICK)
    elif name == "flagless":             # stretta di mano tra due sagome (accordo, schema senza simboli)
        for x, c in ((.28, (180, 170, 150, 255)), (.72, (120, 130, 150, 255))):
            d.ellipse([P(x - .08, .14), P(x + .08, .3)], fill=(226, 220, 206, 255))
            d.polygon([P(x - .14, .34), P(x + .14, .34), P(x + .12, .86), P(x - .12, .86)], fill=c)
        d.line([P(.38, .5), P(.62, .5)], fill=(226, 220, 206, 255), width=lw * 4)
    elif name == "radio44":              # radio d'epoca con onde (schema)
        d.rounded_rectangle([P(.12, .26), P(.88, .84)], radius=S * .06, fill=(120, 80, 50, 255), outline=(70, 46, 30, 255), width=lw)
        d.rectangle([P(.2, .34), P(.56, .76)], fill=(200, 180, 140, 255))
        for y in range(6): d.line([P(.22, .38 + y * .06), P(.54, .38 + y * .06)], fill=(120, 100, 70, 255), width=lw)
        for y in (.44, .64): d.ellipse([P(.64, y - .06), P(.78, y + .08)], fill=(60, 40, 30, 255))
        for r in (.12, .2): d.arc([P(.78 - r, .14 - r), P(.78 + r, .14 + r)], 200, 340, fill=GOLDC, width=lw)
    elif name == "fortnord":             # trenino in salita verso le montagne (schema)
        d.polygon([P(0, .62), P(.3, .2), P(.52, .5), P(.72, .14), P(1, .58), P(1, .62)], fill=(110, 120, 135, 255))
        d.line([P(0, .9), P(1, .7)], fill=(90, 90, 96, 255), width=lw * 2)
        for j in range(3):
            x = .14 + j * .24; y = .87 - j * .048
            d.rectangle([P(x, y - .14), P(x + .2, y)], fill=(110, 80, 60, 255))
            _bar(d, P, x + .04, y - .1, .1, .05, lw)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c44[k] = m
    return m

_prev_icon_44 = fx.icon
def _icon_44(name, size, color=None):
    if isinstance(name, str):
        m = spic44(name, size)
        if m is not None: return m
    return _prev_icon_44(name, size, color)
fx.icon = _icon_44

def cover_folder44(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 44, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 044", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "L'ORO D'ITALIA\nE IL GOVERNATORE\nCONDANNATO", font=font(SERIF, int(w * 0.075), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "ROMA · MILANO · FORTEZZA", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
