# Elementi grafici del caso 070 (il "tesoro di Priamo" / oro di Troia, 1873-1996).
# Tutto disegnato da codice: gioielli, edifici e persone sono SCHEMI stilizzati. Nessuna foto, nessun oggetto reale riprodotto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "069-alves-reis"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g69 import *
import g69, g68, fx, fi

WPL.update({"Hisarlik": (26.24, 39.96), "Troia": (26.24, 39.96), "Atene": (23.73, 37.98), "Berlino": (13.40, 52.52), "Mosca": (37.62, 55.75),
            "Costantinopoli": (28.98, 41.01), "San Pietroburgo": (30.31, 59.94), "Amsterdam": (4.90, 52.37), "Napoli": (14.25, 40.85),
            "Neubukow": (11.67, 54.03), "Micene": (22.76, 37.73), "Halle": (11.97, 51.48), "Rostock": (12.10, 54.09), "Pompei": (14.49, 40.75),
            "Parigi": (2.35, 48.86), "Amburgo": (9.99, 53.55), "Istanbul": (28.98, 41.01), "San Pietroburgo ": (30.31, 59.94), "Itaca": (20.67, 38.37),
            "Leningrado": (30.31, 59.94), "Fürstenberg": (13.14, 53.18), "Dardanelli": (26.40, 40.15)})

_c70 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); GDD = (160, 120, 30, 255); GDL = (250, 220, 120, 255)
PAP = (236, 226, 200, 255); STONE = (170, 150, 120, 255); EARTH = (140, 104, 70, 255); EARTHD = (104, 76, 50, 255); GRY = (120, 120, 126, 255)
CONC = (150, 150, 150, 255); CONCD = (104, 104, 108, 255); WOOD = (170, 120, 70, 255); WOODD = (120, 82, 46, 255); BLU = (60, 90, 150, 255)

