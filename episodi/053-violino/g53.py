# Elementi grafici del caso 053 (lo Stradivari «Gibson ex Huberman», Cremona 1713 - Carnegie Hall 1936 - 1985/1987 - 2007).
# Tutto disegnato da codice: violini, persone e luoghi sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "052-bnl"))
from g52 import *
import g52, fx

WPL.update({"Cremona": (10.02, 45.13), "Vienna": (16.37, 48.21), "New York": (-74.0, 40.71), "Washington": (-77.04, 38.90),
            "Londra": (-0.13, 51.51), "Tel Aviv": (34.78, 32.08), "Boston": (-71.06, 42.36), "Connecticut": (-73.1, 41.6),
            "Częstochowa": (19.12, 50.81), "Ginevra": (6.14, 46.20), "Vevey": (6.84, 46.46)})
_c53 = {}

def spic53(name, size):
    k = (name, size)
    if k in _c53: return _c53[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (170, 44, 38, 255); GLD = (230, 190, 60, 255)
    WOOD = (168, 74, 34, 255); WOOD2 = (120, 48, 22, 255)
    def violin(cx, cy, sc_, rot=0, dark=False):
        lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); e = ImageDraw.Draw(lay)
        Q = lambda a, b: ((cx + a * sc_) * S, (cy + b * sc_) * S)
        body = WOOD2 if dark else WOOD
        e.ellipse([Q(-.17, .02), Q(.17, .34)], fill=body, outline=INK, width=lw)
        e.ellipse([Q(-.14, -.26), Q(.14, .02)], fill=body, outline=INK, width=lw)
        e.rectangle([Q(-.1, -.04), Q(.1, .08)], fill=body)
        e.ellipse([Q(-.16, -.06), Q(-.08, .1)], fill=(0, 0, 0, 0)); e.ellipse([Q(.08, -.06), Q(.16, .1)], fill=(0, 0, 0, 0))
        e.rectangle([Q(-.03, -.5), Q(.03, -.1)], fill=(30, 26, 24, 255))
        e.ellipse([Q(-.045, -.58), Q(.045, -.49)], fill=body, outline=INK, width=lw)
        e.arc([Q(-.09, .0), Q(-.04, .14)], 250, 110, fill=INK, width=lw); e.arc([Q(.04, .0), Q(.09, .14)], 70, 290, fill=INK, width=lw)
        e.rectangle([Q(-.05, .1), Q(.05, .13)], fill=(220, 200, 160, 255))
        e.polygon([Q(-.035, .2), Q(.035, .2), Q(.02, .33), Q(-.02, .33)], fill=(30, 26, 24, 255))
        for s in (-.015, -.005, .005, .015): e.line([Q(s, -.48), Q(s, .26)], fill=(230, 230, 230, 255), width=max(1, lw // 2))
        if rot: lay = lay.rotate(rot, center=(cx * S, cy * S), resample=Image.BICUBIC)
        im.alpha_composite(lay)
    if name == "violin":
        violin(.5, .5, .9, -18)
    elif name == "violin_dark":                 # violino con la vernice scurita (lucido da scarpe, secondo un racconto)
        violin(.5, .5, .9, -18, dark=True)
    elif name == "violin2":                     # due violini: Stradivari e Guarneri (schema)
        violin(.32, .52, .7, -10); violin(.7, .52, .7, 10, dark=True)
    elif name in ("vcase", "vcase_empty"):      # custodia doppia per due violini (schema)
        d.rounded_rectangle([P(.06, .22), P(.94, .82)], S // 14, fill=(50, 40, 36, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.1, .27), P(.9, .77)], S // 18, fill=(120, 30, 40, 255))
        for x0 in (.13, .52):
            d.ellipse([P(x0, .33), P(x0 + .35, .71)], fill=(90, 20, 30, 255))
        if name == "vcase":
            lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); im2 = im; violin(.31, .52, .55, 90); violin(.7, .52, .55, 90, dark=True)
        else:
            violin(.7, .52, .55, 90, dark=True)
            d.text(P(.31, .52), "?", font=font(OSW, int(S * .2), 700), fill=GLD, anchor="mm")
    elif name == "bow":                         # archetto (schema)
        d.line([P(.08, .8), P(.92, .2)], fill=(110, 70, 40, 255), width=lw * 2)
        d.line([P(.12, .86), P(.94, .28)], fill=(240, 236, 220, 255), width=lw)
        d.rectangle([P(.06, .78), P(.16, .9)], fill=(30, 26, 24, 255))
    elif name == "bows":                        # archetti lasciati al loro posto
        for j in range(4):
            o = j * .12
            d.line([P(.08, .3 + o), P(.92, .3 + o)], fill=(110, 70, 40, 255), width=lw * 2)
            d.rectangle([P(.06, .27 + o), P(.14, .34 + o)], fill=(30, 26, 24, 255))
    elif name == "hall":                        # sala da concerto con palco (schema generico)
        d.rectangle([P(.04, .1), P(.96, .9)], fill=(80, 30, 36, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .5), P(.88, .62)], fill=(150, 100, 60, 255))
        d.polygon([P(.04, .1), P(.18, .1), P(.18, .5), P(.04, .62)], fill=(140, 30, 40, 255))
        d.polygon([P(.96, .1), P(.82, .1), P(.82, .5), P(.96, .62)], fill=(140, 30, 40, 255))
        for r in range(3):
            for c in range(9): d.ellipse([P(.1 + c * .09, .68 + r * .07), P(.15 + c * .09, .73 + r * .07)], fill=(40, 30, 30, 255))
        d.ellipse([P(.46, .3), P(.54, .38)], fill=(230, 210, 180, 255)); d.rectangle([P(.47, .38), P(.53, .5)], fill=(30, 26, 24, 255))
    elif name == "dressing":                    # camerino (schema)
        d.rectangle([P(.06, .1), P(.94, .9)], fill=(200, 186, 160, 255), outline=INK, width=lw)
        d.rectangle([P(.14, .18), P(.46, .5)], fill=(190, 210, 220, 255), outline=INK, width=lw)
        for x in (.16, .3, .44): d.ellipse([P(x - .02, .14), P(x + .02, .18)], fill=(250, 230, 120, 255))
        d.rectangle([P(.1, .5), P(.5, .58)], fill=(120, 80, 50, 255))
        d.rectangle([P(.6, .2), P(.88, .9)], fill=(110, 80, 56, 255), outline=INK, width=lw)
        d.ellipse([P(.63, .54), P(.67, .58)], fill=GLD)
        d.text(P(.74, .3), "★", font=font(OSW, int(S * .1), 700), fill=GLD, anchor="mm")
    elif name == "club":                        # locale notturno (schema)
        d.rectangle([P(.06, .3), P(.94, .9)], fill=(50, 40, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .12), P(.8, .3)], fill=(30, 26, 24, 255))
        d.text(P(.5, .21), "CLUB", font=font(OSW, int(S * .1), 700), fill=(240, 120, 160, 255), anchor="mm")
        for c in range(3): d.rectangle([P(.14 + c * .26, .44), P(.3 + c * .26, .64)], fill=(240, 200, 110, 255))
        d.rectangle([P(.42, .7), P(.58, .9)], fill=(20, 18, 16, 255))
    elif name == "workshop":                    # bottega del liutaio (schema)
        d.rectangle([P(.06, .14), P(.94, .9)], fill=(190, 160, 120, 255), outline=INK, width=lw)
        d.rectangle([P(.08, .66), P(.92, .74)], fill=(110, 70, 40, 255))
        for c in range(4): violin(.2 + c * .2, .36, .32, 0, dark=(c % 2 == 1))
        d.line([P(.1, .2), P(.9, .2)], fill=INK, width=lw)
    elif name == "label1713":                   # etichetta interna (ricostruzione generica)
        d.rectangle([P(.08, .3), P(.92, .7)], fill=PAP, outline=(120, 100, 70, 255), width=lw)
        d.text(P(.5, .42), "Antonius Stradivarius", font=font(SERIF, int(S * .075), 400), fill=INK, anchor="mm")
        d.text(P(.5, .55), "Cremonensis · 1713", font=font(SERIF, int(S * .075), 400), fill=INK, anchor="mm")
        d.text(P(.5, .78), "ricostruzione, non l'originale", font=font(COURR, int(S * .04)), fill=(200, 190, 170, 255), anchor="mm")
    elif name == "polish":                      # barattolo di lucido (schema)
        d.ellipse([P(.18, .3), P(.82, .5)], fill=(60, 50, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.18, .4), P(.82, .72)], fill=(60, 50, 40, 255))
        d.ellipse([P(.18, .62), P(.82, .82)], fill=(60, 50, 40, 255), outline=INK, width=lw)
        d.ellipse([P(.24, .32), P(.76, .48)], fill=(30, 22, 18, 255))
        d.text(P(.5, .58), "LUCIDO", font=font(OSW, int(S * .08), 700), fill=GLD, anchor="mm")
    elif name == "metro":                       # stazione della metropolitana (schema)
        d.rectangle([P(.04, .1), P(.96, .9)], fill=(70, 70, 76, 255), outline=INK, width=lw)
        for c in range(6): d.arc([P(-.1 + c * .2, -.1), P(.2 + c * .2, .4)], 0, 180, fill=(110, 110, 118, 255), width=lw * 2)
        d.rectangle([P(.04, .7), P(.96, .76)], fill=(200, 180, 80, 255))
        d.rectangle([P(.04, .76), P(.96, .9)], fill=(40, 40, 44, 255))
        d.rectangle([P(.38, .28), P(.62, .38)], fill=(30, 30, 34, 255)); d.text(P(.5, .33), "M", font=font(OSW, int(S * .08), 700), fill=(250, 250, 250, 255), anchor="mm")
    elif name == "insurance":                   # polizza / rimborso dell'assicurazione (schema)
        d.rectangle([P(.16, .1), P(.84, .9)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.16, .1), P(.84, .24)], fill=(40, 60, 100, 255))
        d.text(P(.5, .17), "POLIZZA", font=font(OSW, int(S * .08), 700), fill=(250, 245, 230, 255), anchor="mm")
        for r in range(5): d.line([P(.24, .34 + r * .08), P(.76, .34 + r * .08)], fill=(150, 140, 120, 255), width=lw)
        d.ellipse([P(.56, .7), P(.78, .88)], outline=RED_, width=lw * 2)
    elif name == "clippings":                   # ritagli di giornale nascosti nella custodia (schema)
        for j, (x, y, r) in enumerate(((.3, .4, -8), (.55, .5, 6), (.42, .62, -3))):
            lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); e = ImageDraw.Draw(lay)
            e.rectangle([P(x - .22, y - .16), P(x + .22, y + .16)], fill=(222, 212, 186, 255), outline=INK, width=lw)
            e.rectangle([P(x - .18, y - .12), P(x + .18, y - .06)], fill=(60, 50, 44, 255))
            for rr in range(4): e.line([P(x - .18, y - .01 + rr * .04), P(x + .18, y - .01 + rr * .04)], fill=(140, 130, 110, 255), width=lw)
            im.alpha_composite(lay.rotate(r, center=P(x, y), resample=Image.BICUBIC))
    elif name == "orchestra":                   # orchestra stilizzata (sagome)
        for r in range(2):
            for c in range(6):
                x, y = .14 + c * .144, .4 + r * .26
                d.ellipse([P(x - .04, y - .1), P(x + .04, y - .02)], fill=(220, 200, 170, 255))
                d.rectangle([P(x - .05, y - .02), P(x + .05, y + .12)], fill=(30, 26, 24, 255))
        d.rectangle([P(.46, .12), P(.54, .3)], fill=(30, 26, 24, 255)); d.ellipse([P(.46, .04), P(.54, .12)], fill=(220, 200, 170, 255))
    elif name == "hourglass53":
        d.polygon([P(.25, .1), P(.75, .1), P(.5, .5)], fill=(230, 210, 150, 255), outline=INK)
        d.polygon([P(.25, .9), P(.75, .9), P(.5, .5)], fill=(200, 170, 100, 255), outline=INK)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c53[k] = m
    return m

_prev_icon_53 = fx.icon
def _icon_53(name, size, color=None):
    if isinstance(name, str):
        m = spic53(name, size)
        if m is not None: return m
    return _prev_icon_53(name, size, color)
fx.icon = _icon_53
import pon
pon.icon = _icon_53

def cover_folder53(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 53, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 053", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL VIOLINO\nRUBATO", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1713 · 28.2.1936 · 1985", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
