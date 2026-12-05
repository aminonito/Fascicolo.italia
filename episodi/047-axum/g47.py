# Elementi grafici del caso 047 (la stele/obelisco di Axum: Axum IV sec. – Roma 1937 – trattato 1947 – ritorno 2005 – rierezione 2008).
# Tutto disegnato da codice: stele, aerei, navi, persone e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo, nessuna bandiera.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "046-gallo"))
from g46 import *
import g46, fx

WPL.update({"Axum": (38.72, 14.13), "Massaua": (39.45, 15.61), "Napoli": (14.27, 40.85), "Roma": (12.50, 41.90),
            "Addis Abeba": (38.75, 9.03), "Bengasi": (20.07, 32.12), "Adulis": (39.65, 15.27), "Asmara": (38.93, 15.33),
            "Fiumicino": (12.25, 41.80), "Il Cairo": (31.24, 30.04), "Parigi": (2.35, 48.86)})

GRAN = (150, 140, 128, 255); GRAND = (96, 88, 80, 255); GRANL = (186, 176, 162, 255)
STEEL = (120, 128, 140, 255); STEELD = (70, 76, 86, 255)
_c47 = {}

def _stele(d, P, x0, x1, y0, y1, lw, floors=9, col=GRAN, dcol=GRAND, top=True):
    """stele aksumita stilizzata: finestre finte a piani, porta finta in basso, sommità arrotondata"""
    w = x1 - x0
    if top:
        d.pieslice([P(x0, y0 - w * .5), P(x1, y0 + w * .5)], 180, 360, fill=col, outline=dcol, width=lw)
    d.rectangle([P(x0, y0), P(x1, y1)], fill=col, outline=dcol, width=lw)
    h = (y1 - y0)
    for k in range(floors):
        y = y0 + h * (0.06 + k * 0.82 / floors)
        d.line([P(x0, y), P(x1, y)], fill=dcol, width=max(1, lw // 2))
        if k < floors - 1:
            for j in range(2):
                xx = x0 + w * (0.22 + j * 0.38)
                d.rectangle([P(xx, y + h * .02), P(xx + w * .2, y + h * .06)], fill=dcol)
    d.rectangle([P(x0 + w * .3, y1 - h * .09), P(x1 - w * .3, y1)], fill=dcol)
    d.ellipse([P(x0 + w * .58, y1 - h * .055), P(x0 + w * .64, y1 - h * .045)], fill=GOLD + (255,))

def spic47(name, size):
    k = (name, size)
    if k in _c47: return _c47[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    if name == "obelisk":                  # la stele in piedi (schema)
        d.rectangle([P(.3, .92), P(.7, .97)], fill=STONED)
        _stele(d, P, .41, .59, .1, .92, lw)
    elif name == "obelisk_big":            # stele grande con omino per la scala
        d.rectangle([P(.2, .93), P(.8, .97)], fill=STONED)
        _stele(d, P, .43, .57, .05, .93, lw, floors=10)
        d.ellipse([P(.69, .86), P(.71, .88)], fill=(210, 200, 185, 255)); d.line([P(.7, .88), P(.7, .92)], fill=(210, 200, 185, 255), width=lw)
        d.text(P(.73, .9), "1,7 m", font=font(COURR, int(S * .035)), fill=WHITE + (255,), anchor="lm")
    elif name == "obelisk_pieces":         # la stele a terra in tre blocchi (schema)
        d.rectangle([P(.04, .78), P(.96, .82)], fill=STONED)
        for j, (x0, x1) in enumerate(((.06, .34), (.37, .64), (.67, .94))):
            d.rectangle([P(x0, .62), P(x1, .78)], fill=GRAN, outline=GRAND, width=lw)
            for q in range(3): d.line([P(x0 + (x1 - x0) * (q + 1) / 4, .62), P(x0 + (x1 - x0) * (q + 1) / 4, .78)], fill=GRAND, width=max(1, lw // 2))
            d.text(P((x0 + x1) / 2, .54), str(j + 1), font=font(OSW, int(S * .09), 700), fill=GOLD + (255,), anchor="mm")
    elif name == "obelisk_rome":           # stele in una piazza con edificio dietro (schema)
        d.rectangle([P(.04, .4), P(.96, .88)], fill=(170, 150, 120, 255), outline=(110, 96, 76, 255), width=lw)
        for r in range(3):
            for c in range(9):
                d.rectangle([P(.08 + c * .1, .46 + r * .13), P(.13 + c * .1, .55 + r * .13)], fill=(90, 80, 66, 255))
        d.rectangle([P(0, .88), P(1, .96)], fill=(120, 116, 110, 255))
        _stele(d, P, .44, .56, .1, .9, lw, floors=8)
    elif name == "stelefield":             # campo delle stele (schema)
        d.rectangle([P(0, .86), P(1, .94)], fill=(150, 120, 80, 255))
        for (x, h, w) in ((.1, .45, .08), (.26, .7, .1), (.45, .82, .11), (.64, .6, .09), (.8, .38, .07)):
            _stele(d, P, x, x + w, .86 - h, .86, max(1, lw // 2), floors=max(3, int(h * 11)))
        d.rectangle([P(.04, .8), P(.95, .86)], fill=GRANL, outline=GRAND)
    elif name == "plane":                  # grande aereo da carico (generico, senza scritte)
        d.polygon([P(.06, .5), P(.86, .44), P(.96, .5), P(.86, .56), P(.1, .56)], fill=(214, 218, 224, 255), outline=STEELD)
        d.polygon([P(.4, .5), P(.62, .5), P(.38, .16), P(.3, .16)], fill=(190, 196, 204, 255), outline=STEELD)
        d.polygon([P(.4, .54), P(.62, .54), P(.38, .86), P(.3, .86)], fill=(170, 176, 186, 255), outline=STEELD)
        d.polygon([P(.08, .5), P(.16, .5), P(.1, .3), P(.05, .3)], fill=(190, 196, 204, 255), outline=STEELD)
        for (x, y) in ((.34, .26), (.36, .34), (.34, .74), (.36, .66)):
            d.ellipse([P(x - .03, y - .025), P(x + .03, y + .025)], fill=STEELD)
        for j in range(8): d.ellipse([P(.6 + j * .03, .47), P(.615 + j * .03, .485)], fill=(60, 90, 130, 255))
    elif name == "plane_cargo":            # aereo con la stele dentro (sezione schematica)
        d.rounded_rectangle([P(.06, .34), P(.94, .7)], radius=S * .14, fill=(214, 218, 224, 255), outline=STEELD, width=lw)
        d.rectangle([P(.18, .46), P(.8, .62)], fill=(60, 64, 70, 255))
        d.rectangle([P(.22, .5), P(.76, .6)], fill=GRAN, outline=GRAND, width=lw)
        for j in range(5): d.line([P(.3 + j * .1, .5), P(.3 + j * .1, .6)], fill=GRAND, width=max(1, lw // 2))
        d.ellipse([P(.08, .44), P(.16, .52)], fill=(60, 90, 130, 255))
        d.text(P(.5, .8), "SEZIONE · SCHEMA", font=font(COURR, int(S * .05)), fill=WHITE + (255,), anchor="mm")
    elif name == "truck":                  # camion con un blocco di pietra (schema)
        d.rectangle([P(.08, .48), P(.7, .66)], fill=(110, 100, 70, 255), outline=(60, 54, 40, 255), width=lw)
        d.rectangle([P(.12, .38), P(.66, .48)], fill=GRAN, outline=GRAND, width=lw)
        d.polygon([P(.7, .66), P(.7, .4), P(.82, .4), P(.92, .52), P(.92, .66)], fill=(130, 120, 84, 255), outline=(60, 54, 40, 255))
        d.polygon([P(.74, .44), P(.81, .44), P(.88, .52), P(.74, .52)], fill=(160, 190, 210, 255))
        for x in (.2, .34, .56, .82): d.ellipse([P(x - .06, .6), P(x + .06, .72)], fill=(40, 40, 40, 255))
    elif name == "steamer":                # piroscafo (schema)
        d.rectangle([P(0, .7), P(1, 1)], fill=(40, 70, 100, 255))
        d.polygon([P(.06, .56), P(.94, .56), P(.84, .74), P(.14, .74)], fill=(60, 56, 54, 255))
        d.rectangle([P(.3, .44), P(.7, .56)], fill=(220, 214, 200, 255))
        d.rectangle([P(.44, .26), P(.52, .44)], fill=(170, 60, 50, 255)); d.rectangle([P(.44, .26), P(.52, .3)], fill=(30, 30, 30, 255))
        d.rectangle([P(.14, .48), P(.26, .56)], fill=GRAN, outline=GRAND)
        for j in range(4): d.ellipse([P(.34 + j * .09, .48), P(.38 + j * .09, .52)], fill=(60, 90, 130, 255))
    elif name == "lightning":              # nuvola con fulmine sopra una punta di pietra
        d.ellipse([P(.15, .12), P(.55, .42)], fill=(110, 116, 128, 255)); d.ellipse([P(.4, .06), P(.85, .4)], fill=(130, 136, 148, 255))
        d.rectangle([P(.2, .26), P(.8, .4)], fill=(120, 126, 138, 255))
        d.polygon([P(.52, .4), P(.42, .62), P(.52, .62), P(.44, .84), P(.64, .56), P(.54, .56), P(.62, .4)], fill=(250, 220, 80, 255))
        d.pieslice([P(.4, .78), P(.6, .98)], 180, 360, fill=GRAN, outline=GRAND, width=lw); d.rectangle([P(.4, .88), P(.6, 1)], fill=GRAN)
    elif name == "towercrane":             # torre d'acciaio con carroponte e blocco (schema del cantiere)
        for x in (.22, .78):
            d.line([P(x, .1), P(x, .94)], fill=STEEL, width=lw * 2)
        for j in range(8):
            y = .14 + j * .1
            d.line([P(.22, y), P(.78, y + .1)], fill=STEELD, width=max(1, lw // 2)); d.line([P(.78, y), P(.22, y + .1)], fill=STEELD, width=max(1, lw // 2))
        d.rectangle([P(.14, .06), P(.86, .12)], fill=(230, 180, 40, 255))
        d.line([P(.5, .12), P(.5, .3)], fill=(30, 30, 30, 255), width=lw)
        d.rectangle([P(.44, .3), P(.56, .56)], fill=GRAN, outline=GRAND, width=lw)
        d.rectangle([P(.44, .62), P(.56, .94)], fill=GRAN, outline=GRAND, width=lw)
    elif name == "runway":                 # pista d'aeroporto in altopiano (schema)
        d.polygon([P(0, .5), P(.2, .3), P(.35, .45), P(.55, .22), P(.75, .42), P(1, .3), P(1, .6), P(0, .6)], fill=(120, 104, 80, 255))
        d.polygon([P(.1, .95), P(.9, .95), P(.62, .6), P(.38, .6)], fill=(70, 72, 76, 255))
        for j in range(5):
            y0 = .62 + j * .07; y1 = y0 + .04; u0 = (y0 - .6) / .35; u1 = (y1 - .6) / .35
            d.polygon([P(.5 - .006 - .01 * u0, y0), P(.5 + .006 + .01 * u0, y0), P(.5 + .006 + .01 * u1, y1), P(.5 - .006 - .01 * u1, y1)], fill=WHITE + (255,))
        d.text(P(.5, .14), "2.200 m", font=font(OSW, int(S * .08), 700), fill=GOLD + (255,), anchor="mm")
    elif name == "highland":               # altopiano con montagne (schema)
        d.polygon([P(0, .8), P(.15, .5), P(.3, .62), P(.48, .3), P(.66, .55), P(.8, .42), P(1, .7), P(1, .9), P(0, .9)], fill=(130, 112, 84, 255))
        d.polygon([P(.48, .3), P(.42, .4), P(.54, .4)], fill=(230, 226, 220, 255))
        d.line([P(0, .9), P(1, .9)], fill=(90, 76, 56, 255), width=lw)
    elif name == "treaty1947":             # trattato con sigilli (schema)
        d.rectangle([P(.2, .08), P(.8, .92)], fill=PAP6, outline=(120, 100, 70, 255), width=lw)
        d.text(P(.5, .18), "TRATTATO", font=font(OSW, int(S * .07), 700), fill=INK6, anchor="mm")
        d.text(P(.5, .28), "1947", font=font(OSW, int(S * .1), 700), fill=(150, 30, 30, 255), anchor="mm")
        for j in range(6): d.line([P(.28, .4 + j * .06), P(.72, .4 + j * .06)], fill=(150, 140, 120, 255), width=max(1, lw // 2))
        d.text(P(.5, .78), "ART. 37", font=font(OSW, int(S * .07), 700), fill=INK6, anchor="mm")
        for x in (.32, .68): d.ellipse([P(x - .06, .82), P(x + .06, .94)], fill=(170, 40, 40, 255))
    elif name == "coinax":                 # moneta antica generica (disco e mezzaluna / croce), schema
        d.ellipse([P(.12, .12), P(.88, .88)], fill=(210, 170, 70, 255), outline=(140, 100, 30, 255), width=lw * 2)
        d.ellipse([P(.22, .22), P(.78, .78)], outline=(160, 120, 40, 255), width=lw)
        d.ellipse([P(.42, .3), P(.58, .46)], fill=(160, 120, 40, 255))
        d.arc([P(.36, .34), P(.64, .62)], 20, 160, fill=(160, 120, 40, 255), width=lw * 2)
        d.line([P(.5, .54), P(.5, .72)], fill=(160, 120, 40, 255), width=lw); d.line([P(.42, .63), P(.58, .63)], fill=(160, 120, 40, 255), width=lw)
    elif name == "kevlar":                 # barre in fibra aramidica tra due blocchi (schema)
        d.rectangle([P(.2, .06), P(.8, .44)], fill=GRAN, outline=GRAND, width=lw)
        d.rectangle([P(.2, .56), P(.8, .94)], fill=GRAN, outline=GRAND, width=lw)
        for x in (.3, .43, .57, .7): d.rectangle([P(x - .015, .26), P(x + .015, .74)], fill=(240, 200, 40, 255))
    elif name == "steelrods":              # blocco di pietra con barre d'acciaio dentro (sezione schematica)
        d.rectangle([P(.15, .12), P(.85, .88)], fill=GRANL, outline=GRAND, width=lw)
        for x in (.32, .5, .68): d.rectangle([P(x - .02, .16), P(x + .02, .84)], fill=STEEL, outline=STEELD)
        d.rectangle([P(.15, .48), P(.85, .52)], fill=(170, 170, 170, 255))
        d.text(P(.5, .95), "SEZIONE", font=font(COURR, int(S * .05)), fill=WHITE + (255,), anchor="mm")
    elif name == "lionstatue":             # basamento con statua stilizzata (generica, nessun dettaglio)
        d.rectangle([P(.3, .62), P(.7, .92)], fill=(120, 110, 96, 255), outline=(70, 64, 56, 255), width=lw)
        d.ellipse([P(.3, .32), P(.68, .58)], fill=(150, 110, 50, 255))
        d.ellipse([P(.56, .2), P(.76, .4)], fill=(150, 110, 50, 255))
        d.rectangle([P(.34, .5), P(.4, .62)], fill=(150, 110, 50, 255)); d.rectangle([P(.58, .5), P(.64, .62)], fill=(150, 110, 50, 255))
    elif name == "hospital":               # edificio con H (schema)
        d.rectangle([P(.12, .3), P(.88, .9)], fill=(220, 214, 204, 255), outline=(120, 110, 96, 255), width=lw)
        d.rectangle([P(.38, .12), P(.62, .3)], fill=(220, 214, 204, 255), outline=(120, 110, 96, 255), width=lw)
        d.text(P(.5, .21), "H", font=font(OSW, int(S * .13), 700), fill=(40, 80, 160, 255), anchor="mm")
        for r in range(2):
            for c in range(4): d.rectangle([P(.18 + c * .18, .4 + r * .2), P(.28 + c * .18, .52 + r * .2)], fill=(90, 120, 160, 255))
    elif name == "ball":                   # pallone (schema)
        d.ellipse([P(.15, .15), P(.85, .85)], fill=WHITE + (255,), outline=(40, 40, 40, 255), width=lw)
        pts = [P(.5 + .14 * math.cos(math.radians(90 + 72 * j)), .5 - .14 * math.sin(math.radians(90 + 72 * j))) for j in range(5)]
        d.polygon(pts, fill=(30, 30, 30, 255))
    elif name == "ark":                    # chiesa stilizzata con cupola (schema, nessun oggetto sacro)
        d.rectangle([P(.2, .45), P(.8, .9)], fill=(200, 190, 170, 255), outline=(110, 100, 86, 255), width=lw)
        d.pieslice([P(.34, .26), P(.66, .64)], 180, 360, fill=(140, 150, 120, 255))
        d.rectangle([P(.44, .66), P(.56, .9)], fill=(90, 70, 50, 255))
    elif name == "sundisk":                # disco e mezzaluna (simbolo inciso, schema)
        d.ellipse([P(.32, .2), P(.68, .56)], fill=GOLD + (255,))
        d.arc([P(.22, .3), P(.78, .86)], 200, 340, fill=GOLD + (255,), width=lw * 3)
    elif name == "port":                   # porto con gru e nave (schema)
        d.rectangle([P(0, .7), P(1, 1)], fill=(40, 70, 100, 255)); d.rectangle([P(0, .6), P(.45, .72)], fill=(150, 140, 120, 255))
        d.line([P(.2, .6), P(.2, .2)], fill=STEEL, width=lw * 2); d.line([P(.2, .22), P(.5, .3)], fill=STEEL, width=lw)
        d.line([P(.5, .3), P(.5, .5)], fill=(30, 30, 30, 255), width=max(1, lw // 2))
        d.polygon([P(.5, .62), P(.95, .62), P(.88, .74), P(.56, .74)], fill=(60, 56, 54, 255)); d.rectangle([P(.66, .52), P(.8, .62)], fill=(220, 214, 200, 255))
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c47[k] = m
    return m

_prev_icon_47 = fx.icon
def _icon_47(name, size, color=None):
    if isinstance(name, str):
        m = spic47(name, size)
        if m is not None: return m
    return _prev_icon_47(name, size, color)
fx.icon = _icon_47
import pon
pon.icon = _icon_47

def cover_folder47(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 47, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 047", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA STELE\nDI AXUM\nROMA › AXUM", font=font(SERIF, int(w * 0.075), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "1937 · 1947 · 2005 · 2008", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
