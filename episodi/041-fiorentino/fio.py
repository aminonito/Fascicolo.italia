# Elementi grafici del caso 041 (il diamante Fiorentino: Medici, Asburgo, Svizzera, Canada).
# Tutto disegnato da codice: il diamante e i gioielli sono SCHEMI stilizzati, non riproduzioni delle pietre reali. Nessuna foto, nessun logo, nessuno stemma.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "040-meucci"))
from mcc import *
import mcc, fx

WPL.update({"Firenze": (11.25, 43.77), "Vienna": (16.37, 48.21), "Prangins": (6.25, 46.40), "Funchal": (-16.91, 32.65),
            "Bruxelles": (4.35, 50.85), "Québec": (-71.21, 46.81), "New York": (-74.0, 40.71), "Lisbona": (-9.14, 38.72),
            "Budapest": (19.04, 47.50), "Ginevra": (6.14, 46.20), "Eckartsau": (16.80, 48.15), "Madrid": (-3.70, 40.42),
            "Parigi": (2.35, 48.86), "Venezia": (12.33, 45.44), "Roma": (12.50, 41.90), "Nancy": (6.18, 48.69)})

INK = (40, 36, 34, 255); YEL = (238, 200, 60, 255); YEL2 = (200, 150, 30, 255); YEL3 = (255, 236, 140, 255)
_c41 = {}

