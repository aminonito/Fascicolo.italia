# Elementi grafici del caso 059 (i falsi guerrieri etruschi del Metropolitan Museum, 1915-1961).
# Tutto disegnato da codice: statue, persone, musei e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "058-gulotta"))
from g58 import *
import g58, fx, pon, fi

WPL.update({"Roma": (12.50, 41.90), "Orvieto": (12.11, 42.72), "New York": (-74.0, 40.71), "Berlino": (13.40, 52.52),
            "Londra": (-0.13, 51.51), "Veio": (12.40, 42.02), "Cerveteri": (12.10, 42.00), "Tarquinia": (11.76, 42.25),
            "Firenze": (11.25, 43.77), "Napoli": (14.25, 40.85), "Genova": (8.93, 44.41), "Boston": (-71.06, 42.36)})

_c59 = {}
TERRA = (190, 104, 66, 255); TERRA_D = (130, 66, 40, 255); BLK = (52, 46, 44, 255); OUTL = (232, 214, 180, 255); CRE = (232, 214, 180, 255)
INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (190, 44, 38, 255); GLD = (222, 178, 70, 255)

def _warrior(d, P, lw, x0=0.0, sc=1.0, broken=False, arm=True, beard=True):
    """guerriero in terracotta stilizzato: elmo con cresta, corazza nera, gambe"""
    Q = lambda a, b: P(x0 + a * sc, 1 - (1 - b) * sc)
    d.polygon([Q(.42, .16), Q(.5, .04), Q(.58, .16)], fill=RED_, outline=INK)                 # cresta
    d.ellipse([Q(.4, .12), Q(.6, .3)], fill=BLK, outline=INK, width=lw)                       # elmo
    d.rectangle([Q(.45, .2), Q(.55, .29)], fill=TERRA)                                        # volto
    if beard: d.polygon([Q(.45, .27), Q(.55, .27), Q(.5, .34)], fill=CRE)
    d.polygon([Q(.36, .32), Q(.64, .32), Q(.6, .56), Q(.4, .56)], fill=BLK, outline=INK)      # corazza
    for j in range(3): d.line([Q(.4, .38 + j * .05), Q(.6, .38 + j * .05)], fill=TERRA_D, width=lw)
    d.polygon([Q(.36, .32), Q(.3, .46), Q(.33, .48), Q(.38, .36)], fill=TERRA, outline=INK)  # braccio sinistro
    if arm: d.polygon([Q(.64, .32), Q(.72, .2), Q(.75, .22), Q(.66, .37)], fill=TERRA, outline=INK)
    d.rectangle([Q(.41, .56), Q(.48, .9)], fill=TERRA, outline=INK, width=lw)                 # gambe
    d.rectangle([Q(.52, .56), Q(.59, .9)], fill=TERRA, outline=INK, width=lw)
    d.rectangle([Q(.41, .74), Q(.48, .88)], fill=BLK); d.rectangle([Q(.52, .74), Q(.59, .88)], fill=BLK)  # schinieri
    d.rectangle([Q(.34, .9), Q(.66, .95)], fill=(120, 110, 100, 255), outline=INK, width=lw)   # base
    if broken:
        for (a, b, c, e) in [(.38, .3, .62, .36), (.4, .5, .6, .6), (.42, .7, .58, .66), (.44, .18, .56, .24)]:
            d.line([Q(a, b), Q((a + c) / 2, (b + e) / 2 + .02), Q(c, e)], fill=CRE, width=lw)

