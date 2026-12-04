# Elementi grafici del caso 045 (il tesoro di Boscoreale, 1895: dalla villa della Pisanella al Louvre).
# Tutto disegnato da codice: argenti, monete, ville e persone sono SCHEMI stilizzati, non riproduzioni delle opere. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "044-oro"))
from azz import *
import azz, fx

WPL.update({"Boscoreale": (14.48, 40.77), "Pompei": (14.49, 40.75), "Napoli": (14.27, 40.85), "Parigi": (2.35, 48.86),
            "Roma": (12.50, 41.90), "New York": (-74.0, 40.71), "Londra": (-0.13, 51.51), "Mariemont": (4.23, 50.47), "Vesuvio": (14.43, 40.82)})

SILV = (205, 210, 218, 255); SILVD = (130, 136, 146, 255); SILVL = (238, 240, 245, 255)
GOLDC = (232, 184, 60, 255); GOLDD = (170, 120, 30, 255)
TERRA = (176, 96, 60, 255); TERRAD = (120, 60, 36, 255); ASH = (110, 104, 100, 255)
INK5 = (40, 36, 34, 255)
_c45 = {}

def _cup(d, P, x, y, w, h, lw, skel=False):
    # coppa d'argento a due anse (schema generico)
    d.polygon([P(x, y), P(x + w, y), P(x + w * .86, y + h), P(x + w * .14, y + h)], fill=SILV, outline=SILVD)
    d.rectangle([P(x + w * .42, y + h), P(x + w * .58, y + h * 1.25)], fill=SILVD)
    d.ellipse([P(x + w * .2, y + h * 1.2), P(x + w * .8, y + h * 1.36)], fill=SILV, outline=SILVD)
    for s in (-1, 1):
        cx = x + (w if s > 0 else 0)
        d.arc([P(cx - w * .16, y + h * .1), P(cx + w * .16, y + h * .6)], (270 if s > 0 else 90), (90 if s > 0 else 270), fill=SILVD, width=lw)
    d.line([P(x + w * .04, y + h * .08), P(x + w * .96, y + h * .08)], fill=SILVL, width=lw)
    if skel:   # sagome di scheletri stilizzati (decorazione: schema)
        for j in range(3):
            cx = x + w * (.25 + j * .25); cy = y + h * .45
            d.ellipse([P(cx - w * .04, cy - h * .2), P(cx + w * .04, cy - h * .08)], outline=INK5, width=max(1, lw // 2))
            d.line([P(cx, cy - h * .08), P(cx, cy + h * .2)], fill=INK5, width=max(1, lw // 2))
            for r in range(3): d.line([P(cx - w * .04, cy - h * .02 + r * h * .06), P(cx + w * .04, cy - h * .02 + r * h * .06)], fill=INK5, width=max(1, lw // 3))
            d.line([P(cx, cy + h * .2), P(cx - w * .04, cy + h * .4)], fill=INK5, width=max(1, lw // 2)); d.line([P(cx, cy + h * .2), P(cx + w * .04, cy + h * .4)], fill=INK5, width=max(1, lw // 2))

def _coin(d, P, x, y, r, lw):
    d.ellipse([P(x - r, y - r * .55), P(x + r, y + r * .55)], fill=GOLDC, outline=GOLDD, width=max(1, lw // 2))

def spic45(name, size):
    k = (name, size)
    if k in _c45: return _c45[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 45)
    if name == "cupskel":                # coppa con scheletri (schema, non l'opera)
        _cup(d, P, .2, .22, .6, .42, lw, skel=True)
    elif name == "cup45":                # coppa d'argento generica
        _cup(d, P, .2, .24, .6, .42, lw)
    elif name == "silverset":            # servizio d'argento: coppe, piatto, brocca (schema)
        d.ellipse([P(.08, .62), P(.92, .86)], fill=SILV, outline=SILVD, width=lw)
        d.ellipse([P(.2, .67), P(.8, .81)], outline=SILVD, width=lw)
        _cup(d, P, .1, .3, .3, .22, lw); _cup(d, P, .58, .3, .3, .22, lw)
        d.polygon([P(.44, .58), P(.56, .58), P(.6, .3), P(.52, .18), P(.46, .18), P(.4, .3)], fill=SILV, outline=SILVD)
        d.line([P(.6, .3), P(.66, .4)], fill=SILVD, width=lw)
    elif name == "aurei":                # mucchio di monete d'oro con sacchetto (schema)
        d.polygon([P(.14, .86), P(.2, .4), P(.34, .3), P(.48, .4), P(.52, .86)], fill=(130, 90, 50, 255), outline=(80, 56, 30, 255))
        d.line([P(.24, .34), P(.44, .34)], fill=(80, 56, 30, 255), width=lw)
        for r_ in range(4):
            for j in range(5 - r_):
                _coin(d, P, .5 + j * .09 + r_ * .045, .84 - r_ * .07, .07, lw)
    elif name == "coin45":               # una moneta d'oro grande (testa generica, non una moneta reale)
        d.ellipse([P(.15, .15), P(.85, .85)], fill=GOLDC, outline=GOLDD, width=lw * 2)
        d.ellipse([P(.22, .22), P(.78, .78)], outline=GOLDD, width=lw)
        d.ellipse([P(.38, .3), P(.62, .56)], fill=GOLDD)
        d.rectangle([P(.42, .54), P(.58, .7)], fill=GOLDD)
        d.text(P(.5, .76), "AVR", font=font(OSW, int(S * .07), 700), fill=GOLDD, anchor="mm")
    elif name == "vesuvio":              # vulcano con pennacchio (schema)
        d.polygon([P(.02, .9), P(.36, .4), P(.46, .44), P(.56, .38), P(.98, .9)], fill=(96, 86, 80, 255))
        for j, (x, y, r) in enumerate(((.46, .3, .1), (.38, .18, .12), (.56, .14, .13), (.46, .05, .1))):
            d.ellipse([P(x - r, y - r * .8), P(x + r, y + r * .8)], fill=(150, 144, 140, 230))
        d.polygon([P(.42, .4), P(.5, .4), P(.47, .46)], fill=(220, 80, 40, 255))
        d.line([P(0, .92), P(1, .92)], fill=ASH, width=lw * 2)
    elif name == "villa45":              # villa rustica romana (schema generico, non la villa reale)
        d.rectangle([P(.1, .42), P(.9, .84)], fill=(214, 196, 160, 255), outline=(140, 120, 90, 255), width=lw)
        d.polygon([P(.06, .44), P(.5, .24), P(.94, .44)], fill=TERRA)
        d.rectangle([P(.42, .6), P(.58, .84)], fill=(90, 70, 50, 255))
        for x in (.18, .3, .66, .78): d.rectangle([P(x, .52), P(x + .06, .62)], fill=(90, 70, 50, 255))
        for j in range(5):
            x = .08 + j * .2
            d.line([P(x, .9), P(x + .04, .84)], fill=(80, 120, 60, 255), width=lw)
            d.ellipse([P(x - .02, .82), P(x + .08, .9)], fill=(90, 50, 110, 255))
    elif name == "dolia":                # grandi giare per il vino interrate (schema)
        d.rectangle([P(.04, .5), P(.96, .9)], fill=(120, 100, 80, 255))
        for j in range(4):
            x = .16 + j * .23
            d.ellipse([P(x - .1, .3), P(x + .1, .78)], fill=TERRA, outline=TERRAD, width=lw)
            d.ellipse([P(x - .05, .28), P(x + .05, .34)], fill=(60, 40, 30, 255))
    elif name == "cistern":              # vasca del vino con il tesoro sepolto dalla cenere (schema)
        d.rectangle([P(.06, .2), P(.94, .5)], fill=(150, 144, 140, 255))
        for j in range(14):
            d.ellipse([P(.08 + (j * .37) % .8, .22 + (j * .13) % .24), P(.12 + (j * .37) % .8, .26 + (j * .13) % .24)], fill=ASH)
        d.rectangle([P(.12, .5), P(.88, .9)], fill=(70, 60, 54, 255), outline=(40, 34, 30, 255), width=lw)
        _cup(d, P, .2, .6, .22, .14, lw)
        for j in range(5): _coin(d, P, .52 + j * .07, .82, .05, lw)
        d.polygon([P(.56, .74), P(.82, .74), P(.78, .64), P(.6, .64)], fill=SILV, outline=SILVD)
    elif name == "lantern":              # lanterna (notte)
        d.line([P(.5, .06), P(.5, .16)], fill=(90, 90, 96, 255), width=lw)
        d.arc([P(.4, .04), P(.6, .2)], 180, 360, fill=(90, 90, 96, 255), width=lw)
        d.rectangle([P(.32, .18), P(.68, .24)], fill=(60, 56, 50, 255))
        d.polygon([P(.34, .24), P(.66, .24), P(.62, .74), P(.38, .74)], fill=(250, 210, 110, 255), outline=(60, 56, 50, 255))
        d.ellipse([P(.44, .4), P(.56, .58)], fill=(255, 240, 180, 255))
        d.rectangle([P(.3, .74), P(.7, .82)], fill=(60, 56, 50, 255))
    elif name == "franchi":              # banconota generica in franchi (non una banconota reale)
        for j in range(3):
            o = j * .05
            d.rectangle([P(.1 + o, .3 + o), P(.82 + o, .62 + o)], fill=(200, 190, 220, 255), outline=(90, 80, 120, 255), width=lw)
        d.text(P(.56, .51), "FRANCHI", font=font(OSW, int(S * .09), 700), fill=(70, 60, 110, 255), anchor="mm")
        d.ellipse([P(.22, .42), P(.32, .62)], outline=(90, 80, 120, 255), width=lw)
    elif name == "mirror45":             # specchio d'argento con manico (schema)
        d.ellipse([P(.26, .08), P(.74, .56)], fill=SILV, outline=SILVD, width=lw * 2)
        d.ellipse([P(.32, .14), P(.68, .5)], fill=SILVL)
        d.rectangle([P(.46, .56), P(.54, .9)], fill=SILVD)
    elif name == "jug45":                # brocca d'argento (schema)
        d.polygon([P(.36, .86), P(.64, .86), P(.72, .5), P(.6, .3), P(.62, .16), P(.38, .16), P(.4, .3), P(.28, .5)], fill=SILV, outline=SILVD)
        d.arc([P(.6, .24), P(.86, .6)], 280, 100, fill=SILVD, width=lw * 2)
    elif name == "plate45":              # piatto d'argento con busto in rilievo (schema, non l'opera)
        d.ellipse([P(.08, .08), P(.92, .92)], fill=SILV, outline=SILVD, width=lw * 2)
        d.ellipse([P(.2, .2), P(.8, .8)], outline=SILVD, width=lw)
        d.ellipse([P(.4, .3), P(.6, .52)], fill=SILVD)
        d.polygon([P(.32, .72), P(.68, .72), P(.6, .52), P(.4, .52)], fill=SILVD)
    elif name == "crate45":              # cassa per la spedizione (schema)
        d.rectangle([P(.1, .3), P(.9, .82)], fill=(170, 130, 80, 255), outline=(100, 70, 40, 255), width=lw)
        for y in (.46, .64): d.line([P(.1, y), P(.9, y)], fill=(100, 70, 40, 255), width=lw)
        d.line([P(.1, .3), P(.9, .82)], fill=(100, 70, 40, 255), width=lw)
        d.text(P(.5, .2), "FRAGILE", font=font(OSW, int(S * .08), 700), fill=(150, 40, 30, 255), anchor="mm")
    elif name == "fresco45":             # parete affrescata staccata (schema, non l'opera)
        d.rectangle([P(.08, .1), P(.92, .88)], fill=(150, 40, 36, 255), outline=(80, 30, 26, 255), width=lw)
        for x in (.3, .7): d.rectangle([P(x - .04, .14), P(x + .04, .84)], fill=(220, 200, 150, 255))
        d.rectangle([P(.38, .3), P(.62, .64)], fill=(60, 110, 90, 255))
        d.polygon([P(.42, .62), P(.5, .36), P(.58, .62)], fill=(220, 200, 150, 255))
        d.line([P(.08, .5), P(.3, .46), P(.5, .54), P(.92, .48)], fill=(30, 24, 20, 255), width=lw)
    elif name == "law1902":              # libro di legge con l'anno
        d.rectangle([P(.2, .12), P(.8, .88)], fill=(120, 40, 36, 255), outline=(70, 20, 18, 255), width=lw)
        d.rectangle([P(.26, .12), P(.3, .88)], fill=(90, 30, 26, 255))
        d.text(P(.55, .36), "LEGGE", font=font(OSW, int(S * .1), 700), fill=GOLDC, anchor="mm")
        d.text(P(.55, .56), "1902", font=font(OSW, int(S * .14), 700), fill=GOLDC, anchor="mm")
    elif name.startswith("villaplan"):  # pianta semplificata della villa (schema non in scala)
        v = name[-1]
        d.rectangle([P(.08, .14), P(.92, .86)], fill=(214, 200, 176, 255), outline=(90, 70, 50, 255), width=lw * 2)
        rooms = {"cortile": (.36, .34, .64, .64), "cucina": (.08, .14, .36, .4), "torchio": (.64, .14, .92, .44), "cantina": (.64, .44, .92, .86), "stanze": (.08, .4, .36, .86), "ingresso": (.36, .64, .64, .86)}
        hl = {"1": "torchio", "2": "cantina"}.get(v)
        for nm, (x0, y0, x1, y1) in rooms.items():
            d.rectangle([P(x0, y0), P(x1, y1)], fill=((230, 120, 80, 255) if nm == hl else None), outline=(90, 70, 50, 255), width=lw)
            if nm in ("torchio", "cantina", "cortile"): d.text(P((x0 + x1) / 2, (y0 + y1) / 2), nm.upper(), font=font(OSW, int(S * .042), 700), fill=INK5, anchor="mm")
        if v == "2":
            for j in range(3): _coin(d, P, .72 + j * .05, .76, .03, lw)
        if v == "0":
            d.line([P(.5, .04), P(.5, .96)], fill=(170, 40, 30, 255), width=lw * 2)
            d.text(P(.29, .07), "PULZELLA", font=font(OSW, int(S * .05), 700), fill=(170, 40, 30, 255), anchor="mm")
            d.text(P(.71, .07), "DE PRISCO", font=font(OSW, int(S * .05), 700), fill=(170, 40, 30, 255), anchor="mm")
    elif name in ("necklace45", "bracelet45", "earring45"):   # gioielli d'oro (schema generico)
        if name == "necklace45":
            d.arc([P(.14, .0), P(.86, .7)], 20, 160, fill=GOLDC, width=lw * 2)
            for j in range(9):
                a = math.radians(25 + j * 16.25); x = .5 + .36 * math.cos(a); y = .35 + .35 * math.sin(a)
                d.ellipse([P(x - .035, y - .035), P(x + .035, y + .035)], fill=GOLDC, outline=GOLDD)
            d.ellipse([P(.44, .66), P(.56, .8)], fill=(40, 120, 90, 255), outline=GOLDD, width=lw)
        elif name == "bracelet45":
            d.ellipse([P(.18, .3), P(.82, .74)], outline=GOLDC, width=lw * 4)
            d.ellipse([P(.22, .34), P(.78, .7)], outline=GOLDD, width=lw)
        else:
            for x in (.32, .68):
                d.arc([P(x - .08, .1), P(x + .08, .3)], 180, 360, fill=GOLDC, width=lw)
                d.line([P(x, .3), P(x, .5)], fill=GOLDC, width=lw)
                d.ellipse([P(x - .07, .5), P(x + .07, .7)], fill=GOLDC, outline=GOLDD)
    elif name == "vitrine45":            # vetrina di museo con argenti (schema)
        d.rectangle([P(.12, .7), P(.88, .92)], fill=(110, 84, 60, 255))
        d.rectangle([P(.14, .14), P(.86, .7)], fill=(60, 80, 100, 120), outline=(150, 190, 220, 255), width=lw)
        _cup(d, P, .2, .42, .22, .14, lw, skel=True); _cup(d, P, .58, .42, .22, .14, lw)
        d.polygon([P(.44, .66), P(.56, .66), P(.58, .46), P(.52, .38), P(.48, .38), P(.42, .46)], fill=SILV, outline=SILVD)
        d.line([P(.2, .2), P(.32, .32)], fill=(220, 235, 245, 255), width=lw)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c45[k] = m
    return m

_prev_icon_45 = fx.icon
def _icon_45(name, size, color=None):
    if isinstance(name, str):
        m = spic45(name, size)
        if m is not None: return m
    return _prev_icon_45(name, size, color)
fx.icon = _icon_45

def cover_folder45(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 45, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 045", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL TESORO\nDI BOSCOREALE\nFINITO AL LOUVRE", font=font(SERIF, int(w * 0.075), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "BOSCOREALE · PARIGI · 1895", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
