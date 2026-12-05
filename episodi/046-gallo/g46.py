# Elementi grafici del caso 046 (il caso Gallo: Avola 1954 – ritrovamento 1961 – legge 481/1965 – revisione 1966).
# Tutto disegnato da codice: persone, luoghi, carceri e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "045-boscoreale"))
from bos import *
import bos, fx

WPL.update({"Avola": (15.13, 36.91), "Noto": (15.07, 36.89), "Siracusa": (15.29, 37.08), "Ragusa": (14.73, 36.93),
            "Ispica": (14.91, 36.79), "Catania": (15.09, 37.50), "Palermo": (13.36, 38.12), "Roma": (12.50, 41.90),
            "Ventotene": (13.43, 40.80), "Modica": (14.76, 36.86), "Palazzolo": (14.90, 37.06)})

INK6 = (40, 36, 34, 255); WOOD = (140, 100, 64, 255); WOODD = (90, 62, 40, 255)
STONE = (190, 178, 158, 255); STONED = (120, 110, 96, 255); PAP6 = (236, 226, 204, 255)
_c46 = {}

def spic46(name, size):
    k = (name, size)
    if k in _c46: return _c46[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 40)
    if name == "coppola":                 # berretto di stoffa (coppola), schema
        d.pieslice([P(.18, .3), P(.82, .82)], 180, 360, fill=(110, 96, 80, 255), outline=(60, 50, 40, 255), width=lw)
        d.polygon([P(.5, .56), P(.92, .56), P(.86, .66), P(.5, .64)], fill=(90, 78, 64, 255), outline=(60, 50, 40, 255))
        for j in range(4): d.line([P(.26 + j * .14, .4), P(.3 + j * .14, .55)], fill=(80, 70, 58, 255), width=max(1, lw // 2))
        d.ellipse([P(.47, .29), P(.53, .33)], fill=(60, 50, 40, 255))
    elif name == "notebook46":            # quaderno di scuola aperto con righe e una firma (schema)
        d.rectangle([P(.1, .2), P(.9, .82)], fill=(30, 60, 110, 255))
        d.rectangle([P(.13, .22), P(.49, .8)], fill=PAP6); d.rectangle([P(.51, .22), P(.87, .8)], fill=PAP6)
        for j in range(8):
            y = .3 + j * .06
            d.line([P(.16, y), P(.46, y)], fill=(150, 170, 200, 255), width=max(1, lw // 2)); d.line([P(.54, y), P(.84, y)], fill=(150, 170, 200, 255), width=max(1, lw // 2))
        for j in range(4):
            y = .29 + j * .12
            d.line([P(.56, y), P(.62, y - .03), P(.68, y), P(.74, y - .03), P(.8, y)], fill=INK6, width=lw)
        d.line([P(.18, .62), P(.24, .58), P(.3, .64), P(.38, .58), P(.44, .62)], fill=(150, 30, 30, 255), width=lw)
    elif name == "panopt":                # carcere a ferro di cavallo (pianta schematica, non in scala)
        d.ellipse([P(.06, .06), P(.94, .94)], fill=STONE, outline=STONED, width=lw * 2)
        d.ellipse([P(.26, .26), P(.74, .74)], fill=(120, 150, 90, 255), outline=STONED, width=lw)
        d.rectangle([P(.3, .74), P(.7, .96)], fill=STONE, outline=STONED, width=lw)
        for j in range(24):
            a = math.radians(-200 + j * (220 / 23)); r0, r1 = .26, .44
            d.line([P(.5 + r0 * math.cos(a), .5 + r0 * math.sin(a)), P(.5 + r1 * math.cos(a), .5 + r1 * math.sin(a))], fill=STONED, width=max(1, lw // 2))
        pts = [P(.5 + .07 * math.cos(math.radians(60 * j)), .5 + .07 * math.sin(math.radians(60 * j))) for j in range(6)]
        d.polygon(pts, fill=(220, 210, 190, 255), outline=STONED)
    elif name == "hexcity":               # pianta esagonale di una città (schema)
        pts = [P(.5 + .42 * math.cos(math.radians(60 * j + 30)), .5 + .42 * math.sin(math.radians(60 * j + 30))) for j in range(6)]
        d.polygon(pts, fill=(214, 200, 176, 255), outline=(90, 70, 50, 255), width=lw * 2)
        for j in range(-3, 4):
            d.line([P(.14, .5 + j * .09), P(.86, .5 + j * .09)], fill=(150, 130, 100, 255), width=max(1, lw // 2))
            d.line([P(.5 + j * .09, .12), P(.5 + j * .09, .88)], fill=(150, 130, 100, 255), width=max(1, lw // 2))
        for (x, y) in ((.5, .5), (.3, .3), (.7, .3), (.3, .7), (.7, .7)):
            d.rectangle([P(x - .05, y - .05), P(x + .05, y + .05)], fill=(230, 120, 80, 255), outline=(90, 70, 50, 255))
    elif name.startswith("lawy"):         # libro di legge con l'anno: lawy1965
        yr = name[4:]
        d.rectangle([P(.2, .12), P(.8, .88)], fill=(40, 70, 120, 255), outline=(20, 40, 80, 255), width=lw)
        d.rectangle([P(.26, .12), P(.3, .88)], fill=(30, 50, 90, 255))
        d.text(P(.55, .36), "LEGGE", font=font(OSW, int(S * .1), 700), fill=GOLD + (255,), anchor="mm")
        d.text(P(.55, .56), yr, font=font(OSW, int(S * .14), 700), fill=GOLD + (255,), anchor="mm")
    elif name == "twobro":                # due sagome di fratelli separati da un muretto (schema)
        d.rectangle([P(.46, .45), P(.54, .9)], fill=STONE, outline=STONED, width=lw)
        for x in (.24, .76):
            d.ellipse([P(x - .08, .3), P(x + .08, .46)], fill=(210, 200, 185, 255))
            d.rounded_rectangle([P(x - .13, .48), P(x + .13, .9)], radius=S * .05, fill=(150, 140, 125, 255))
        d.text(P(.24, .2), "PAOLO", font=font(OSW, int(S * .07), 700), fill=WHITE + (255,), anchor="mm")
        d.text(P(.76, .2), "SALVATORE", font=font(OSW, int(S * .07), 700), fill=WHITE + (255,), anchor="mm")
    elif name == "shepherd":              # sagoma di uomo con bastone e pecore (vagabondo nei campi, schema)
        d.ellipse([P(.18, .2), P(.3, .32)], fill=(210, 200, 185, 255))
        d.rounded_rectangle([P(.15, .33), P(.33, .7)], radius=S * .04, fill=(120, 110, 96, 255))
        d.line([P(.36, .22), P(.36, .9)], fill=WOOD, width=lw * 2)
        d.line([P(.2, .7), P(.18, .9)], fill=(120, 110, 96, 255), width=lw * 2); d.line([P(.28, .7), P(.3, .9)], fill=(120, 110, 96, 255), width=lw * 2)
        for (x, y) in ((.6, .7), (.8, .74)):
            d.ellipse([P(x - .1, y - .07), P(x + .1, y + .07)], fill=(235, 232, 225, 255), outline=(150, 150, 150, 255))
            d.ellipse([P(x + .07, y - .08), P(x + .13, y - .02)], fill=(70, 70, 70, 255))
            for dx in (-.06, .06): d.line([P(x + dx, y + .06), P(x + dx, y + .14)], fill=(70, 70, 70, 255), width=lw)
    elif name == "wheelchair_x":          # non usato
        return None
    elif name == "stonewall":             # muretto a secco di campagna (schema)
        for r in range(4):
            for c in range(6):
                x = .08 + c * .14 + (.07 if r % 2 else 0); y = .4 + r * .12
                if x + .13 <= .95: d.rounded_rectangle([P(x, y), P(x + .13, y + .11)], radius=S * .02, fill=STONE, outline=STONED, width=max(1, lw // 2))
    elif name == "drops":                 # tracce sul terreno, schema neutro (cerchi grigi con lente)
        d.rectangle([P(.06, .62), P(.94, .9)], fill=(150, 120, 80, 255))
        for (x, y, r) in ((.25, .72, .04), (.4, .78, .03), (.55, .7, .035), (.7, .8, .03)):
            d.ellipse([P(x - r, y - r * .6), P(x + r, y + r * .6)], fill=(90, 60, 50, 255))
        d.ellipse([P(.5, .14), P(.86, .5)], outline=WHITE + (255,), width=lw * 2)
        d.line([P(.56, .44), P(.44, .58)], fill=WHITE + (255,), width=lw * 3)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c46[k] = m
    return m

_prev_icon_46 = fx.icon
def _icon_46(name, size, color=None):
    if isinstance(name, str):
        m = spic46(name, size)
        if m is not None: return m
    return _prev_icon_46(name, size, color)
fx.icon = _icon_46

def cover_folder46(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 46, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 046", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL CASO GALLO\nIL «MORTO»\nCHE ERA VIVO", font=font(SERIF, int(w * 0.075), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "AVOLA · 1954-1966", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