def _diadem(d, P, S, lw, cx, cy, w, n=15):
    # fascia d'oro con catenelle pendenti e piccoli idoli alle estremità (schema)
    d.rounded_rectangle([P(cx - w / 2, cy - .03), P(cx + w / 2, cy + .02)], S // 80, fill=GD, outline=GDD, width=lw)
    for j in range(n):
        x = cx - w / 2 + .02 + (w - .04) * j / (n - 1)
        L = .18 + .2 * (1 - abs(j - (n - 1) / 2) / ((n - 1) / 2)) if j not in (0, 1, n - 2, n - 1) else .42
        for k in range(int(L / .025)):
            y = cy + .03 + k * .025
            d.ellipse([P(x - .006, y), P(x + .006, y + .02)], fill=(GDL if k % 2 else GD))
        y = cy + .03 + L
        if j in (0, 1, n - 2, n - 1):
            d.polygon([P(x, y - .01), P(x - .018, y + .03), P(x, y + .05), P(x + .018, y + .03)], fill=GD, outline=GDD)
        else:
            d.polygon([P(x - .01, y), P(x + .01, y), P(x, y + .025)], fill=GD)

def spic70(name, size):
    k = (name, size)
    if k in _c70: return _c70[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    if name == "diadem":                                 # il grande diadema (schema)
        _diadem(d, P, S, lw, .5, .22, .84)
    elif name == "diadem2":                              # due diademi
        _diadem(d, P, S, lw, .28, .2, .44, 9); _diadem(d, P, S, lw, .74, .3, .44, 9)
    elif name in ("hill", "hill_trench"):                # la collina di Hisarlik
        d.rectangle([P(0, .78), P(1, 1)], fill=(110, 130, 80, 255))
        d.polygon([P(.04, .8), P(.22, .46), P(.4, .36), P(.6, .36), P(.78, .46), P(.96, .8)], fill=EARTH, outline=INK)
        for j, y in enumerate((.48, .56, .64, .72)):
            d.line([P(.12 + .02 * j, y + .04), P(.88 - .02 * j, y + .04)], fill=EARTHD, width=lw)
        if name == "hill_trench":
            d.polygon([P(.42, .36), P(.58, .36), P(.55, .8), P(.45, .8)], fill=(60, 44, 30, 255), outline=INK)
            d.line([P(.5, .3), P(.5, .2)], fill=RD, width=lw * 2); d.polygon([P(.5, .2), P(.62, .24), P(.5, .28)], fill=RD)
        d.text(P(.5, .9), "HISARLIK", font=font(OSW, int(S * .08), 700), fill=PAP, anchor="mm")
    elif name in ("layers", "layers2", "layers6"):       # sezione della collina: 9 città una sopra l'altra
        cols = [(196, 170, 130), (180, 150, 110), (166, 136, 98), (152, 124, 88), (140, 112, 78), (128, 100, 70), (116, 90, 62), (104, 80, 54), (92, 70, 46)]
        for j in range(9):
            y0 = .1 + .085 * j
            hl = (name == "layers2" and 9 - j == 2) or (name == "layers6" and 9 - j in (6, 7))
            d.rectangle([P(.08, y0), P(.78, y0 + .085)], fill=((240, 200, 80, 255) if hl else cols[j] + (255,)), outline=INK, width=lw)
            d.text(P(.86, y0 + .042), ["IX", "VIII", "VII", "VI", "V", "IV", "III", "II", "I"][j], font=font(OSW, int(S * .055), 700), fill=(RD if hl else PAP), anchor="mm")
        if name == "layers2":
            d.text(P(.43, .1 + .085 * 7 + .042), "TROIA II · ~2500-2250 a.C.", font=font(OSW, int(S * .045), 700), fill=INK, anchor="mm")
        if name == "layers6":
            d.text(P(.43, .1 + .085 * 3 + .042), "TROIA VI-VII · ETÀ DI PRIAMO?", font=font(OSW, int(S * .04), 700), fill=INK, anchor="mm")
    elif name == "goblet":                               # coppa d'oro a due anse (schema)
        d.polygon([P(.3, .2), P(.7, .2), P(.64, .7), P(.36, .7)], fill=GD, outline=GDD, width=lw)
        d.arc([P(.12, .26), P(.38, .56)], 90, 270, fill=GDD, width=lw * 3); d.arc([P(.62, .26), P(.88, .56)], 270, 90, fill=GDD, width=lw * 3)
        d.rectangle([P(.46, .7), P(.54, .8)], fill=GD); d.ellipse([P(.32, .78), P(.68, .86)], fill=GD, outline=GDD, width=lw)
        d.line([P(.36, .3), P(.4, .62)], fill=GDL, width=lw * 2)
    elif name == "sauce":                                # vaso a "salsiera" d'oro (schema)
        d.ellipse([P(.18, .34), P(.82, .74)], fill=GD, outline=GDD, width=lw)
        d.polygon([P(.08, .38), P(.3, .42), P(.26, .5)], fill=GD, outline=GDD); d.polygon([P(.92, .38), P(.7, .42), P(.74, .5)], fill=GD, outline=GDD)
        d.ellipse([P(.38, .72), P(.62, .82)], fill=GDD)
    elif name == "rings":                                # migliaia di anellini e bottoni
        import random
        r = random.Random(7)
        for _ in range(160):
            x, y = r.uniform(.1, .9), r.uniform(.15, .85); rr = r.uniform(.015, .03)
            d.ellipse([P(x - rr, y - rr), P(x + rr, y + rr)], outline=GD, width=max(2, lw))
    elif name == "hoard":                                # il tesoro insieme (schema)
        _diadem(d, P, S, lw, .5, .12, .6, 11)
        d.polygon([P(.12, .6), P(.34, .6), P(.31, .86), P(.15, .86)], fill=GD, outline=GDD, width=lw)
        d.ellipse([P(.4, .62), P(.66, .86)], fill=(190, 190, 200, 255), outline=GRY, width=lw)
        d.polygon([P(.72, .62), P(.9, .62), P(.86, .86), P(.76, .86)], fill=(190, 120, 70, 255), outline=INK, width=lw)
    elif name == "shawl":                                # scialle annodato (la storia raccontata da Schliemann)
        d.polygon([P(.1, .5), P(.5, .2), P(.9, .5), P(.76, .86), P(.24, .86)], fill=(170, 60, 70, 255), outline=INK, width=lw)
        for j in range(8): d.line([P(.24 + .07 * j, .86), P(.22 + .07 * j, .95)], fill=(170, 60, 70, 255), width=lw)
        d.ellipse([P(.42, .16), P(.58, .3)], fill=(150, 50, 60, 255), outline=INK, width=lw)
        d.ellipse([P(.42, .52), P(.5, .58)], fill=GD); d.ellipse([P(.56, .6), P(.64, .66)], fill=GD)
    elif name == "shawl_x":
        out = spic70("shawl", size).copy(); dd = ImageDraw.Draw(out); s_ = size
        dd.line([(s_ * .12, s_ * .12), (s_ * .88, s_ * .88)], fill=RD, width=max(3, s_ // 18)); dd.line([(s_ * .88, s_ * .12), (s_ * .12, s_ * .88)], fill=RD, width=max(3, s_ // 18))
        _c70[k] = out; return out
    elif name in ("crate70", "crate3"):                  # cassa (o tre casse) di legno
        boxes = [(.2, .3, .8, .8)] if name == "crate70" else [(.04, .45, .36, .85), (.36, .45, .68, .85), (.2, .12, .52, .45)]
        for (a, b, c, e) in boxes:
            d.rectangle([P(a, b), P(c, e)], fill=WOOD, outline=WOODD, width=lw * 2)
            for j in range(1, 4): d.line([P(a, b + (e - b) * j / 4), P(c, b + (e - b) * j / 4)], fill=WOODD, width=lw)
            d.line([P(a, b), P(c, e)], fill=WOODD, width=lw * 2)
        if name == "crate70":
            d.text(P(.5, .55), "?", font=font(SERIF, int(S * .2), 700), fill=PAP, anchor="mm")
    elif name == "flak":                                 # torre antiaerea in cemento (schema)
        d.rectangle([P(.18, .22), P(.82, .9)], fill=CONC, outline=INK, width=lw)
        for (x, y) in ((.18, .16), (.62, .16)): d.rectangle([P(x, y), P(x + .2, y + .12)], fill=CONCD, outline=INK, width=lw)
        for r in range(4):
            for c in range(4): d.rectangle([P(.26 + .14 * c, .32 + .14 * r), P(.32 + .14 * c, .36 + .14 * r)], fill=(70, 70, 74, 255))
        d.rectangle([P(.44, .76), P(.56, .9)], fill=(50, 50, 54, 255))
    elif name == "vault70":                              # deposito chiuso con sigillo
        d.rectangle([P(.12, .16), P(.88, .88)], fill=(90, 92, 100, 255), outline=INK, width=lw * 2)
        d.ellipse([P(.32, .34), P(.68, .7)], fill=(130, 132, 140, 255), outline=INK, width=lw * 2)
        for a in range(0, 360, 45):
            x, y = .5 + .13 * math.cos(math.radians(a)), .52 + .13 * math.sin(math.radians(a)); d.line([P(.5, .52), P(x, y)], fill=INK, width=lw)
        d.rectangle([P(.62, .74), P(.86, .84)], fill=RD); d.text(P(.74, .79), "SEGRETO", font=font(OSW, int(S * .045), 700), fill=PAP, anchor="mm")
    elif name == "book_troy":                            # libro illustrato con Troia in fiamme (schema)
        d.polygon([P(.08, .22), P(.5, .3), P(.5, .86), P(.08, .78)], fill=PAP, outline=INK, width=lw)
        d.polygon([P(.92, .22), P(.5, .3), P(.5, .86), P(.92, .78)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.56, .36), P(.86, .7)], fill=(60, 50, 60, 255))
        for x in (.6, .68, .76): d.rectangle([P(x, .52), P(x + .06, .7)], fill=(40, 34, 40, 255))
        for x in (.6, .7, .8): d.polygon([P(x, .52), P(x + .04, .38), P(x + .08, .52)], fill=(240, 120, 40, 255))
        for y in (.4, .48, .56, .64): d.line([P(.14, y), P(.44, y + .02)], fill=GRY, width=lw)
    elif name == "goldscale":                            # bilancia per polvere d'oro
        d.line([P(.5, .18), P(.5, .82)], fill=INK, width=lw * 2); d.line([P(.2, .3), P(.8, .3)], fill=INK, width=lw * 2)
        for x in (.2, .8):
            d.line([P(x, .3), P(x - .1, .52)], fill=INK, width=lw); d.line([P(x, .3), P(x + .1, .52)], fill=INK, width=lw)
            d.chord([P(x - .14, .44), P(x + .14, .6)], 0, 180, fill=(180, 180, 186, 255), outline=INK)
        d.ellipse([P(.13, .46), P(.27, .52)], fill=GD); d.rectangle([P(.36, .82), P(.64, .88)], fill=INK)
    elif name == "indigo":                               # casse e barili di colorante indaco
        for j, x in enumerate((.1, .4, .7)):
            d.rectangle([P(x, .45), P(x + .24, .85)], fill=WOOD, outline=WOODD, width=lw)
            d.ellipse([P(x + .02, .38), P(x + .22, .52)], fill=(50, 60, 150, 255), outline=INK, width=lw)
        d.text(P(.5, .22), "INDACO", font=font(OSW, int(S * .1), 700), fill=(110, 130, 220, 255), anchor="mm")
    elif name == "wreck70":                              # nave nella tempesta (schema)
        for j in range(4): d.arc([P(-.1 + .3 * j, .7), P(.2 + .3 * j, .9)], 180, 360, fill=(90, 130, 190, 255), width=lw * 2)
        d.polygon([P(.2, .62), P(.8, .52), P(.72, .72), P(.26, .78)], fill=WOODD, outline=INK, width=lw)
        d.line([P(.48, .58), P(.36, .2)], fill=INK, width=lw * 2); d.polygon([P(.38, .24), P(.6, .4), P(.44, .52)], fill=PAP, outline=INK)
        d.line([P(.72, .1), P(.64, .28), P(.74, .3), P(.66, .46)], fill=(240, 220, 90, 255), width=lw * 2)
    elif name == "goldmask":                             # maschera d'oro (schema generico)
        d.polygon([P(.24, .16), P(.76, .16), P(.82, .5), P(.66, .86), P(.34, .86), P(.18, .5)], fill=GD, outline=GDD, width=lw * 2)
        for x in (.36, .64): d.line([P(x - .08, .4), P(x + .08, .4)], fill=GDD, width=lw * 2)
        d.line([P(.5, .42), P(.5, .62)], fill=GDD, width=lw * 2); d.line([P(.4, .72), P(.6, .72)], fill=GDD, width=lw * 2)
    elif name == "mausoleum":                            # tempietto funerario (schema)
        d.rectangle([P(.14, .66), P(.86, .9)], fill=(220, 214, 200, 255), outline=INK, width=lw)
        d.polygon([P(.14, .3), P(.5, .14), P(.86, .3)], fill=(230, 224, 210, 255), outline=INK)
        d.rectangle([P(.16, .3), P(.84, .36)], fill=(210, 204, 190, 255), outline=INK)
        for j in range(5): d.rectangle([P(.2 + .13 * j, .36), P(.26 + .13 * j, .66)], fill=(240, 236, 226, 255), outline=INK)
    elif name == "firman":                               # permesso ottomano con sigillo (schema)
        d.rectangle([P(.18, .1), P(.82, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "PERMESSO", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
        for y in (.32, .4, .48, .56): d.line([P(.26, y), P(.74, y)], fill=GRY, width=lw)
        d.text(P(.5, .66), "UNA PARTE ALLO STATO", font=font(OSW, int(S * .05), 700), fill=RD, anchor="mm")
        d.ellipse([P(.6, .72), P(.76, .86)], fill=(40, 110, 80, 255), outline=INK)
    elif name == "split":                                # metà e metà
        d.ellipse([P(.14, .14), P(.86, .86)], fill=GD, outline=INK, width=lw)
        d.pieslice([P(.14, .14), P(.86, .86)], 90, 270, fill=(40, 110, 80, 255), outline=INK)
        d.text(P(.33, .5), "STATO", font=font(OSW, int(S * .07), 700), fill=PAP, anchor="mm"); d.text(P(.67, .5), "SCAVO", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
    elif name == "photo70":                              # cornice di fotografia d'epoca con sagoma
        d.rectangle([P(.2, .1), P(.8, .9)], fill=(200, 184, 150, 255), outline=INK, width=lw * 2)
        d.ellipse([P(.4, .26), P(.6, .48)], fill=(120, 100, 80, 255)); d.polygon([P(.3, .86), P(.36, .52), P(.64, .52), P(.7, .86)], fill=(120, 100, 80, 255))
        _diadem(d, P, S, lw, .5, .28, .26, 7)
        d.text(P(.5, .95), "FOTO D'EPOCA · SCHEMA", font=font(OSW, int(S * .05), 700), fill=PAP, anchor="mm")
    elif name == "athens70":                             # casa signorile ad Atene (schema)
        d.rectangle([P(.12, .4), P(.88, .88)], fill=(232, 222, 200, 255), outline=INK, width=lw)
        d.polygon([P(.08, .4), P(.5, .2), P(.92, .4)], fill=(200, 120, 90, 255), outline=INK)
        for j in range(4): d.rectangle([P(.2 + .17 * j, .5), P(.28 + .17 * j, .66)], fill=(120, 150, 170, 255), outline=INK)
        d.rectangle([P(.44, .72), P(.56, .88)], fill=WOODD)
    elif name == "pushkin":                              # museo con colonnato (schema, non l'edificio reale)
        d.rectangle([P(.06, .3), P(.94, .86)], fill=(226, 222, 212, 255), outline=INK, width=lw)
        d.polygon([P(.3, .3), P(.5, .16), P(.7, .3)], fill=(210, 206, 196, 255), outline=INK)
        for j in range(6): d.rectangle([P(.32 + .066 * j, .34), P(.35 + .066 * j, .76)], fill=(244, 240, 230, 255), outline=INK)
        d.rectangle([P(.06, .76), P(.94, .86)], fill=(200, 196, 186, 255), outline=INK)
    elif name == "showcase":                             # vetrina con il diadema
        d.rectangle([P(.12, .12), P(.88, .7)], fill=(180, 210, 230, 90), outline=(200, 220, 240, 255), width=lw * 2)
        _diadem(d, P, S, lw, .5, .2, .6, 11)
        d.rectangle([P(.16, .7), P(.84, .9)], fill=(70, 60, 54, 255), outline=INK, width=lw)
    elif name == "flags3":                               # tre bandiere schematiche (Germania, Turchia, Grecia) - solo colori
        cols = [((20, 20, 20), (200, 30, 30), (240, 200, 40)), ((220, 30, 40), (220, 30, 40), (220, 30, 40)), ((40, 90, 180), (240, 240, 240), (40, 90, 180))]
        for j, cc in enumerate(cols):
            x = .08 + .3 * j
            d.line([P(x, .2), P(x, .86)], fill=INK, width=lw * 2)
            for r in range(3): d.rectangle([P(x, .22 + .1 * r), P(x + .24, .32 + .1 * r)], fill=cc[r] + (255,))
            if j == 1:
                d.ellipse([P(x + .05, .3), P(x + .15, .44)], fill=(240, 240, 240, 255)); d.ellipse([P(x + .08, .32), P(x + .16, .42)], fill=(220, 30, 40, 255))
        for j, t in enumerate(("GER", "TUR", "GRE")): d.text(P(.2 + .3 * j, .94), t, font=font(OSW, int(S * .06), 700), fill=PAP, anchor="mm")
    elif name == "spade":                                # pala e piccone incrociati
        d.line([P(.2, .85), P(.75, .2)], fill=WOOD, width=lw * 3); d.polygon([P(.7, .12), P(.88, .18), P(.82, .34), P(.68, .3)], fill=(170, 170, 176, 255), outline=INK)
        d.line([P(.8, .85), P(.3, .25)], fill=WOOD, width=lw * 3); d.arc([P(.12, .12), P(.5, .42)], 200, 340, fill=(170, 170, 176, 255), width=lw * 4)
    elif name == "law1998":                              # legge con sigillo
        d.rectangle([P(.2, .1), P(.8, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .22), "LEGGE · 1998", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
        for y in (.34, .42, .5, .58, .66): d.line([P(.28, y), P(.72, y)], fill=GRY, width=lw)
        d.ellipse([P(.38, .7), P(.62, .88)], fill=RD, outline=INK)
    elif name == "question70":
        d.ellipse([P(.14, .14), P(.86, .86)], fill=(60, 60, 70, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .52), "?", font=font(SERIF, int(S * .5), 700), fill=GD, anchor="mm")
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS)
    _c70[k] = out
    return out

_prev_icon_70 = fx.icon
def _icon_70(name, size, color=None):
    if isinstance(name, str):
        m = spic70(name, size)
        if m is not None: return m
    return _prev_icon_70(name, size, color)
fx.icon = _icon_70
g69.fx.icon = _icon_70
g68.fx.icon = _icon_70
try:
    import pon; pon.icon = _icon_70
except Exception:
    pass

def cover_folder70(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 70, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 070", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "L'ORO DI TROIA\nNASCOSTO 50 ANNI", font=font(SERIF, int(w * 0.07), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "TROIA · ATENE · BERLINO · MOSCA", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
