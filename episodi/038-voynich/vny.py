# Elementi grafici del caso 038 (il manoscritto Voynich: Praga, Roma, villa dei gesuiti 1912, New York, Yale).
# Tutto disegnato da codice: pagine e simboli INVENTATI in stile, non riproduzioni del manoscritto. Nessuna foto, nessun logo.
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "037-loren"))
from lor import *
import lor, fx

WPL.update({"Praga": (14.42, 50.09), "Roma": (12.50, 41.90), "Frascati": (12.68, 41.81), "Augusta": (10.90, 48.37), "Vienna": (16.37, 48.21),
            "Londra": (-0.13, 51.51), "New York": (-74.0, 40.71), "New Haven": (-72.93, 41.31), "Filadelfia": (-75.16, 39.95), "Chicago": (-87.63, 41.88),
            "Tucson": (-110.97, 32.22), "Varsavia": (21.01, 52.23), "Irkutsk": (104.3, 52.3), "Castel Gandolfo": (12.65, 41.75), "Washington": (-77.04, 38.90),
            "Parigi": (2.35, 48.86), "Mosca": (37.62, 55.75), "Vilnius": (25.28, 54.69)})

VEL = (226, 210, 176, 255); VELD = (176, 152, 110, 255); INKB = (92, 64, 40, 255); GRN = (96, 140, 84, 255); BLU = (90, 120, 170, 255)
RDD = (170, 60, 50, 255); GDD = (214, 172, 70, 255); DKK = (40, 36, 34, 255)
_c38 = {}

def _glyph(d, x, y, s, seed, lw):
    """un segno inventato (non è un carattere reale del manoscritto): archi, anelli e asticelle"""
    r = random.Random(seed)
    k = r.randint(0, 5)
    if k == 0:
        d.arc([x, y, x + s, y + s], 200, 520, fill=INKB, width=lw); d.line([x + s * .5, y, x + s * .5, y - s * .6], fill=INKB, width=lw)
    elif k == 1:
        d.ellipse([x, y + s * .3, x + s * .6, y + s], outline=INKB, width=lw); d.line([x + s * .6, y + s * .6, x + s, y - s * .2], fill=INKB, width=lw)
    elif k == 2:
        d.line([x, y + s, x + s * .3, y], fill=INKB, width=lw); d.line([x + s * .3, y, x + s * .7, y + s], fill=INKB, width=lw); d.arc([x + s * .5, y, x + s * 1.1, y + s * .7], 270, 90, fill=INKB, width=lw)
    elif k == 3:
        d.arc([x, y, x + s * .8, y + s], 90, 300, fill=INKB, width=lw); d.ellipse([x + s * .5, y + s * .2, x + s * .9, y + s * .6], outline=INKB, width=lw)
    elif k == 4:
        d.line([x, y + s, x + s * .4, y + s * .2], fill=INKB, width=lw); d.arc([x + s * .2, y - s * .2, x + s, y + s * .6], 160, 380, fill=INKB, width=lw)
    else:
        d.ellipse([x, y + s * .2, x + s * .5, y + s * .7], outline=INKB, width=lw); d.ellipse([x + s * .5, y + s * .2, x + s, y + s * .7], outline=INKB, width=lw)

def _gline(d, P, x0, x1, y, h, seed, lw):
    x = x0; j = 0
    while x < x1 - h:
        _glyph(d, P(x, y)[0], P(x, y)[1], P(h, 0)[0], seed * 31 + j, lw); x += h * 1.25; j += 1
        if j % 5 == 4: x += h * .8