def spic59(name, size):
    k = (name, size)
    if k in _c59: return _c59[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 60)
    f = lambda s, w=700: fi.font(fi.OSW, int(S * s), w)
    if name in ("warrior", "warrior_broken", "warrior_noarm"):
        _warrior(d, P, lw, broken=(name == "warrior_broken"), arm=(name != "warrior_noarm"))
    elif name == "warrior_big":                       # il "grande guerriero": scudo e braccio alzato
        _warrior(d, P, lw, beard=False)
        d.ellipse([P(.18, .4), P(.38, .64)], fill=TERRA_D, outline=INK, width=lw); d.ellipse([P(.25, .48), P(.31, .56)], fill=GLD)
    elif name == "head":                              # la testa colossale con elmo
        d.polygon([P(.3, .3), P(.5, .04), P(.7, .3)], fill=RED_, outline=INK)
        d.ellipse([P(.2, .18), P(.8, .78)], fill=BLK, outline=OUTL, width=lw)
        d.rectangle([P(.34, .4), P(.66, .76)], fill=TERRA, outline=INK, width=lw)
        for x in (.42, .58): d.ellipse([P(x - .03, .5), P(x + .03, .55)], fill=CRE)
        d.line([P(.5, .52), P(.5, .64)], fill=TERRA_D, width=lw); d.line([P(.44, .68), P(.56, .68)], fill=TERRA_D, width=lw)
        d.rectangle([P(.3, .8), P(.7, .92)], fill=(120, 110, 100, 255), outline=INK, width=lw)
    elif name == "trio":                              # i tre pezzi insieme
        _warrior(d, P, lw, x0=-.22, sc=.62, arm=False); _warrior(d, P, lw, x0=.44, sc=.7, beard=False)
        d.polygon([P(.42, .62), P(.5, .5), P(.58, .62)], fill=RED_, outline=INK)
        d.ellipse([P(.38, .58), P(.62, .82)], fill=BLK, outline=INK, width=lw); d.rectangle([P(.44, .66), P(.56, .8)], fill=TERRA)
        d.rectangle([P(.36, .84), P(.64, .9)], fill=(120, 110, 100, 255), outline=INK)
    elif name == "thumb":                             # pollice di terracotta
        d.rounded_rectangle([P(.38, .2), P(.62, .8)], radius=int(S * .1), fill=TERRA, outline=INK, width=lw)
        d.rounded_rectangle([P(.42, .22), P(.58, .38)], radius=int(S * .04), fill=CRE, outline=INK, width=lw)
        d.line([P(.4, .55), P(.6, .55)], fill=TERRA_D, width=lw); d.line([P(.38, .8), P(.62, .8)], fill=CRE, width=lw * 2)
    elif name in ("hand", "hand_fit"):                # mano senza pollice (calco) + pollice che entra
        d.rounded_rectangle([P(.2, .4), P(.66, .88)], radius=int(S * .08), fill=(225, 220, 210, 255), outline=INK, width=lw)
        for j in range(4): d.rounded_rectangle([P(.22 + j * .11, .14 + (.04 if j in (0, 3) else 0)), P(.31 + j * .11, .46)], radius=int(S * .04), fill=(225, 220, 210, 255), outline=INK, width=lw)
        if name == "hand_fit":
            d.rounded_rectangle([P(.62, .42), P(.86, .58)], radius=int(S * .07), fill=TERRA, outline=INK, width=lw)
            d.text(P(.74, .7), "COMBACIA", font=f(.06), fill=GLD, anchor="mm")
        else:
            d.line([P(.66, .46), P(.66, .62)], fill=RED_, width=lw * 2); d.text(P(.8, .54), "?", font=f(.16), fill=RED_, anchor="mm")
    elif name == "pieces":                            # frammenti di terracotta
        import random; r = random.Random(5)
        for j in range(14):
            cx, cy = .15 + r.random() * .7, .2 + r.random() * .65; s_ = .06 + r.random() * .06
            pts = [P(cx + s_ * math.cos(a) * (0.6 + r.random() * .5), cy + s_ * math.sin(a) * (0.6 + r.random() * .5)) for a in [0, 1.3, 2.4, 3.6, 4.9]]
            d.polygon(pts, fill=(TERRA if j % 3 else BLK), outline=INK)
    elif name == "kiln":                              # forno da vasaio troppo piccolo
        d.rectangle([P(.24, .36), P(.76, .9)], fill=(150, 120, 100, 255), outline=INK, width=lw)
        d.ellipse([P(.24, .2), P(.76, .52)], fill=(150, 120, 100, 255), outline=INK, width=lw)
        d.rectangle([P(.38, .6), P(.62, .86)], fill=(40, 24, 18, 255), outline=INK, width=lw)
        for j in range(3): d.polygon([P(.42 + j * .07, .86), P(.45 + j * .07, .7), P(.48 + j * .07, .86)], fill=(240, 150, 40, 255))
        d.rectangle([P(.46, .06), P(.54, .22)], fill=(110, 90, 80, 255), outline=INK, width=lw)
    elif name == "kiln_small":                        # statua più alta del forno
        d.rectangle([P(.5, .62), P(.9, .92)], fill=(150, 120, 100, 255), outline=INK, width=lw)
        d.rectangle([P(.6, .72), P(.8, .9)], fill=(40, 24, 18, 255))
        _warrior(d, P, lw, x0=-.12, sc=.9, arm=False)
        d.line([P(.44, .08), P(.44, .92)], fill=GLD, width=lw); d.line([P(.94, .6), P(.94, .92)], fill=GLD, width=lw)
        d.text(P(.62, .2), "2 m", font=f(.08), fill=GLD, anchor="mm")
    elif name == "glaze":                             # provetta: vernice nera con manganese
        d.rectangle([P(.38, .12), P(.62, .8)], outline=OUTL, width=lw * 2, fill=(200, 210, 220, 255))
        d.rectangle([P(.39, .45), P(.61, .79)], fill=BLK)
        d.ellipse([P(.38, .7), P(.62, .9)], fill=BLK, outline=OUTL, width=lw)
        d.rounded_rectangle([P(.58, .3), P(.92, .46)], radius=int(S * .03), fill=RED_)
        d.text(P(.75, .38), "Mn", font=f(.1), fill=PAP, anchor="mm")
    elif name == "met":                               # grande museo con colonne (schema generico)
        d.polygon([P(.06, .3), P(.5, .1), P(.94, .3)], fill=STONE, outline=INK)
        d.rectangle([P(.08, .3), P(.92, .36)], fill=STONE, outline=INK, width=lw)
        for j in range(6): d.rectangle([P(.12 + j * .135, .38), P(.18 + j * .135, .8)], fill=(230, 222, 206, 255), outline=INK, width=lw)
        d.rectangle([P(.06, .8), P(.94, .9)], fill=STONE, outline=INK, width=lw)
        d.text(P(.5, .24), "MUSEUM", font=f(.06), fill=INK, anchor="mm")
    elif name == "consulate":                         # consolato: palazzo con bandiera generica e firma
        d.rectangle([P(.14, .3), P(.86, .9)], fill=STONE, outline=INK, width=lw)
        for x in (.22, .42, .62): d.rectangle([P(x, .42), P(x + .14, .58)], fill=(150, 180, 200, 255), outline=INK)
        d.rectangle([P(.44, .66), P(.56, .9)], fill=(110, 70, 50, 255), outline=INK)
        d.line([P(.5, .3), P(.5, .08)], fill=INK, width=lw); d.rectangle([P(.5, .08), P(.72, .2)], fill=(60, 80, 150, 255))
        d.text(P(.5, .96), "CONSOLATO · SCHEMA", font=f(.05), fill=GLD, anchor="mm")
    elif name == "atelier":                           # bottega di restauro: tavolo, vasi, attrezzi
        d.rectangle([P(.08, .6), P(.92, .66)], fill=(130, 90, 60, 255), outline=INK, width=lw)
        for x in (.14, .84): d.rectangle([P(x, .66), P(x + .04, .92)], fill=(110, 76, 50, 255))
        d.polygon([P(.2, .6), P(.24, .4), P(.2, .3), P(.34, .3), P(.3, .4), P(.34, .6)], fill=TERRA, outline=INK)
        d.ellipse([P(.42, .38), P(.62, .6)], fill=BLK, outline=INK, width=lw); d.line([P(.44, .48), P(.6, .48)], fill=TERRA, width=lw)
        d.line([P(.7, .58), P(.84, .4)], fill=INK, width=lw * 2); d.ellipse([P(.82, .36), P(.88, .42)], fill=GLD)
        d.text(P(.5, .14), "BOTTEGA", font=f(.08), fill=GLD, anchor="mm")
    elif name == "etrusco":                           # vaso etrusco nero (bucchero) generico
        d.line([P(.36, .16), P(.64, .16), P(.6, .3), P(.76, .5), P(.66, .84), P(.34, .84), P(.24, .5), P(.4, .3), P(.36, .16)], fill=OUTL, width=lw * 2)
        d.polygon([P(.36, .16), P(.64, .16), P(.6, .3), P(.76, .5), P(.66, .84), P(.34, .84), P(.24, .5), P(.4, .3)], fill=BLK)
        d.line([P(.3, .5), P(.7, .5)], fill=GLD, width=lw); d.line([P(.33, .6), P(.67, .6)], fill=GLD, width=lw)
        d.rectangle([P(.38, .84), P(.62, .9)], fill=BLK)
    elif name == "sarco":                             # coperchio di sarcofago con due figure distese (schema generico)
        d.rectangle([P(.08, .58), P(.92, .84)], fill=TERRA, outline=INK, width=lw)
        for x in (.12, .3, .48, .66): d.line([P(x + .08, .62), P(x + .08, .8)], fill=TERRA_D, width=lw)
        d.polygon([P(.1, .58), P(.9, .58), P(.84, .46), P(.16, .46)], fill=(210, 140, 96, 255), outline=INK)
        for (x, c) in ((.28, CRE), (.44, (90, 60, 40, 255))): d.ellipse([P(x - .06, .3), P(x + .06, .44)], fill=c, outline=INK, width=lw)
        d.rectangle([P(.08, .84), P(.92, .9)], fill=(120, 110, 100, 255))
    elif name == "tomb":                              # tumulo con porta (necropoli, schema)
        d.chord([P(.06, .3), P(.94, 1.1)], 180, 360, fill=(120, 140, 90, 255), outline=INK, width=lw)
        d.rectangle([P(.06, .68), P(.94, .74)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.42, .52), P(.58, .74)], fill=(40, 30, 26, 255), outline=INK, width=lw)
        d.line([P(.04, .9), P(.96, .9)], fill=INK, width=lw)
    elif name == "lab":                               # laboratorio: beuta e provetta senza scritte
        d.polygon([P(.3, .16), P(.44, .16), P(.44, .44), P(.58, .8), P(.16, .8), P(.3, .44)], fill=(200, 225, 235, 255), outline=OUTL)
        d.polygon([P(.24, .62), P(.5, .62), P(.58, .8), P(.16, .8)], fill=(90, 170, 130, 255))
        d.rectangle([P(.66, .3), P(.78, .8)], fill=(200, 225, 235, 255), outline=OUTL, width=lw)
        d.rectangle([P(.67, .56), P(.77, .79)], fill=(230, 160, 60, 255))
        d.line([P(.1, .84), P(.9, .84)], fill=OUTL, width=lw * 2)
    elif name == "dialogue":                          # due fumetti: domande e risposte
        d.rounded_rectangle([P(.08, .16), P(.6, .46)], radius=int(S * .06), fill=CRE, outline=INK, width=lw)
        d.polygon([P(.2, .46), P(.3, .46), P(.18, .58)], fill=CRE)
        d.text(P(.34, .31), "?", font=f(.18), fill=INK, anchor="mm")
        d.rounded_rectangle([P(.4, .5), P(.92, .8)], radius=int(S * .06), fill=GLD, outline=INK, width=lw)
        d.polygon([P(.7, .8), P(.8, .8), P(.84, .92)], fill=GLD)
        d.text(P(.66, .65), "...", font=f(.14), fill=INK, anchor="mm")
    elif name == "taxi":                              # auto da piazza anni Trenta
        d.rounded_rectangle([P(.1, .46), P(.9, .74)], radius=int(S * .05), fill=(40, 40, 40, 255), outline=INK, width=lw)
        d.polygon([P(.26, .46), P(.34, .28), P(.66, .28), P(.74, .46)], fill=(60, 60, 60, 255), outline=INK)
        d.rectangle([P(.4, .2), P(.6, .28)], fill=GLD); d.text(P(.5, .24), "TAXI", font=f(.05), fill=INK, anchor="mm")
        for x in (.26, .74): d.ellipse([P(x - .08, .66), P(x + .08, .82)], fill=INK)
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS); _c59[k] = out
    return out

_prev_icon_59 = fx.icon
def _icon_59(name, size, color=None):
    if isinstance(name, str):
        m = spic59(name, size)
        if m is not None: return m
    return _prev_icon_59(name, size, color)
fx.icon = _icon_59
pon.icon = _icon_59

def cover_folder59(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 59, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 059", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "I GUERRIERI\nETRUSCHI", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1915 · 1921 · 1937 · 1961", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
