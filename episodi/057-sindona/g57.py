# Elementi grafici del caso 057 (Michele Sindona e il finto rapimento, 1979).
# Tutto disegnato da codice: persone, edifici e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "056-braibanti")); sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g56 import *
import g56, fx, pon, fi

WPL.update({"Patti": (14.96, 38.14), "Messina": (15.55, 38.19), "Voghera": (9.01, 44.99), "Roma": (12.50, 41.90),
            "Long Island": (-73.3, 40.8), "Puglia": (17.94, 40.63), "Catania": (15.09, 37.50)})

_c57 = {}
INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (190, 44, 38, 255); GLD = (222, 178, 70, 255); GRN = (110, 150, 100, 255)

def spic57(name, size):
    k = (name, size)
    if k in _c57: return _c57[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 60)
    if name == "phonebooth":                         # cabina telefonica generica (schema)
        d.rectangle([P(.28, .08), P(.72, .94)], fill=(150, 40, 36, 255), outline=INK, width=lw)
        d.rectangle([P(.33, .2), P(.67, .86)], fill=(180, 210, 230, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .1), P(.7, .18)], fill=(40, 34, 30, 255))
        d.text(P(.5, .14), "PHONE", font=fi.font(fi.OSW, int(S * .06), 700), fill=GLD, anchor="mm")
        d.rectangle([P(.45, .4), P(.58, .56)], fill=(50, 50, 56, 255))
        d.line([P(.47, .44), P(.42, .6)], fill=INK, width=lw * 2)
    elif name == "chartdown":                        # grafico di borsa che crolla
        d.rectangle([P(.08, .1), P(.92, .9)], fill=(24, 28, 34, 255), outline=(120, 110, 90, 255), width=lw)
        pts = [(.12, .4), (.24, .32), (.34, .36), (.44, .24), (.54, .3), (.62, .28), (.7, .55), (.78, .62), (.88, .84)]
        d.line([P(*q) for q in pts[:6]], fill=(110, 190, 110, 255), width=lw * 3)
        d.line([P(*q) for q in pts[5:]], fill=RED_, width=lw * 3)
        d.polygon([P(.88, .88), P(.8, .82), P(.9, .76)], fill=RED_)
    elif name == "bankx":                            # banca crollata: facciata con crepa e sigillo
        d.polygon([P(.06, .3), P(.5, .08), P(.94, .3)], fill=(200, 190, 170, 255), outline=INK)
        d.rectangle([P(.1, .3), P(.9, .36)], fill=(200, 190, 170, 255))
        for j in range(5): d.rectangle([P(.16 + j * .15, .38), P(.24 + j * .15, .84)], fill=(220, 212, 194, 255))
        d.rectangle([P(.06, .84), P(.94, .92)], fill=(200, 190, 170, 255))
        d.line([P(.52, .1), P(.46, .3), P(.56, .5), P(.44, .7), P(.52, .92)], fill=INK, width=lw * 3)
        d.line([P(.2, .5), P(.8, .7)], fill=RED_, width=lw * 5); d.line([P(.2, .7), P(.8, .5)], fill=RED_, width=lw * 5)
    elif name == "lira":                             # banconota generica in lire (schema, non riproduzione)
        d.rectangle([P(.06, .28), P(.94, .72)], fill=(196, 170, 200, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .32), P(.9, .68)], outline=(120, 90, 130, 255), width=lw)
        d.ellipse([P(.62, .36), P(.84, .64)], fill=(220, 200, 220, 255), outline=(120, 90, 130, 255), width=lw)
        d.text(P(.34, .5), "LIRE", font=fi.font(fi.OSW, int(S * .13), 700), fill=(80, 50, 90, 255), anchor="mm")
    elif name == "letter57":                       # lettera dei "rapitori" (schema)
        d.rectangle([P(.16, .08), P(.84, .92)], fill=PAP, outline=INK, width=lw)
        for j in range(8): d.line([P(.24, .3 + j * .07), P(.76 - (j % 3) * .08, .3 + j * .07)], fill=(90, 80, 70, 255), width=lw)
        d.text(P(.5, .18), "COMUNICATO", font=fi.font(fi.OSW, int(S * .075), 700), fill=RED_, anchor="mm")
        d.rectangle([P(.5, .8), P(.8, .88)], fill=RED_)
    elif name == "fakepass":                         # passaporto falso con nome "J. BONAMICO" (schema)
        d.rounded_rectangle([P(.2, .1), P(.8, .9)], S // 30, fill=(40, 60, 110, 255), outline=INK, width=lw)
        d.ellipse([P(.38, .26), P(.62, .5)], outline=GLD, width=lw * 2)
        d.text(P(.5, .62), "PASSPORT", font=fi.font(fi.OSW, int(S * .08), 700), fill=GLD, anchor="mm")
        d.rectangle([P(.24, .72), P(.76, .84)], fill=PAP)
        d.text(P(.5, .78), "J. BONAMICO", font=fi.font(fi.OSW, int(S * .065), 700), fill=RED_, anchor="mm")
    elif name == "legwound":                         # gamba con benda (schema neutro, nessun dettaglio)
        d.rounded_rectangle([P(.38, .06), P(.62, .86)], S // 12, fill=(90, 90, 110, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.34, .44), P(.66, .58)], S // 30, fill=(240, 240, 236, 255), outline=INK, width=lw)
        d.rectangle([P(.36, .84), P(.76, .94)], fill=(50, 40, 36, 255))
    elif name == "fed":                              # banca centrale generica (schema)
        d.polygon([P(.04, .3), P(.5, .06), P(.96, .3)], fill=(180, 190, 200, 255), outline=INK)
        for j in range(6): d.rectangle([P(.1 + j * .14, .34), P(.17 + j * .14, .84)], fill=(210, 216, 224, 255))
        d.rectangle([P(.04, .84), P(.96, .94)], fill=(180, 190, 200, 255))
        d.text(P(.5, .23), "$", font=fi.font(fi.OSW, int(S * .12), 700), fill=GRN, anchor="mm")
    elif name == "safe":                             # cassaforte
        d.rounded_rectangle([P(.14, .14), P(.86, .88)], S // 24, fill=(90, 96, 106, 255), outline=INK, width=lw)
        d.ellipse([P(.38, .34), P(.62, .58)], fill=(160, 166, 176, 255), outline=INK, width=lw)
        d.line([P(.5, .46), P(.58, .38)], fill=INK, width=lw * 2)
        d.rectangle([P(.66, .42), P(.74, .5)], fill=GLD)
    elif name == "ferry":                            # traghetto
        d.rectangle([P(0, .7), P(1, .96)], fill=(40, 70, 110, 255))
        d.polygon([P(.08, .56), P(.92, .56), P(.82, .74), P(.16, .74)], fill=(230, 230, 226, 255), outline=INK)
        d.rectangle([P(.26, .4), P(.72, .56)], fill=(236, 236, 232, 255), outline=INK, width=lw)
        for j in range(5): d.rectangle([P(.3 + j * .08, .44), P(.35 + j * .08, .5)], fill=(60, 90, 130, 255))
        d.rectangle([P(.56, .26), P(.64, .4)], fill=RED_)
    elif name == "ballot65":                         # atto d'accusa con 65 capi
        d.rectangle([P(.2, .06), P(.8, .94)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "INDICTMENT", font=fi.font(fi.OSW, int(S * .07), 700), fill=INK, anchor="mm")
        d.text(P(.5, .52), "65", font=fi.font(fi.OSW, int(S * .3), 700), fill=RED_, anchor="mm")
        d.text(P(.5, .8), "CAPI D'ACCUSA", font=fi.font(fi.OSW, int(S * .06), 700), fill=INK, anchor="mm")
    elif name == "phone2":                           # telefono a disco chiaro (schema)
        d.rounded_rectangle([P(.14, .42), P(.86, .9)], S // 14, fill=(214, 200, 170, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.08, .2), P(.92, .38)], S // 14, fill=(190, 60, 50, 255), outline=INK, width=lw)
        d.ellipse([P(.32, .5), P(.68, .86)], fill=(240, 232, 214, 255), outline=INK, width=lw)
        for j in range(10):
            a_ = math.radians(30 * j - 60); d.ellipse([P(.5 + .13 * math.cos(a_) - .025, .68 + .13 * math.sin(a_) - .025), P(.5 + .13 * math.cos(a_) + .025, .68 + .13 * math.sin(a_) + .025)], fill=INK)
        d.ellipse([P(.46, .64), P(.54, .72)], fill=(190, 60, 50, 255))
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS); _c57[k] = out
    return out

_prev_icon_57 = fx.icon
def _icon_57(name, size, color=None):
    if isinstance(name, str):
        m = spic57(name, size)
        if m is not None: return m
    return _prev_icon_57(name, size, color)
fx.icon = _icon_57
pon.icon = _icon_57

def cover_folder57(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 57, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 057", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL CASO\nSINDONA", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1974 · 1979 · 1980 · 1986", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