def _plant(d, P, cx, cy, sc, lw):
    # pianta inventata: radici, fusto, foglie e un fiore (non riconoscibile, come nello stile del codice)
    for k in range(5):
        a = -0.9 + k * 0.45
        d.line([P(cx, cy + .12 * sc), P(cx + math.sin(a) * .16 * sc, cy + .30 * sc)], fill=(150, 100, 60, 255), width=lw)
    d.ellipse([P(cx - .06 * sc, cy + .06 * sc), P(cx + .06 * sc, cy + .16 * sc)], fill=(170, 120, 70, 255))
    d.line([P(cx, cy + .08 * sc), P(cx, cy - .26 * sc)], fill=GRN, width=lw)
    for k, (dx, dy) in enumerate([(-.14, -.02), (.14, -.08), (-.12, -.16), (.12, -.2)]):
        d.ellipse([P(cx + min(0, dx), cy + dy * sc - .03 * sc), P(cx + max(0, dx) * sc + (0 if dx < 0 else 0), cy + dy * sc + .05 * sc)] if False else
                  [P(cx + (dx * sc if dx < 0 else 0), cy + dy * sc - .03 * sc), P(cx + (0 if dx < 0 else dx * sc), cy + dy * sc + .04 * sc)], fill=GRN)
    d.ellipse([P(cx - .06 * sc, cy - .36 * sc), P(cx + .06 * sc, cy - .24 * sc)], fill=BLU, outline=INKB, width=max(1, lw // 2))

def spic38(name, size):
    k = (name, size)
    if k in _c38: return _c38[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 60)
    if name == "voynich":   # libro aperto: a sinistra pianta, a destra righe di segni inventati
        d.polygon([P(.04, .16), P(.5, .22), P(.96, .16), P(.96, .86), P(.5, .92), P(.04, .86)], fill=VELD)
        d.polygon([P(.06, .14), P(.49, .20), P(.49, .88), P(.06, .82)], fill=VEL, outline=VELD, width=lw)
        d.polygon([P(.51, .20), P(.94, .14), P(.94, .82), P(.51, .88)], fill=VEL, outline=VELD, width=lw)
        _plant(d, P, .27, .52, 1.0, lw)
        for j, y in enumerate([.24, .32, .40, .48, .56, .64, .72]):
            _gline(d, P, .56, .91, y, .035, j + 3, max(2, lw // 2))
    elif name == "vpage":   # una pagina con pianta e testo inventato
        d.rectangle([P(.16, .06), P(.84, .94)], fill=VEL, outline=VELD, width=lw)
        _plant(d, P, .5, .52, 1.1, lw)
        for j, y in enumerate([.10, .16, .82, .88]):
            _gline(d, P, .22, .78, y, .03, j + 11, max(2, lw // 2))
    elif name == "glyphs":  # una riga di segni inventati su striscia di pergamena
        d.rounded_rectangle([P(.02, .32), P(.98, .68)], S // 30, fill=VEL, outline=VELD, width=lw)
        _gline(d, P, .07, .95, .40, .14, 7, lw)
    elif name == "zodiac":  # ruota con 12 spicchi e un sole al centro
        d.ellipse([P(.06, .06), P(.94, .94)], fill=VEL, outline=INKB, width=lw)
        for j in range(12):
            a = j * math.pi / 6
            d.line([P(.5 + .18 * math.cos(a), .5 + .18 * math.sin(a)), P(.5 + .44 * math.cos(a), .5 + .44 * math.sin(a))], fill=INKB, width=max(2, lw // 2))
            cx, cy = .5 + .34 * math.cos(a + .26), .5 + .34 * math.sin(a + .26)
            d.ellipse([P(cx - .025, cy - .025), P(cx + .025, cy + .025)], fill=(BLU if j % 2 else RDD))
        d.ellipse([P(.34, .34), P(.66, .66)], fill=GDD, outline=INKB, width=lw)
        for j in range(8):
            a = j * math.pi / 4; d.line([P(.5 + .17 * math.cos(a), .5 + .17 * math.sin(a)), P(.5 + .22 * math.cos(a), .5 + .22 * math.sin(a))], fill=GDD, width=lw)
    elif name == "pools":   # vasche collegate da tubi (sezione "balneologica"), senza figure
        for (x0, y0, x1, y1) in [(.06, .52, .42, .80), (.56, .40, .94, .66)]:
            d.rounded_rectangle([P(x0, y0), P(x1, y1)], S // 24, fill=(110, 160, 120, 255), outline=INKB, width=lw)
            for k2 in range(3): d.arc([P(x0 + .04 + k2 * .1, y0 + .06), P(x0 + .12 + k2 * .1, y0 + .12)], 0, 180, fill=(200, 230, 210, 255), width=max(2, lw // 2))
        d.line([P(.42, .62), P(.50, .62), P(.50, .52), P(.56, .52)], fill=BLU, width=lw * 3)
        d.line([P(.75, .40), P(.75, .14), P(.90, .14)], fill=BLU, width=lw * 3)
        d.line([P(.24, .52), P(.24, .26), P(.10, .26)], fill=BLU, width=lw * 3)
    elif name == "ducats":  # mucchio di monete d'oro generiche
        for j, (x, y) in enumerate([(.2, .62), (.38, .66), (.56, .62), (.74, .66), (.3, .50), (.48, .52), (.66, .50), (.4, .38), (.58, .38), (.5, .26)]):
            d.ellipse([P(x - .12, y - .07), P(x + .12, y + .07)], fill=GDD, outline=(150, 110, 40, 255), width=lw)
            d.ellipse([P(x - .06, y - .035), P(x + .06, y + .035)], outline=(170, 130, 50, 255), width=max(2, lw // 2))
    elif name == "uvlamp":  # lampada a luce ultravioletta sopra una firma
        d.rectangle([P(.14, .62), P(.86, .90)], fill=VEL, outline=VELD, width=lw)
        d.line([P(.22, .78), P(.34, .70), P(.44, .80), P(.56, .70), P(.70, .78)], fill=(150, 90, 220, 255), width=lw)
        d.polygon([P(.30, .14), P(.70, .14), P(.80, .28), P(.20, .28)], fill=(70, 70, 80, 255))
        d.polygon([P(.24, .28), P(.76, .28), P(.86, .62), P(.14, .62)], fill=(150, 90, 220, 90))
    elif name == "carbon14":  # campione di pergamena + "C14"
        d.rectangle([P(.10, .20), P(.60, .80)], fill=VEL, outline=VELD, width=lw)
        d.rectangle([P(.48, .30), P(.60, .40)], fill=(240, 240, 240, 255), outline=RDD, width=lw)
        d.line([P(.60, .35), P(.74, .35)], fill=RDD, width=lw)
        d.ellipse([P(.70, .22), P(.96, .48)], fill=(40, 60, 90, 255), outline=WHITE + (255,), width=lw)
        d.text(P(.83, .35), "C14", font=font(OSW, int(S * .09), 700), fill=WHITE + (255,), anchor="mm")
    elif name == "cipher":  # tabella di cifratura generica (lettere in griglia)
        d.rectangle([P(.08, .08), P(.92, .92)], fill=(232, 226, 208, 255), outline=INKB, width=lw)
        L = "ABCDEFGHILMNOPQRSTUVZ"
        f = font(TYPE, int(S * .08))
        for r_ in range(5):
            for c_ in range(5):
                d.text(P(.18 + c_ * .16, .18 + r_ * .16), L[(r_ * 3 + c_ * 2) % len(L)], font=f, fill=INKB, anchor="mm")
    elif name == "rudolf":  # corona imperiale stilizzata sopra un cuscino
        d.rounded_rectangle([P(.14, .64), P(.86, .86)], S // 20, fill=(150, 40, 40, 255))
        d.polygon([P(.24, .62), P(.24, .30), P(.38, .44), P(.5, .22), P(.62, .44), P(.76, .30), P(.76, .62)], fill=GDD, outline=(150, 110, 40, 255), width=lw)
        for x in (.24, .5, .76): d.ellipse([P(x - .04, .18 if x == .5 else .26), P(x + .04, .26 if x == .5 else .34)], fill=RDD)
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c38[k] = im
    return im

_prev_icon_38 = fx.icon
def _icon_38(name, size, color=None):
    if isinstance(name, str):
        m = spic38(name, size)
        if m is not None: return m
    return _prev_icon_38(name, size, color)
fx.icon = _icon_38

def cover_folder38(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 45, 0.6); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, w - 30, h - 30], outline=(120, 90, 50, 255), width=3)
    d.text((w / 2, h * .28), "FASCICOLO N. 038", font=font(TYPE, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .50), "IL LIBRO ILLEGGIBILE", font=font(SERIF, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .66), "PRAGA · ROMA · NEW YORK · YALE", font=font(TYPE, int(w * .042)), fill=(90, 70, 50, 255), anchor="mm")
    recon_label(d, w, h)
    return im