def spic41(name, size):
    k = (name, size)
    if k in _c41: return _c41[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 45)
    if name == "florentiner":    # pietra gialla a nove lati, faccette stilizzate (SCHEMA, non la pietra reale)
        cx, cy, r = .5, .52, .40
        pts = [(cx + r * math.cos(math.radians(-90 + j * 40)) * (1.0 if j % 2 else .94), cy + r * math.sin(math.radians(-90 + j * 40)) * (1.0 if j % 2 else .94)) for j in range(9)]
        d.polygon([P(x, y) for x, y in pts], fill=YEL, outline=YEL2)
        inner = [(cx + (x - cx) * .55, cy + (y - cy) * .55) for x, y in pts]
        d.polygon([P(x, y) for x, y in inner], fill=YEL3, outline=YEL2)
        for j in range(9):
            a_, b_ = pts[j], pts[(j + 1) % 9]; c_ = inner[j]
            d.line([P(*a_), P(*c_)], fill=YEL2, width=lw); d.line([P(*b_), P(*c_)], fill=YEL2, width=lw)
            if j % 2: d.polygon([P(*a_), P(*b_), P(*inner[(j + 1) % 9]), P(*c_)], fill=(250, 214, 90, 255), outline=YEL2)
        d.line([P(*inner[0]), P(cx, cy)], fill=YEL2, width=lw); d.line([P(*inner[4]), P(cx, cy)], fill=YEL2, width=lw); d.line([P(*inner[7]), P(cx, cy)], fill=YEL2, width=lw)
        d.polygon([P(.36, .3), P(.44, .26), P(.42, .36)], fill=(255, 255, 240, 230))
    elif name == "cardsuitcase":  # valigia semplice (cartone o cuoio: le fonti non coincidono)
        d.rounded_rectangle([P(.1, .32), P(.9, .86)], S // 30, fill=(170, 130, 85, 255), outline=(110, 80, 50, 255), width=lw)
        d.rounded_rectangle([P(.38, .18), P(.62, .34)], S // 40, outline=(110, 80, 50, 255), width=lw * 2)
        d.line([P(.1, .5), P(.9, .5)], fill=(110, 80, 50, 255), width=lw)
        for x in (.3, .7): d.rectangle([P(x - .04, .46), P(x + .04, .54)], fill=(200, 180, 120, 255))
    elif name == "vault":         # porta blindata di un caveau (schema generico, nessuna banca reale)
        d.rectangle([P(.04, .06), P(.96, .94)], fill=(110, 115, 122, 255), outline=(70, 72, 78, 255), width=lw)
        d.ellipse([P(.16, .14), P(.84, .82)], fill=(160, 165, 172, 255), outline=(80, 82, 88, 255), width=lw * 2)
        d.ellipse([P(.38, .36), P(.62, .6)], fill=(90, 92, 98, 255))
        for j in range(6):
            a = math.radians(j * 60); d.line([P(.5, .48), P(.5 + .2 * math.cos(a), .48 + .2 * math.sin(a))], fill=(60, 62, 68, 255), width=lw * 2)
        d.rectangle([P(.86, .4), P(.94, .56)], fill=(70, 72, 78, 255))
    elif name == "pact":          # documento sigillato 1737 (ricostruzione generica)
        d.rectangle([P(.18, .06), P(.82, .94)], fill=(236, 226, 200, 255), outline=(150, 140, 120, 255), width=lw)
        d.text(P(.5, .16), "1737", font=font(SERIF, int(S * .1), 700), fill=INK, anchor="mm")
        for j in range(6): d.line([P(.26, .3 + j * .07), P(.74, .3 + j * .07)], fill=(120, 110, 100, 255), width=lw)
        d.ellipse([P(.42, .74), P(.62, .92)], fill=(170, 40, 35, 255))
    elif name == "spilla":        # spilla da cappello con pietra gialla (schema)
        d.line([P(.2, .9), P(.62, .36)], fill=(180, 180, 186, 255), width=lw * 2)
        d.ellipse([P(.46, .1), P(.9, .54)], fill=YEL, outline=YEL2, width=lw)
        for j in range(8):
            a = math.radians(j * 45); d.ellipse([P(.68 + .26 * math.cos(a) - .03, .32 + .26 * math.sin(a) - .03), P(.68 + .26 * math.cos(a) + .03, .32 + .26 * math.sin(a) + .03)], fill=(235, 235, 245, 255))
    elif name == "photo1918":     # foto in bianco e nero (schema: cornice con pietra grigia)
        d.rectangle([P(.12, .12), P(.88, .88)], fill=(235, 235, 230, 255), outline=(120, 120, 120, 255), width=lw)
        d.rectangle([P(.2, .2), P(.8, .72)], fill=(70, 70, 72, 255))
        d.ellipse([P(.36, .3), P(.64, .62)], fill=(170, 170, 170, 255), outline=(220, 220, 220, 255), width=lw)
        d.text(P(.5, .8), "1918", font=font(TYPE, int(S * .08)), fill=(60, 60, 60, 255), anchor="mm")
    elif name == "scaleweigh":    # bilancina da gioielliere
        d.line([P(.5, .14), P(.5, .82)], fill=(150, 150, 156, 255), width=lw * 2)
        d.line([P(.16, .3), P(.84, .3)], fill=(150, 150, 156, 255), width=lw * 2)
        for x in (.22, .78):
            d.line([P(x - .06, .3), P(x - .1, .56)], fill=(150, 150, 156, 255), width=lw); d.line([P(x + .06, .3), P(x + .1, .56)], fill=(150, 150, 156, 255), width=lw)
            d.chord([P(x - .14, .48), P(x + .14, .64)], 0, 180, fill=(200, 200, 206, 255))
        d.polygon([P(.72, .42), P(.84, .42), P(.78, .5)], fill=YEL)
        d.rectangle([P(.3, .82), P(.7, .9)], fill=(110, 80, 50, 255))
    elif name == "fleece":        # medaglia generica con montone stilizzato (schema, nessuna insegna reale)
        d.ellipse([P(.18, .2), P(.82, .84)], fill=(214, 172, 70, 255), outline=(150, 110, 40, 255), width=lw * 2)
        for j in range(14):
            a = math.radians(j * 360 / 14); d.ellipse([P(.5 + .3 * math.cos(a) - .025, .52 + .3 * math.sin(a) - .025), P(.5 + .3 * math.cos(a) + .025, .52 + .3 * math.sin(a) + .025)], fill=(240, 240, 250, 255))
        d.ellipse([P(.36, .42), P(.64, .62)], fill=(240, 225, 180, 255))
        d.ellipse([P(.6, .38), P(.7, .48)], fill=(240, 225, 180, 255))
    elif name == "calendar":      # foglio di calendario vuoto (la data è nell'etichetta)
        d.rounded_rectangle([P(.12, .14), P(.88, .9)], S // 30, fill=(236, 228, 208, 255), outline=(150, 140, 120, 255), width=lw)
        d.rectangle([P(.12, .14), P(.88, .32)], fill=(200, 55, 45, 255))
        for x in (.3, .7): d.rounded_rectangle([P(x - .03, .06), P(x + .03, .22)], S // 80, fill=(90, 90, 96, 255))
        for r_ in range(3):
            for c_ in range(4): d.rectangle([P(.2 + c_ * .16, .42 + r_ * .15), P(.3 + c_ * .16, .5 + r_ * .15)], fill=(190, 180, 160, 255))
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c41[k] = im
    return im

_prev_icon_41 = fx.icon
def _icon_41(name, size, color=None):
    if isinstance(name, str):
        m = spic41(name, size)
        if m is not None: return m
    return _prev_icon_41(name, size, color)
fx.icon = _icon_41

def cover_folder41(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 41, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 041", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL DIAMANTE\nSPARITO\nPER 100 ANNI", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "FIRENZE · VIENNA · QUÉBEC", font=font(TYPE, int(w * 0.045)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
