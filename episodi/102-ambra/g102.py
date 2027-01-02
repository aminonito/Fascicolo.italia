# Elementi grafici del caso 102 (la Camera d'ambra, 1701-2003).
# Tutto disegnato da codice: persone come SAGOME, palazzi e castelli come SCHEMI generici, l'ambra come tessere stilizzate.
# Nessuna foto, nessuna riproduzione della stanza reale: solo schemi ricostruiti.
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "101-parretti"))
for _d in ("100-horizon", "099-breitwieser", "098-piltdown", "097-bancorio", "096-whitney"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g101 import *
import g101, fx, fi

WPL.update({"Berlino": (13.40, 52.52), "Danzica": (18.65, 54.35), "San Pietroburgo": (30.32, 59.94), "Carskoe Selo": (30.40, 59.72),
            "Königsberg": (20.51, 54.71), "Brema": (8.80, 53.08), "Firenze": (11.25, 43.77), "Vienna": (16.37, 48.21),
            "Copenaghen": (12.57, 55.68), "Mosca": (37.62, 55.75), "Leningrado": (30.32, 59.94), "Kaliningrad": (20.51, 54.71),
            "Stoccolma": (18.07, 59.33), "Sambia": (20.1, 54.9), "Sassonia": (13.2, 51.0)})

_c102 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
AMB = (214, 132, 36, 255); AMB2 = (240, 170, 60, 255); AMB3 = (170, 90, 24, 255); WOOD = (150, 104, 62, 255); WHT = (240, 238, 232, 255)
BLU = (90, 140, 200, 255); STONE = (150, 146, 138, 255)


def amber_tiles(d, box, seed=1, dim=False, n=9):
    """riempie un riquadro di tessere d'ambra irregolari (stilizzate)"""
    x0, y0, x1, y1 = box; rnd = random.Random(seed)
    cols = [AMB, AMB2, AMB3, (226, 150, 50, 255), (200, 116, 30, 255)]
    if dim: cols = [(90, 80, 70, 255), (100, 90, 78, 255), (80, 72, 64, 255)]
    w = (x1 - x0) / n; hh = w * 0.8; rows = max(1, int((y1 - y0) / hh))
    for r in range(rows):
        for c in range(n):
            xa = x0 + c * w + rnd.uniform(0, w * .08); ya = y0 + r * hh + rnd.uniform(0, hh * .08)
            d.polygon([(xa, ya), (xa + w * .95, ya + rnd.uniform(0, 3)), (xa + w * .92, ya + hh * .95), (xa + rnd.uniform(0, 4), ya + hh * .9)],
                      fill=rnd.choice(cols), outline=(110, 60, 20, 255))


def spic102(name, size):
    k = (name, size)
    if k in _c102: return _c102[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    cap = lambda t: d.text(P(.5, .94), t, font=f(.05), fill=PAP, anchor="mm")
    if name == "panel102":  # un pannello d'ambra con cornice dorata
        d.rectangle([P(.2, .06), P(.8, .84)], fill=GD, outline=INK, width=lw)
        amber_tiles(d, (.24 * S, .1 * S, .76 * S, .8 * S), seed=3, n=7)
        d.rectangle([P(.34, .3), P(.66, .56)], fill=(180, 110, 30, 255), outline=GD, width=lw * 2)
        d.ellipse([P(.42, .36), P(.58, .5)], fill=AMB2, outline=INK, width=lw)
        cap("UN PANNELLO D'AMBRA · SCHEMA")
    elif name == "nugget102":  # ambra grezza
        d.polygon([P(.2, .5), P(.32, .26), P(.58, .2), P(.8, .36), P(.78, .64), P(.5, .78), P(.26, .7)], fill=AMB, outline=AMB3)
        d.polygon([P(.34, .34), P(.52, .28), P(.62, .4), P(.44, .46)], fill=(250, 200, 110, 200))
        cap("AMBRA GREZZA · SCHEMA")
    elif name == "pine102":  # resina che cola da un pino: l'ambra è resina fossile
        d.rectangle([P(.42, .3), P(.58, .82)], fill=WOOD, outline=INK, width=lw)
        d.polygon([P(.5, .04), P(.2, .36), P(.8, .36)], fill=(60, 110, 60, 255), outline=INK)
        d.polygon([P(.5, .16), P(.16, .5), P(.84, .5)], fill=(70, 120, 66, 255), outline=INK)
        for y in (.56, .66): d.ellipse([P(.55, y), P(.62, y + .07)], fill=AMB2, outline=AMB3)
        d.text(P(.5, .88), "RESINA FOSSILE · SCHEMA", font=f(.05), fill=GD, anchor="mm")
    elif name == "coast102":  # la costa del Baltico dove si raccoglie
        d.rectangle([P(0, .2), P(1, .6)], fill=(50, 90, 140, 255))
        for j in range(5): d.arc([P(.05 + j * .2, .5), P(.25 + j * .2, .64)], 180, 360, fill=WHT, width=lw)
        d.rectangle([P(0, .6), P(1, .84)], fill=(210, 190, 140, 255))
        rnd = random.Random(4)
        for _ in range(14):
            x, y = rnd.uniform(.05, .95), rnd.uniform(.64, .8); d.ellipse([P(x, y), P(x + .04, y + .03)], fill=AMB)
        cap("LA COSTA DEL BALTICO · SCHEMA")
    elif name == "palace102":  # un grande palazzo barocco, generico
        d.rectangle([P(.04, .4), P(.96, .8)], fill=(120, 160, 210, 255), outline=INK, width=lw)
        for j in range(12):
            x = .07 + j * .075; d.rectangle([P(x, .48), P(x + .04, .62)], fill=WHT, outline=INK)
            d.rectangle([P(x + .012, .4), P(x + .028, .8)], fill=(240, 236, 226, 255))
        d.rectangle([P(.4, .28), P(.6, .4)], fill=(120, 160, 210, 255), outline=INK, width=lw)
        d.ellipse([P(.46, .14), P(.54, .3)], fill=GD, outline=INK, width=lw)
        d.rectangle([P(0, .8), P(1, .83)], fill=(110, 140, 90, 255))
        cap("UN PALAZZO DEGLI ZAR · SCHEMA")
    elif name == "berlin102":  # residenza reale prussiana, generica
        d.rectangle([P(.1, .36), P(.9, .8)], fill=(214, 196, 160, 255), outline=INK, width=lw)
        d.rectangle([P(.42, .16), P(.58, .36)], fill=(214, 196, 160, 255), outline=INK, width=lw)
        d.ellipse([P(.44, .06), P(.56, .2)], fill=(90, 130, 110, 255), outline=INK, width=lw)
        for j in range(9): d.rectangle([P(.14 + j * .085, .46), P(.19 + j * .085, .62)], fill=(70, 80, 100, 255), outline=INK)
        cap("UNA RESIDENZA REALE · SCHEMA")
    elif name == "carver102":  # banco dell'intagliatore con scalpelli
        d.rectangle([P(.08, .56), P(.92, .64)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.14, .64), P(.2, .84)], fill=WOOD); d.rectangle([P(.8, .64), P(.86, .84)], fill=WOOD)
        for j in range(4):
            x = .2 + j * .09; d.rectangle([P(x, .3), P(x + .025, .52)], fill=(190, 190, 196, 255), outline=INK); d.rectangle([P(x - .01, .42), P(x + .035, .54)], fill=WOOD, outline=INK)
        amber_tiles(d, (.6 * S, .38 * S, .86 * S, .55 * S), seed=7, n=4)
        cap("LA BOTTEGA DELL'AMBRA · SCHEMA")
    elif name == "gift102":
        d.rectangle([P(.18, .4), P(.82, .82)], fill=RD, outline=INK, width=lw)
        d.rectangle([P(.14, .3), P(.86, .42)], fill=(220, 70, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.46, .3), P(.54, .82)], fill=GD)
        d.ellipse([P(.32, .14), P(.5, .3)], outline=GD, width=lw * 3); d.ellipse([P(.5, .14), P(.68, .3)], outline=GD, width=lw * 3)
        cap("UN DONO DIPLOMATICO · SCHEMA")
    elif name == "crates102":  # casse di legno
        for (x, y) in ((.08, .5), (.38, .5), (.68, .5), (.23, .24), (.53, .24)):
            d.rectangle([P(x, y), P(x + .26, y + .26)], fill=(176, 130, 80, 255), outline=INK, width=lw)
            d.line([P(x, y), P(x + .26, y + .26)], fill=INK, width=lw); d.line([P(x + .26, y), P(x, y + .26)], fill=INK, width=lw)
        cap("CASSE DI LEGNO · SCHEMA")
    elif name == "paperwall102":  # parete coperta di carta
        d.rectangle([P(.1, .08), P(.9, .84)], fill=GD, outline=INK, width=lw)
        amber_tiles(d, (.14 * S, .12 * S, .86 * S, .8 * S), seed=9, n=8)
        for j in range(5):
            d.rectangle([P(.14 + j * .145, .12), P(.27 + j * .145, .8)], fill=(222, 214, 196, 240), outline=(180, 170, 150, 255))
        d.polygon([P(.7, .12), P(.86, .12), P(.86, .3)], fill=(0, 0, 0, 0))
        cap("LA CARTA SOPRA L'AMBRA · SCHEMA")
    elif name == "crack102":  # ambra fragile che si crepa
        amber_tiles(d, (.16 * S, .2 * S, .84 * S, .76 * S), seed=11, n=6)
        for (a, b, c2, e) in ((.3, .2, .45, .5), (.45, .5, .4, .76), (.45, .5, .7, .62), (.62, .2, .56, .4)):
            d.line([P(a, b), P(c2, e)], fill=INK, width=lw * 2)
        cap("AMBRA SECCA E FRAGILE · SCHEMA")
    elif name == "castle102":  # un castello con torre, generico
        d.rectangle([P(.1, .4), P(.9, .8)], fill=(170, 100, 80, 255), outline=INK, width=lw)
        d.rectangle([P(.66, .12), P(.82, .4)], fill=(170, 100, 80, 255), outline=INK, width=lw)
        d.polygon([P(.64, .12), P(.74, .02), P(.84, .12)], fill=(80, 90, 90, 255), outline=INK)
        for j in range(8): d.rectangle([P(.1 + j * .1, .34), P(.16 + j * .1, .4)], fill=(170, 100, 80, 255), outline=INK)
        for j in range(5): d.rectangle([P(.16 + j * .1, .5), P(.2 + j * .1, .6)], fill=(60, 60, 70, 255))
        d.rectangle([P(.34, .64), P(.46, .8)], fill=(50, 40, 30, 255))
        cap("UN CASTELLO · SCHEMA")
    elif name == "ruins102":  # rovine
        d.polygon([P(.1, .8), P(.1, .5), P(.2, .42), P(.24, .56), P(.34, .36), P(.4, .6), P(.52, .48), P(.6, .7), P(.7, .3), P(.78, .5), P(.9, .56), P(.9, .8)], fill=(110, 90, 80, 255), outline=INK)
        for j in range(8):
            x = .15 + j * .1; d.ellipse([P(x, .72), P(x + .06, .78)], fill=(90, 80, 74, 255))
        d.rectangle([P(0, .8), P(1, .84)], fill=(70, 66, 60, 255))
        cap("ROVINE · SCHEMA")
    elif name == "plane102":  # aereo generico in volo notturno
        d.rectangle([P(0, .05), P(1, .8)], fill=(26, 30, 50, 255))
        for j in range(12):
            r_ = random.Random(j); x, y = r_.uniform(.05, .95), r_.uniform(.08, .5); d.ellipse([P(x, y), P(x + .01, y + .01)], fill=WHT)
        d.polygon([P(.2, .5), P(.8, .44), P(.84, .47), P(.24, .54)], fill=(90, 96, 104, 255), outline=INK)
        d.polygon([P(.46, .47), P(.56, .28), P(.62, .28), P(.58, .46)], fill=(110, 116, 124, 255), outline=INK)
        d.polygon([P(.48, .5), P(.58, .66), P(.64, .66), P(.6, .49)], fill=(110, 116, 124, 255), outline=INK)
        cap("UN BOMBARDIERE · SAGOMA")
    elif name == "letter102":
        d.rectangle([P(.2, .08), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .16), "12 GENNAIO 1945", font=f(.06), fill=INK, anchor="mm")
        for q in range(8): d.line([P(.26, .28 + q * .06), P(.74, .28 + q * .06)], fill=GRY, width=lw)
        d.text(P(.5, .8), "ULTIMA NOTIZIA", font=f(.06), fill=RD, anchor="mm")
        cap("RICOSTRUZIONE GRAFICA")
    elif name == "question102":
        d.ellipse([P(.18, .1), P(.82, .74)], fill=(40, 36, 32, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .44), "?", font=f(.5), fill=AMB2, anchor="mm")
        cap("DOVE È FINITA?")
    elif name == "mine102":  # ingresso di miniera
        d.rectangle([P(0, .2), P(1, .82)], fill=(110, 96, 80, 255))
        d.polygon([P(.3, .82), P(.3, .42), P(.5, .3), P(.7, .42), P(.7, .82)], fill=(20, 18, 16, 255), outline=WOOD)
        d.rectangle([P(.28, .4), P(.72, .44)], fill=WOOD); d.rectangle([P(.28, .4), P(.32, .82)], fill=WOOD); d.rectangle([P(.68, .4), P(.72, .82)], fill=WOOD)
        d.line([P(.36, .82), P(.44, .6)], fill=GRY, width=lw); d.line([P(.64, .82), P(.56, .6)], fill=GRY, width=lw)
        cap("UNA MINIERA · SCHEMA")
    elif name == "wreck102":  # relitto sul fondale
        d.rectangle([P(0, .04), P(1, .84)], fill=(20, 50, 80, 255))
        d.polygon([P(.14, .7), P(.3, .56), P(.84, .6), P(.8, .76), P(.2, .78)], fill=(70, 70, 66, 255), outline=INK)
        d.rectangle([P(.46, .44), P(.54, .58)], fill=(80, 80, 76, 255), outline=INK)
        for j in range(5):
            x = .2 + j * .14; d.ellipse([P(x, .2 - j * .02), P(x + .03, .23 - j * .02)], outline=(200, 220, 240, 255), width=lw)
        d.rectangle([P(0, .78), P(1, .84)], fill=(150, 140, 110, 255))
        cap("UN RELITTO NEL BALTICO · SCHEMA")
    elif name == "mosaic102":  # mosaico di pietre in cornice (figure stilizzate, non la scena reale)
        d.rectangle([P(.14, .08), P(.86, .8)], fill=GD, outline=INK, width=lw)
        d.rectangle([P(.2, .14), P(.8, .74)], fill=(120, 150, 110, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .14), P(.8, .36)], fill=(150, 180, 200, 255))
        rnd = random.Random(5)
        for _ in range(60):
            x, y = rnd.uniform(.2, .78), rnd.uniform(.14, .72); c = rnd.choice([(100, 140, 90), (130, 160, 110), (150, 180, 200), (170, 150, 120)])
            d.rectangle([P(x, y), P(x + .02, y + .02)], fill=c + (255,))
        for x in (.36, .6): d.ellipse([P(x, .42), P(x + .08, .5)], fill=(210, 180, 150, 255)); d.rectangle([P(x + .01, .5), P(x + .07, .68)], fill=(160, 80, 70, 255))
        cap("MOSAICO DI PIETRE · SCHEMA")
    elif name == "commode102":  # cassettone laccato
        d.rectangle([P(.16, .3), P(.84, .76)], fill=(110, 50, 40, 255), outline=INK, width=lw)
        for j in range(3):
            y = .34 + j * .14; d.rectangle([P(.2, y), P(.8, y + .11)], fill=(140, 66, 50, 255), outline=GD, width=lw)
            d.ellipse([P(.47, y + .04), P(.53, y + .07)], fill=GD)
        d.rectangle([P(.2, .76), P(.26, .84)], fill=INK); d.rectangle([P(.74, .76), P(.8, .84)], fill=INK)
        cap("UN CASSETTONE · SCHEMA")
    elif name == "photo102":  # fotografie d'archivio
        for j, (x, y, r) in enumerate(((.14, .2, -6), (.3, .16, 4), (.46, .24, -3))):
            ph = Image.new("RGBA", (int(S * .4), int(S * .46)), (240, 238, 230, 255)); pd = ImageDraw.Draw(ph)
            pd.rectangle([S * .02, S * .02, S * .38, S * .36], fill=(120 + 20 * j, 120 + 20 * j, 120 + 20 * j, 255))
            for q in range(4): pd.rectangle([S * (.04 + q * .085), S * .06, S * (.1 + q * .085), S * .32], fill=(160, 160, 160, 255))
            ph = ph.rotate(r, expand=True); im.alpha_composite(ph, (int(S * x), int(S * y)))
        cap("VECCHIE FOTOGRAFIE · SCHEMA")
    elif name == "workshop102":  # laboratorio di restauro
        d.rectangle([P(.06, .6), P(.94, .68)], fill=WOOD, outline=INK, width=lw)
        amber_tiles(d, (.1 * S, .3 * S, .5 * S, .58 * S), seed=13, n=5)
        d.rectangle([P(.56, .34), P(.9, .58)], fill=PAP, outline=INK, width=lw)
        for q in range(5): d.line([P(.6, .38 + q * .04), P(.86, .38 + q * .04)], fill=GRY, width=lw)
        d.ellipse([P(.7, .12), P(.84, .26)], fill=(250, 240, 180, 255)); d.line([P(.77, .26), P(.77, .34)], fill=INK, width=lw)
        cap("IL LABORATORIO · SCHEMA")
    elif name == "scale102":  # bilancia con il peso
        d.rectangle([P(.2, .62), P(.8, .78)], fill=(90, 96, 104, 255), outline=INK, width=lw)
        d.text(P(.5, .7), "6 T", font=f(.1), fill=GD, anchor="mm")
        for j in range(6):
            x = .24 + (j % 3) * .18; y = .44 - (j // 3) * .14; d.polygon([P(x, y + .16), P(x + .04, y), P(x + .14, y + .02), P(x + .16, y + .16)], fill=AMB, outline=AMB3)
        cap("CIRCA 6 TONNELLATE · SCHEMA")
    elif name == "dollar102":
        d.ellipse([P(.18, .12), P(.82, .76)], fill=(70, 120, 70, 255), outline=INK, width=lw)
        d.text(P(.5, .44), "$", font=f(.4), fill=PAP, anchor="mm")
        cap("DOLLARI · STIMA")
    elif name == "soldiers102":  # granatieri come sagome
        for j in range(5):
            x = .12 + j * .16; d.ellipse([P(x + .03, .26), P(x + .09, .34)], fill=(60, 56, 52, 255))
            d.polygon([P(x + .02, .26), P(x + .06, .1), P(x + .1, .26)], fill=RD, outline=INK)
            d.rectangle([P(x + .02, .34), P(x + .1, .6)], fill=(50, 80, 60, 255), outline=INK)
            d.rectangle([P(x + .03, .6), P(x + .05, .8)], fill=INK); d.rectangle([P(x + .07, .6), P(x + .09, .8)], fill=INK)
        cap("SOLDATI DI ALTA STATURA · SAGOME")
    elif name == "shake102":
        d.rounded_rectangle([P(.06, .42), P(.5, .58)], radius=int(S * .05), fill=(60, 70, 110, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.5, .42), P(.94, .58)], radius=int(S * .05), fill=(110, 50, 50, 255), outline=INK, width=lw)
        d.ellipse([P(.4, .38), P(.6, .62)], fill=(220, 190, 160, 255), outline=INK, width=lw)
        cap("UN'ALLEANZA · SCHEMA")
    elif name == "mirror102":
        d.rectangle([P(.3, .06), P(.7, .84)], fill=GD, outline=INK, width=lw)
        d.rectangle([P(.34, .1), P(.66, .8)], fill=(190, 210, 225, 255))
        d.line([P(.38, .2), P(.5, .1)], fill=WHT, width=lw * 2); d.line([P(.4, .34), P(.6, .16)], fill=WHT, width=lw)
        cap("SPECCHI E ORO · SCHEMA")
    elif name == "candle102":
        for j, x in enumerate((.28, .5, .72)):
            d.rectangle([P(x - .04, .4 - j % 2 * .06), P(x + .04, .78)], fill=(240, 230, 200, 255), outline=INK, width=lw)
            d.ellipse([P(x - .03, .28 - j % 2 * .06), P(x + .03, .4 - j % 2 * .06)], fill=(255, 200, 80, 255))
        d.rectangle([P(.16, .78), P(.84, .82)], fill=GD)
        cap("LA LUCE DELLE CANDELE · SCHEMA")
    elif name == "tank102":  # invasione: frecce su una carta, niente armi
        d.rectangle([P(.06, .1), P(.94, .82)], fill=(80, 90, 70, 255), outline=INK, width=lw)
        for j in range(3):
            y = .28 + j * .18; d.line([P(.14, y), P(.72, y - .04)], fill=RD, width=lw * 4); d.polygon([P(.72, y - .1), P(.86, y - .05), P(.72, y + .02)], fill=RD)
        cap("22 GIUGNO 1941 · L'INVASIONE · SCHEMA")
    elif name == "search102":  # cercatori: lente su una mappa
        d.rectangle([P(.08, .12), P(.8, .76)], fill=PAP, outline=INK, width=lw)
        for q in range(5): d.line([P(.12, .2 + q * .12), P(.76, .24 + q * .1)], fill=(180, 170, 150, 255), width=lw)
        for (x, y) in ((.2, .3), (.5, .5), (.66, .26), (.34, .62)): d.text(P(x, y), "X", font=f(.08), fill=RD, anchor="mm")
        d.ellipse([P(.5, .44), P(.84, .78)], outline=INK, width=lw * 3); d.line([P(.8, .74), P(.94, .9)], fill=INK, width=lw * 5)
        cap("DECENNI DI RICERCHE · SCHEMA")
    elif name == "police102":
        d.rectangle([P(.2, .2), P(.8, .78)], fill=(40, 60, 110, 255), outline=INK, width=lw)
        d.polygon([P(.5, .28), P(.62, .4), P(.58, .6), P(.5, .66), P(.42, .6), P(.38, .4)], fill=GD, outline=INK)
        d.text(P(.5, .48), "P", font=f(.12), fill=INK, anchor="mm")
        cap("LA POLIZIA · SCHEMA GENERICO")
    elif name == "sale102":  # tentativo di vendita: cartellino del prezzo
        d.polygon([P(.2, .3), P(.66, .3), P(.86, .5), P(.66, .7), P(.2, .7)], fill=PAP, outline=INK)
        d.ellipse([P(.68, .46), P(.76, .54)], fill=(30, 34, 40, 255))
        d.text(P(.42, .5), "IN VENDITA", font=f(.08), fill=RD, anchor="mm")
        cap("QUALCUNO CERCA DI VENDERLO")
    elif name == "return102":  # ritorno: pacco verso il palazzo
        d.rectangle([P(.08, .44), P(.34, .68)], fill=(176, 130, 80, 255), outline=INK, width=lw)
        d.line([P(.4, .56), P(.62, .56)], fill=RD, width=lw * 4); d.polygon([P(.62, .5), P(.7, .56), P(.62, .62)], fill=RD)
        d.rectangle([P(.72, .4), P(.94, .72)], fill=(120, 160, 210, 255), outline=INK, width=lw)
        cap("IL RITORNO · 2000")
    elif name == "leaders102":  # cerimonia: due sagome e un nastro
        for x in (.32, .68):
            d.ellipse([P(x - .06, .26), P(x + .06, .38)], fill=(60, 56, 52, 255)); d.rectangle([P(x - .08, .38), P(x + .08, .72)], fill=(40, 44, 60, 255), outline=INK)
        d.line([P(.1, .56), P(.9, .56)], fill=RD, width=lw * 4)
        cap("L'INAUGURAZIONE · SAGOME")
    elif name == "cake102":  # 300 anni della città
        d.rectangle([P(.2, .5), P(.8, .78)], fill=(240, 220, 200, 255), outline=INK, width=lw)
        d.rectangle([P(.28, .34), P(.72, .5)], fill=(240, 200, 190, 255), outline=INK, width=lw)
        d.text(P(.5, .64), "300", font=f(.12), fill=RD, anchor="mm")
        for x in (.36, .5, .64): d.rectangle([P(x - .01, .22), P(x + .01, .34)], fill=BLU); d.ellipse([P(x - .015, .17), P(x + .015, .22)], fill=(255, 200, 80, 255))
        cap("300 ANNI DELLA CITTÀ")
    elif name == "law102":  # regole del mercato: registro delle opere rubate (generico)
        d.rectangle([P(.16, .08), P(.84, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .16), "OPERE RICERCATE", font=f(.06), fill=INK, anchor="mm")
        for q in range(5):
            y = .26 + q * .11; d.rectangle([P(.2, y), P(.32, y + .08)], fill=(150, 140, 120, 255)); d.line([P(.36, y + .04), P(.8, y + .04)], fill=GRY, width=lw)
        cap("UN ELENCO · SCHEMA GENERICO")
    elif name == "hourglass102":
        d.polygon([P(.3, .1), P(.7, .1), P(.52, .46), P(.7, .82), P(.3, .82), P(.48, .46)], fill=(220, 230, 240, 120), outline=INK)
        d.polygon([P(.36, .16), P(.64, .16), P(.5, .42)], fill=AMB2); d.polygon([P(.34, .8), P(.66, .8), P(.5, .62)], fill=AMB2)
        d.rectangle([P(.26, .06), P(.74, .1)], fill=WOOD); d.rectangle([P(.26, .82), P(.74, .86)], fill=WOOD)
        cap("PIÙ DI 20 ANNI DI LAVORO")
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c102[k] = im
    return im


# ---------------- SCENOGRAFIA PRINCIPALE: la parete della stanza, che si monta, si copre, si svuota e si ricompone
ROOM = {1: "BERLINO · I PRIMI PANNELLI", 2: "IL DONO A PIETRO · 1716", 3: "CARSKOE SELO · 1755", 4: "SPECCHI, ORO E MOSAICI", 5: "COPERTA DI CARTA · 1941",
        6: "SMONTATA IN 36 ORE", 7: "IN CASSA VERSO KÖNIGSBERG", 8: "ESPOSTA NEL CASTELLO", 9: "DI NUOVO IN CASSA", 10: "SPARITA · 1945",
        11: "UN MOSAICO RITROVATO · 1997", 12: "LA RICOSTRUZIONE", 13: "31 MAGGIO 2003 · LA COPIA"}

def room102_img(n, W_=1400, H_=640):
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fs = font(COURR, 22)
    # parete
    wx0, wy0, wx1, wy1 = 60, 80, 1000, 580
    d.rectangle([wx0, wy0, wx1, wy1], fill=(58, 52, 46, 255), outline=INK, width=4)
    npan = 5; pw = (wx1 - wx0 - 60) / npan
    full = n in (3, 4, 8, 13) or (n == 12)
    for j in range(npan):
        x0 = wx0 + 30 + j * pw; box = (x0 + 8, wy0 + 30, x0 + pw - 8, wy1 - 30)
        if n in (1, 2) and j >= (3 if n == 1 else 5):
            d.rectangle(box, outline=(110, 100, 90, 255), width=2); continue
        if n in (6, 7, 9, 10, 11):
            d.rectangle(box, outline=(150, 140, 120, 255), width=2)
            d.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), "VUOTO", font=font(OSW, 26, 700), fill=(120, 110, 100, 255), anchor="mm")
            continue
        if n == 12 and j >= 3:
            d.rectangle(box, outline=(150, 140, 120, 255), width=2); d.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), "IN CORSO", font=font(OSW, 24, 700), fill=GD, anchor="mm"); continue
        d.rectangle(box, fill=GD, outline=INK, width=3)
        amber_tiles(d, (box[0] + 8, box[1] + 8, box[2] - 8, box[3] - 8), seed=20 + j, n=5)
        if n == 5:
            d.rectangle(box, fill=(222, 214, 196, 255), outline=(170, 160, 140, 255), width=2)
        if n >= 4 and n != 5 and j in (1, 3):
            d.rectangle([box[0] + 20, box[1] + 120, box[2] - 20, box[1] + 240], fill=(120, 150, 110, 255), outline=GD, width=4)
    if n >= 4 and n not in (5, 6, 7, 9, 10, 11):
        for x in (wx0 + 14, wx1 - 14):
            d.rectangle([x - 10, wy0 + 30, x + 10, wy1 - 30], fill=(190, 210, 225, 255), outline=GD, width=3)
    # pannello laterale con lo stato
    d.rectangle([1040, 80, 1360, 580], fill=(20, 18, 16, 255), outline=GD, width=3)
    d.text((1200, 112), "LA STANZA", font=font(OSW, 32, 700), fill=GD, anchor="mm")
    y = 160
    for k_, t in ROOM.items():
        if k_ > n: break
        if n - k_ > 7: continue
        d.text((1060, y), t, font=font(OSW, 21, 700), fill=(RD if k_ == n else PAP), anchor="lm"); y += 52
    if n in (6, 7, 9):
        for j in range(3):
            x = 120 + j * 300
            d.rectangle([x, 470, x + 180, 560], fill=(176, 130, 80, 255), outline=INK, width=3)
            d.line([(x, 470), (x + 180, 560)], fill=INK, width=2); d.line([(x + 180, 470), (x, 560)], fill=INK, width=2)
    if n == 10:
        d.text((530, 330), "?", font=font(OSW, 220, 700), fill=AMB2, anchor="mm")
    if n == 11:
        d.rectangle([420, 250, 640, 430], fill=(120, 150, 110, 255), outline=GD, width=5)
        d.text((530, 460), "1 MOSAICO SU 4", font=font(OSW, 30, 700), fill=GD, anchor="mm")
    if n == 13:
        st = stamp_img("COPIA · 2003", size=44, rot=-6); im.alpha_composite(st, (360, 500))
    d.text((20, 20), "LA CAMERA D'AMBRA · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "parete stilizzata · non è la stanza reale · non in scala", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


def route102_img(n, W_=1400, H_=640):
    stops = [("BERLINO", "1701-1716"), ("SAN PIETROBURGO", "dal 1717"), ("CARSKOE SELO", "dal 1755"), ("KÖNIGSBERG", "ottobre 1941"),
             ("?", "dal 1945"), ("BREMA", "1997: un mosaico"), ("CARSKOE SELO", "2003: la copia")]
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    xs = [120 + j * 193 for j in range(7)]
    d.line([(xs[0], 320), (xs[-1], 320)], fill=(80, 80, 86, 255), width=6)
    for j, (c, s) in enumerate(stops):
        on = j < n; hl = (j == n - 1)
        if on and j: d.line([(xs[j - 1], 320), (xs[j], 320)], fill=(RD if j != 4 else (140, 140, 140, 255)), width=8)
        d.ellipse([xs[j] - 22, 298, xs[j] + 22, 342], fill=(RD if hl else (AMB if on else (90, 90, 96, 255))), outline=INK, width=3)
        y = 240 if j % 2 == 0 else 400
        d.text((xs[j], y), c, font=font(OSW, 28 if len(c) < 12 else 24, 700), fill=(WHT if on else (110, 110, 116, 255)), anchor="mm")
        if on: d.text((xs[j], y + 38), s, font=font(COURR, 22), fill=PAP, anchor="mm")
    d.text((20, 20), "IL VIAGGIO DELLA STANZA · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "tappe semplificate · non in scala · secondo le fonti citate", font=font(COURR, 22), fill=(170, 160, 140, 255), anchor="rs")
    return im


_prev_icon_102 = fx.icon
def _icon_102(name, size, color=None):
    if isinstance(name, str):
        m = spic102(name, size)
        if m is not None: return m
    return _prev_icon_102(name, size, color)
fx.icon = _icon_102
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_102
        except Exception: pass
