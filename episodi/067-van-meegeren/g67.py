# Elementi grafici del caso 067 (Han van Meegeren e i falsi Vermeer, 1889-1947). Tutto disegnato da codice:
# persone, luoghi, documenti e quadri sono SCHEMI stilizzati, non riproduzioni di opere. Nessuna foto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "066-sacco-vanzetti"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g66 import *
import g66, fx, fi

WPL.update({"Deventer": (6.16, 52.25), "Delft": (4.36, 52.01), "L'Aia": (4.30, 52.08), "Rotterdam": (4.48, 51.92), "Amsterdam": (4.90, 52.37),
            "Laren": (5.22, 52.26), "Roquebrune": (7.46, 43.76), "Nizza": (7.26, 43.70), "Parigi": (2.35, 48.86), "Berlino": (13.40, 52.52),
            "Austria": (13.77, 47.63), "Miniera di sale": (13.77, 47.63), "Bruxelles": (4.35, 50.85), "Londra": (-0.13, 51.51), "Pittsburgh": (-79.99, 40.44)})

_c67 = {}
INK7 = (24, 22, 20, 255); GOLD7 = (214, 176, 80, 255); RED7 = (196, 52, 40, 255); PAP7 = (236, 226, 200, 255)
DARK7 = (46, 40, 34, 255); BLUE7 = (60, 90, 150, 255); YEL7 = (222, 190, 90, 255); SKIN7 = (214, 180, 140, 255)

def _frame(d, P, lw, x0=.06, y0=.1, x1=.94, y1=.82):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=(150, 112, 50, 255), outline=INK7, width=lw * 2)
    d.rectangle([P(x0 + .05, y0 + .05), P(x1 - .05, y1 - .05)], fill=DARK7, outline=INK7, width=lw)

def _fig(d, P, x, y, s, col, lw):
    """figura seduta stilizzata (sagoma, nessuna riproduzione)"""
    d.ellipse([P(x - .035 * s, y - .17 * s), P(x + .035 * s, y - .1 * s)], fill=SKIN7, outline=INK7)
    d.polygon([P(x - .06 * s, y - .09 * s), P(x + .06 * s, y - .09 * s), P(x + .08 * s, y + .08 * s), P(x - .08 * s, y + .08 * s)], fill=col, outline=INK7)

def _note(d, P, S, txt="SCHEMA · NON È IL DIPINTO"):
    d.text(P(.5, .92), txt, font=font(OSW, int(S * .05), 700), fill=(200, 190, 170, 255), anchor="mm")

def spic67(name, size):
    k = (name, size)
    if k in _c67: return _c67[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    if name in ("emmaus", "emmaus_x", "emmaus_q"):      # una cena con quattro figure attorno a un tavolo (schema, non il dipinto)
        _frame(d, P, lw)
        d.polygon([P(.68, .2), P(.84, .2), P(.84, .5), P(.68, .5)], fill=(120, 110, 90, 255))   # finestra con la luce
        _fig(d, P, .3, .52, 1.3, BLUE7, lw); _fig(d, P, .5, .48, 1.4, (190, 60, 50, 255), lw); _fig(d, P, .7, .52, 1.3, YEL7, lw)
        d.rectangle([P(.18, .58), P(.82, .7)], fill=PAP7, outline=INK7, width=lw)
        d.ellipse([P(.44, .58), P(.56, .63)], fill=(190, 150, 90, 255), outline=INK7)
        if name == "emmaus_x":
            d.line([P(.1, .14), P(.9, .78)], fill=RED7, width=lw * 4); d.line([P(.9, .14), P(.1, .78)], fill=RED7, width=lw * 4)
        if name == "emmaus_q":
            d.text(P(.78, .36), "?", font=font(SERIF, int(S * .22), 700), fill=RED7, anchor="mm")
        _note(d, P, S)
    elif name in ("adultera", "adultera_x"):           # due figure in piedi e una terza (schema, non il dipinto)
        _frame(d, P, lw)
        _fig(d, P, .32, .6, 1.8, (150, 60, 50, 255), lw); _fig(d, P, .52, .6, 1.8, PAP7, lw); _fig(d, P, .7, .6, 1.6, (80, 90, 70, 255), lw)
        if name == "adultera_x":
            d.text(P(.5, .45), "FALSO", font=font(OSW, int(S * .16), 700), fill=RED7, anchor="mm")
        _note(d, P, S)
    elif name in ("vframe", "vframe_q", "vframe_doc"):  # interno con finestra e figura alla luce (schema "stile olandese", non un'opera)
        _frame(d, P, lw)
        d.polygon([P(.16, .2), P(.34, .2), P(.34, .5), P(.16, .5)], fill=(190, 190, 160, 255), outline=INK7)
        d.line([P(.25, .2), P(.25, .5)], fill=INK7, width=lw); d.line([P(.16, .35), P(.34, .35)], fill=INK7, width=lw)
        d.polygon([P(.16, .5), P(.34, .5), P(.6, .72), P(.16, .72)], fill=(110, 100, 80, 120))
        _fig(d, P, .55, .58, 1.7, BLUE7, lw)
        d.rectangle([P(.12, .66), P(.88, .72)], fill=(120, 100, 70, 255))
        if name == "vframe_q":
            d.text(P(.75, .4), "?", font=font(SERIF, int(S * .26), 700), fill=RED7, anchor="mm")
        if name == "vframe_doc":
            d.text(P(.75, .36), "?", font=font(SERIF, int(S * .2), 700), fill=GOLD7, anchor="mm")
        _note(d, P, S, "SCHEMA · STILE OLANDESE DEL SEICENTO")
    elif name == "saltmine":                           # galleria di una miniera con casse (schema)
        d.polygon([P(.06, .9), P(.06, .4), P(.2, .18), P(.8, .18), P(.94, .4), P(.94, .9)], fill=(150, 140, 130, 255), outline=INK7, width=lw)
        d.polygon([P(.3, .9), P(.3, .5), P(.4, .36), P(.6, .36), P(.7, .5), P(.7, .9)], fill=(40, 36, 34, 255))
        for j, (x, y) in enumerate([(.12, .72), (.2, .78), (.72, .74), (.8, .8), (.76, .62)]):
            d.rectangle([P(x, y), P(x + .12, y + .1)], fill=(170, 130, 80, 255), outline=INK7, width=lw)
        d.line([P(.38, .9), P(.46, .52)], fill=(120, 110, 100, 255), width=lw * 2); d.line([P(.62, .9), P(.54, .52)], fill=(120, 110, 100, 255), width=lw * 2)
        d.ellipse([P(.47, .24), P(.53, .3)], fill=(250, 220, 120, 255))
        d.text(P(.5, .1), "MINIERA DI SALE", font=font(OSW, int(S * .07), 700), fill=PAP7, anchor="mm")
    elif name == "windmill":                           # mulino a vento (schema: i Paesi Bassi)
        d.polygon([P(.38, .9), P(.44, .42), P(.56, .42), P(.62, .9)], fill=(150, 110, 70, 255), outline=INK7, width=lw)
        d.polygon([P(.42, .44), P(.5, .32), P(.58, .44)], fill=(90, 60, 40, 255), outline=INK7)
        c = (.5, .36)
        for a in (20, 110, 200, 290):
            r = math.radians(a); ex, ey = c[0] + .34 * math.cos(r), c[1] + .34 * math.sin(r)
            px, py = -math.sin(r) * .05, math.cos(r) * .05
            d.polygon([P(c[0] + .06 * math.cos(r), c[1] + .06 * math.sin(r)), P(ex, ey), P(ex + px, ey + py), P(c[0] + .06 * math.cos(r) + px, c[1] + .06 * math.sin(r) + py)], fill=PAP7, outline=INK7)
        d.ellipse([P(.47, .33), P(.53, .39)], fill=INK7)
        d.rectangle([P(.46, .76), P(.54, .9)], fill=(60, 40, 30, 255))
        d.line([P(.04, .9), P(.96, .9)], fill=(70, 120, 70, 255), width=lw * 3)
    elif name == "fiorini":                            # banconote generiche "fiorini" (schema, non una banconota reale)
        for j in range(3):
            o = j * .05
            d.rounded_rectangle([P(.12 + o, .26 + o), P(.82 + o, .62 + o)], S // 40, fill=(150, 170, 130, 255), outline=INK7, width=lw)
        d.ellipse([P(.26, .42), P(.36, .62)], outline=INK7, width=lw)
        d.text(P(.64, .53), "FIORINI", font=font(OSW, int(S * .075), 700), fill=INK7, anchor="mm")
        d.text(P(.5, .86), "SCHEMA · VALUTA GENERICA", font=font(OSW, int(S * .045), 700), fill=(200, 190, 170, 255), anchor="mm")
    elif name == "museum_nl":                          # museo con facciata in mattoni e torre (schema, nome generico)
        d.rectangle([P(.1, .4), P(.9, .86)], fill=(160, 90, 60, 255), outline=INK7, width=lw)
        d.rectangle([P(.42, .14), P(.58, .4)], fill=(150, 84, 56, 255), outline=INK7, width=lw)
        d.polygon([P(.4, .14), P(.5, .04), P(.6, .14)], fill=(70, 80, 90, 255), outline=INK7)
        for j in range(6): d.rectangle([P(.15 + j * .125, .5), P(.22 + j * .125, .66)], fill=(230, 220, 170, 255), outline=INK7)
        d.rectangle([P(.45, .7), P(.55, .86)], fill=(60, 40, 30, 255))
        d.text(P(.5, .94), "MUSEO · ROTTERDAM", font=font(OSW, int(S * .06), 700), fill=PAP7, anchor="mm")
    elif name == "paintwitness":                       # cavalletto con tela e tre testimoni (schema)
        d.line([P(.5, .2), P(.36, .88)], fill=(120, 80, 50, 255), width=lw * 3); d.line([P(.5, .2), P(.64, .88)], fill=(120, 80, 50, 255), width=lw * 3)
        d.rectangle([P(.3, .22), P(.7, .58)], fill=PAP7, outline=INK7, width=lw * 2)
        _fig(d, P, .44, .48, 1.2, (170, 60, 50, 255), lw); _fig(d, P, .56, .48, 1.2, BLUE7, lw)
        for x in (.12, .86):
            d.ellipse([P(x - .05, .5), P(x + .05, .6)], fill=SKIN7, outline=INK7)
            d.rectangle([P(x - .07, .6), P(x + .07, .88)], fill=(70, 70, 80, 255), outline=INK7)
        d.rectangle([P(.79, .66), P(.93, .76)], fill=PAP7, outline=INK7)
        d.text(P(.5, .96), "DIPINTO DAVANTI AI TESTIMONI · SCHEMA", font=font(OSW, int(S * .045), 700), fill=(200, 190, 170, 255), anchor="mm")
    elif name == "crates_art":                         # casse di quadri imballati (schema)
        for j, (x, y) in enumerate([(.1, .5), (.38, .46), (.64, .52), (.24, .7), (.52, .72)]):
            d.rectangle([P(x, y), P(x + .26, y + .2)], fill=(180, 140, 90, 255), outline=INK7, width=lw)
            d.line([P(x, y), P(x + .26, y + .2)], fill=(130, 100, 60, 255), width=lw)
        d.text(P(.5, .3), "QUADRI IMBALLATI", font=font(OSW, int(S * .07), 700), fill=PAP7, anchor="mm")
    elif name == "trade":                              # un quadro contro tanti quadri (schema dello scambio)
        d.rectangle([P(.06, .3), P(.36, .66)], fill=(150, 112, 50, 255), outline=INK7, width=lw * 2)
        d.rectangle([P(.1, .34), P(.32, .62)], fill=DARK7)
        d.text(P(.21, .48), "1", font=font(OSW, int(S * .14), 700), fill=GOLD7, anchor="mm")
        d.line([P(.4, .44), P(.58, .44)], fill=RED7, width=lw * 3); d.polygon([P(.58, .4), P(.64, .44), P(.58, .48)], fill=RED7)
        d.line([P(.64, .56), P(.46, .56)], fill=RED7, width=lw * 3); d.polygon([P(.46, .52), P(.4, .56), P(.46, .6)], fill=RED7)
        for j in range(9):
            x = .66 + (j % 3) * .1; y = .26 + (j // 3) * .14
            d.rectangle([P(x, y), P(x + .08, y + .11)], fill=(150, 112, 50, 255), outline=INK7)
        d.text(P(.5, .86), "1 QUADRO = PIÙ DI 100 QUADRI", font=font(OSW, int(S * .06), 700), fill=PAP7, anchor="mm")
    elif name == "magazine37":                         # rivista d'arte con articolo (ricostruzione)
        d.rectangle([P(.18, .08), P(.82, .92)], fill=PAP7, outline=INK7, width=lw)
        d.text(P(.5, .17), "RIVISTA D'ARTE · 1937", font=font(OSW, int(S * .06), 700), fill=INK7, anchor="mm")
        d.line([P(.24, .24), P(.76, .24)], fill=INK7, width=lw)
        d.rectangle([P(.26, .3), P(.74, .56)], fill=DARK7)
        _fig(d, P, .42, .48, .9, BLUE7, lw); _fig(d, P, .58, .48, .9, (190, 60, 50, 255), lw)
        for j in range(5): d.line([P(.26, .62 + j * .055), P(.74, .62 + j * .055)], fill=(120, 110, 100, 255), width=lw)
        d.text(P(.5, .97), "RICOSTRUZIONE GRAFICA", font=font(OSW, int(S * .045), 700), fill=(200, 190, 170, 255), anchor="mm")
    elif name == "heart":                              # cuore stilizzato (malattia, nessun dettaglio)
        d.ellipse([P(.18, .22), P(.52, .56)], fill=RED7); d.ellipse([P(.48, .22), P(.82, .56)], fill=RED7)
        d.polygon([P(.2, .44), P(.8, .44), P(.5, .84)], fill=RED7)
        d.line([P(.14, .56), P(.36, .56), P(.42, .44), P(.5, .68), P(.56, .52), P(.86, .52)], fill=PAP7, width=lw * 3)
    elif name == "radio_lab":                          # analisi di laboratorio su un campione di colore (schema generico)
        d.rectangle([P(.1, .6), P(.9, .9)], fill=(120, 120, 130, 255), outline=INK7, width=lw)
        d.rectangle([P(.16, .2), P(.46, .56)], fill=(200, 200, 210, 255), outline=INK7, width=lw)
        d.line([P(.2, .46), P(.26, .36), P(.32, .42), P(.38, .26), P(.42, .3)], fill=RED7, width=lw * 2)
        d.ellipse([P(.58, .3), P(.82, .54)], fill=(230, 220, 170, 255), outline=INK7, width=lw)
        d.text(P(.7, .42), "Pb", font=font(OSW, int(S * .09), 700), fill=INK7, anchor="mm")
        d.text(P(.5, .76), "ANALISI DEL COLORE", font=font(OSW, int(S * .06), 700), fill=PAP7, anchor="mm")
    elif name == "pigments":                           # vasetti di colore (schema)
        for j, c in enumerate([(40, 70, 170, 255), (220, 190, 60, 255), (190, 60, 50, 255), (240, 240, 230, 255)]):
            x = .12 + j * .2
            d.rectangle([P(x, .4), P(x + .14, .76)], fill=(220, 230, 235, 120), outline=INK7, width=lw)
            d.rectangle([P(x + .01, .52), P(x + .13, .75)], fill=c)
            d.rectangle([P(x - .01, .34), P(x + .15, .4)], fill=(90, 70, 50, 255), outline=INK7)
        d.text(P(.5, .88), "I COLORI", font=font(OSW, int(S * .06), 700), fill=PAP7, anchor="mm")
    elif name == "tricolor_nl":                        # bandiera dei Paesi Bassi
        d.line([P(.16, .1), P(.16, .92)], fill=(90, 70, 50, 255), width=lw * 3)
        for j, c in enumerate([(174, 28, 40, 255), (245, 245, 240, 255), (33, 70, 139, 255)]):
            d.rectangle([P(.17, .14 + j * .14), P(.86, .28 + j * .14)], fill=c)
        d.rectangle([P(.17, .14), P(.86, .56)], outline=INK7, width=lw)
    elif name == "deer":                               # cerbiatto stilizzato (schema)
        d.ellipse([P(.28, .44), P(.7, .66)], fill=(176, 120, 70, 255), outline=INK7, width=lw)
        d.polygon([P(.62, .5), P(.7, .3), P(.78, .3), P(.74, .52)], fill=(176, 120, 70, 255), outline=INK7)
        d.ellipse([P(.68, .22), P(.84, .34)], fill=(176, 120, 70, 255), outline=INK7, width=lw)
        d.polygon([P(.7, .24), P(.66, .14), P(.74, .22)], fill=(150, 100, 60, 255), outline=INK7)
        for x in (.34, .42, .58, .66): d.line([P(x, .62), P(x, .86)], fill=INK7, width=lw * 2)
        for (x, y) in ((.4, .5), (.5, .54), (.46, .6)): d.ellipse([P(x, y), P(x + .03, y + .03)], fill=PAP7)
        d.ellipse([P(.79, .26), P(.81, .28)], fill=INK7)
    elif name == "abstract":                           # tela astratta: forme geometriche (le avanguardie, schema)
        d.rectangle([P(.12, .12), P(.88, .88)], fill=PAP7, outline=INK7, width=lw * 2)
        d.rectangle([P(.16, .16), P(.46, .5)], fill=(196, 52, 40, 255)); d.rectangle([P(.52, .56), P(.84, .84)], fill=(40, 70, 160, 255))
        d.rectangle([P(.6, .18), P(.84, .3)], fill=(230, 196, 50, 255))
        for x in (.5,): d.line([P(x, .12), P(x, .88)], fill=INK7, width=lw * 3)
        d.line([P(.12, .53), P(.88, .53)], fill=INK7, width=lw * 3)
    elif name == "crack":                              # superficie screpolata (craquelure, schema)
        d.rectangle([P(.1, .1), P(.9, .9)], fill=(150, 120, 70, 255), outline=INK7, width=lw * 2)
        import random; R = random.Random(67)
        for _ in range(26):
            x, y = R.uniform(.12, .88), R.uniform(.12, .88); pts = [P(x, y)]
            for _ in range(4):
                x = min(.88, max(.12, x + R.uniform(-.08, .08))); y = min(.88, max(.12, y + R.uniform(-.08, .08))); pts.append(P(x, y))
            d.line(pts, fill=(60, 44, 30, 255), width=max(1, lw // 2))
        d.text(P(.5, .96), "LE SCREPOLATURE · SCHEMA", font=font(OSW, int(S * .05), 700), fill=(200, 190, 170, 255), anchor="mm")
    elif name == "screen":                             # computer con un quadro in vendita online (schema)
        d.rectangle([P(.12, .16), P(.88, .66)], fill=(40, 44, 54, 255), outline=INK7, width=lw * 2)
        d.rectangle([P(.16, .2), P(.84, .62)], fill=(220, 224, 230, 255))
        d.rectangle([P(.22, .26), P(.5, .56)], fill=(150, 112, 50, 255), outline=INK7)
        d.rectangle([P(.25, .29), P(.47, .53)], fill=DARK7)
        for j in range(3): d.line([P(.56, .3 + j * .08), P(.78, .3 + j * .08)], fill=(120, 120, 130, 255), width=lw)
        d.rectangle([P(.56, .5), P(.74, .57)], fill=RED7)
        d.polygon([P(.04, .74), P(.96, .74), P(.88, .66), P(.12, .66)], fill=(90, 94, 104, 255), outline=INK7)
    elif name == "invasion":                           # frecce che entrano in un territorio (schema)
        d.polygon([P(.3, .2), P(.86, .16), P(.9, .8), P(.36, .86), P(.4, .5)], fill=(200, 190, 160, 255), outline=INK7, width=lw)
        for y in (.3, .5, .7):
            d.line([P(.04, y), P(.44, y)], fill=RED7, width=lw * 5); d.polygon([P(.44, y - .06), P(.56, y), P(.44, y + .06)], fill=RED7)
        d.text(P(.68, .5), "1940", font=font(OSW, int(S * .1), 700), fill=INK7, anchor="mm")
    elif name == "rivista28":                          # rivista mensile (ricostruzione generica)
        d.rectangle([P(.2, .08), P(.8, .92)], fill=(200, 120, 60, 255), outline=INK7, width=lw * 2)
        d.text(P(.5, .24), "RIVISTA", font=font(OSW, int(S * .1), 700), fill=INK7, anchor="mm")
        d.text(P(.5, .38), "1928-1930", font=font(SERIF, int(S * .07), 700), fill=INK7, anchor="mm")
        d.rectangle([P(.3, .5), P(.7, .66)], outline=INK7, width=lw)
        d.text(P(.5, .58), "MENSILE", font=font(OSW, int(S * .05), 700), fill=INK7, anchor="mm")
        d.text(P(.5, .84), "RICOSTRUZIONE", font=font(OSW, int(S * .045), 700), fill=INK7, anchor="mm")
    elif name == "mercato":                            # quadri con cartellini del prezzo (schema)
        for j, (x, y) in enumerate([(.08, .2), (.38, .14), (.66, .24)]):
            d.rectangle([P(x, y), P(x + .26, y + .34)], fill=(150, 112, 50, 255), outline=INK7, width=lw)
            d.rectangle([P(x + .03, y + .03), P(x + .23, y + .31)], fill=DARK7)
            d.polygon([P(x + .08, y + .4), P(x + .22, y + .4), P(x + .26, y + .46), P(x + .22, y + .52), P(x + .08, y + .52)], fill=PAP7, outline=INK7)
            d.text(P(x + .16, y + .46), "F", font=font(OSW, int(S * .06), 700), fill=RED7, anchor="mm")
        d.text(P(.5, .9), "IL MERCATO DELL'ARTE · SCHEMA", font=font(OSW, int(S * .05), 700), fill=(200, 190, 170, 255), anchor="mm")
    else:
        _c67[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    _c67[k] = out
    return out

_prev_icon_67 = fx.icon
def _icon_67(name, size, color=None):
    if isinstance(name, str):
        m = spic67(name, size)
        if m is not None: return m
    return _prev_icon_67(name, size, color)
fx.icon = _icon_67
try:
    import pon; pon.icon = _icon_67
except Exception:
    pass

def cover_folder67(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 67, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 067", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL PITTORE CHE\nTRUFFÒ GÖRING", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "ROTTERDAM · AMSTERDAM · 1937-1947", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
