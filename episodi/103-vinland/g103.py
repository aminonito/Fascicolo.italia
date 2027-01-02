# Elementi grafici del caso 103 (la mappa di Vinland, 1957-2021).
# Tutto disegnato da codice: la mappa è uno SCHEMA generico (non una riproduzione dell'originale), persone come sagome.
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "102-ambra"))
for _d in ("101-parretti", "100-horizon", "099-breitwieser", "098-piltdown", "097-bancorio", "096-whitney"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g102 import *
import g102, fx, fi

WPL.update({"New Haven": (-72.93, 41.31), "Londra": (-0.13, 51.51), "Saragozza": (-0.88, 41.65), "Groenlandia": (-42.0, 72.0), "Islanda": (-19.0, 64.9),
            "Terranova": (-55.6, 51.6), "L'Anse aux Meadows": (-55.53, 51.6), "Norvegia": (8.5, 61.0), "Basilea": (7.59, 47.56), "Lucerna": (8.31, 47.05),
            "Chicago": (-87.63, 41.88), "Washington": (-77.04, 38.9), "Napoli": (14.27, 40.85), "Madrid": (-3.70, 40.42), "Venezia": (12.33, 45.44), "Bergen": (5.32, 60.39),
            "Brattahlíð": (-45.5, 61.15)})

_c103 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); PARCH = (214, 190, 146, 255); PARCH2 = (190, 164, 118, 255)
BRN = (110, 76, 44, 255); BLU = (80, 120, 170, 255); WHT = (240, 238, 232, 255); GRN = (70, 120, 66, 255); TI = (230, 60, 50, 255)

def _blob(d, cx, cy, rx, ry, seed, fill, outline, lw, n=18):
    rnd = random.Random(seed); pts = []
    for j in range(n):
        a = 2 * math.pi * j / n; r = 1 + rnd.uniform(-.22, .22)
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    d.polygon(pts, fill=fill, outline=outline); d.line(pts + [pts[0]], fill=outline, width=lw)
    return pts

def parchment(d, box, seed=3):
    x0, y0, x1, y1 = box; rnd = random.Random(seed)
    d.rounded_rectangle(box, 18, fill=PARCH, outline=BRN, width=4)
    for _ in range(60):
        x = rnd.uniform(x0 + 10, x1 - 10); y = rnd.uniform(y0 + 10, y1 - 10); r = rnd.uniform(4, 22)
        d.ellipse([x - r, y - r * .6, x + r, y + r * .6], fill=(206, 180, 136, 255))
    d.line([((x0 + x1) / 2, y0 + 6), ((x0 + x1) / 2, y1 - 6)], fill=PARCH2, width=3)

def worldmap(d, box, stage, seed=1, scan=False):
    """mappa del mondo STILIZZATA, non l'originale: Europa-Africa-Asia, Groenlandia, isola a ovest"""
    x0, y0, x1, y1 = box; W_ = x1 - x0; H_ = y1 - y0
    X = lambda u: x0 + u * W_; Y = lambda v: y0 + v * H_
    lw = 3; lines = []
    if stage >= 1:
        lines.append(_blob(d, X(.58), Y(.42), W_ * .12, H_ * .18, 11, (200, 172, 124, 255), BRN, lw))   # Europa
        lines.append(_blob(d, X(.60), Y(.74), W_ * .10, H_ * .16, 12, (200, 172, 124, 255), BRN, lw))   # Africa
        lines.append(_blob(d, X(.80), Y(.48), W_ * .14, H_ * .26, 13, (200, 172, 124, 255), BRN, lw))   # Asia
    if stage >= 2:
        lines.append(_blob(d, X(.36), Y(.24), W_ * .07, H_ * .12, 14, (200, 172, 124, 255), BRN, lw))   # Groenlandia
        _blob(d, X(.47), Y(.30), W_ * .025, H_ * .04, 15, (200, 172, 124, 255), BRN, lw)               # Islanda
    if stage >= 3:
        lines.append(_blob(d, X(.16), Y(.42), W_ * .08, H_ * .20, 16, (210, 160, 100, 255) if stage == 3 else (200, 172, 124, 255), (RD if stage == 3 else BRN), lw + (3 if stage == 3 else 0)))
        d.text((X(.16), Y(.42)), "VINLANDA?", font=font(OSW, max(14, int(H_ * .06)), 700), fill=(RD if stage == 3 else BRN), anchor="mm")
    if scan and lines:
        rnd = random.Random(seed + 7)
        for pts in lines:
            for q in pts[::1]:
                d.ellipse([q[0] - 5, q[1] - 5, q[0] + 5, q[1] + 5], fill=TI)

def vmap103_img(n, W_=1400, H_=640):
    """scenografia principale: il foglio di pergamena che si riempie e poi viene analizzato"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    box = (170, 70, 1230, 560)
    if n == 6:  # il retro con la scritta
        parchment(d, box, seed=9)
        d.text((700, 250), "retro del foglio", font=font(COURR, 30), fill=BRN, anchor="mm")
        d.text((700, 330), "«seconda parte della terza parte…»", font=font(COURR, 34), fill=(60, 44, 30, 255), anchor="mm")
        d.text((700, 400), "+ parole aggiunte dopo, con altro inchiostro", font=font(COURR, 30), fill=RD, anchor="mm")
        d.line([(300, 372), (1100, 372)], fill=RD, width=4)
    else:
        parchment(d, box, seed=3)
        worldmap(d, (box[0] + 30, box[1] + 30, box[2] - 30, box[3] - 30), min(n, 3) if n else 0, scan=(n == 5))
        if n == 4:
            rnd = random.Random(4)
            for _ in range(14):
                x = rnd.uniform(220, 1180); y = rnd.uniform(110, 520)
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(40, 30, 22, 255), outline=BRN, width=2)
            d.text((W_ - 20, 20), "fori di tarlo: devono combaciare con il libro", font=font(COURR, 24), fill=PAP, anchor="ra")
        if n == 5:
            d.rectangle([150, 50, 1250, 90], fill=(20, 20, 24, 230)); d.text((700, 70), "SCANSIONE: TITANIO LUNGO LE LINEE", font=font(OSW, 30, 700), fill=TI, anchor="mm")
        if n == 7:
            st = stamp_img("FALSO", size=120, rot=-12); im.alpha_composite(st, (700 - st.width // 2, 320 - st.height // 2))
    tt = {0: "UN FOGLIO DI PERGAMENA", 1: "IL MONDO CONOSCIUTO", 2: "LA GROENLANDIA", 3: "UN'ISOLA A OVEST", 4: "I FORI DI TARLO", 5: "L'INCHIOSTRO", 6: "LA SCRITTA SUL RETRO", 7: "IL VERDETTO DEL 2021"}[n]
    d.text((20, 20), tt + " · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "ricostruzione grafica semplificata · non è la mappa originale", font=font(COURR, 22), fill=(170, 160, 140, 255), anchor="rs")
    return im

def route103_img(n, W_=1400, H_=640):
    stops = [("SARAGOZZA?", "origine discussa"), ("1957", "un libraio"), ("BRITISH MUSEUM", "1957: no"), ("NEW HAVEN", "Witten"), ("P. MELLON", "la compra"), ("YALE", "1965"), ("2021", "«è un falso»")]
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    xs = [120 + j * 193 for j in range(7)]
    d.line([(xs[0], 320), (xs[-1], 320)], fill=(80, 80, 86, 255), width=6)
    for j, (c, s) in enumerate(stops):
        on = j < n; hl = (j == n - 1)
        if on and j: d.line([(xs[j - 1], 320), (xs[j], 320)], fill=RD, width=8)
        d.ellipse([xs[j] - 22, 298, xs[j] + 22, 342], fill=(RD if hl else (PARCH if on else (90, 90, 96, 255))), outline=INK, width=3)
        y = 240 if j % 2 == 0 else 400
        d.text((xs[j], y), c, font=font(OSW, 28 if len(c) < 12 else 24, 700), fill=(WHT if on else (110, 110, 116, 255)), anchor="mm")
        if on: d.text((xs[j], y + 38), s, font=font(COURR, 22), fill=PAP, anchor="mm")
    d.text((20, 20), "IL VIAGGIO DELLA MAPPA · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "tappe semplificate · secondo le fonti citate", font=font(COURR, 22), fill=(170, 160, 140, 255), anchor="rs")
    return im

def spic103(name, size):
    k = (name, size)
    if k in _c103: return _c103[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    cap = lambda t, c=PAP: d.text(P(.5, .94), t, font=f(.05), fill=c, anchor="mm")
    if name == "vmap103":
        parchment(d, (.06 * S, .16 * S, .94 * S, .8 * S)); worldmap(d, (.1 * S, .2 * S, .9 * S, .76 * S), 3); cap("MAPPA · SCHEMA, NON L'ORIGINALE")
    elif name == "vmapx103":
        parchment(d, (.06 * S, .16 * S, .94 * S, .8 * S)); worldmap(d, (.1 * S, .2 * S, .9 * S, .76 * S), 3, scan=True)
        st = stamp_img("FALSO", size=int(S * .12), rot=-12); im.alpha_composite(st, (int(S * .5 - st.width / 2), int(S * .48 - st.height / 2))); cap("TITANIO NELLE LINEE · SCHEMA")
    elif name == "parch103":
        parchment(d, (.18 * S, .12 * S, .82 * S, .84 * S)); cap("PERGAMENA · SCHEMA")
    elif name == "longship103":
        d.rectangle([P(0, .68), P(1, .84)], fill=(50, 90, 140, 255))
        d.polygon([P(.1, .56), P(.9, .56), P(.78, .7), P(.22, .7)], fill=BRN, outline=INK)
        d.line([P(.1, .56), P(.04, .4)], fill=BRN, width=lw * 3); d.line([P(.9, .56), P(.96, .4)], fill=BRN, width=lw * 3)
        d.line([P(.5, .56), P(.5, .12)], fill=INK, width=lw * 2)
        d.polygon([P(.3, .16), P(.7, .16), P(.66, .5), P(.34, .5)], fill=(200, 60, 50, 255), outline=INK)
        for x in (.38, .5, .62): d.line([P(x, .16), P(x, .5)], fill=WHT, width=lw * 2)
        for x in (.26, .4, .54, .68): d.ellipse([P(x, .58), P(x + .06, .64)], fill=GD, outline=INK)
        cap("NAVE VICHINGA · SCHEMA")
    elif name == "grapes103":
        for j, (x, y) in enumerate([(.4, .3), (.52, .3), (.46, .4), (.58, .4), (.34, .4), (.4, .5), (.52, .5), (.46, .6)]):
            d.ellipse([P(x - .06, y - .06), P(x + .06, y + .06)], fill=(110, 50, 130, 255), outline=INK, width=lw)
        d.line([P(.46, .24), P(.5, .1)], fill=BRN, width=lw * 2); d.ellipse([P(.5, .08), P(.66, .2)], fill=GRN, outline=INK)
        cap("«VINLAND»: TERRA DEL VINO")
    elif name == "sod103":
        d.rectangle([P(0, .7), P(1, .86)], fill=GRN)
        for x in (.08, .54):
            d.polygon([P(x, .7), P(x + .06, .44), P(x + .32, .4), P(x + .38, .7)], fill=(96, 120, 70, 255), outline=INK)
            d.rectangle([P(x + .16, .58), P(x + .22, .7)], fill=INK)
        cap("CASE DI TORBA · SCHEMA")
    elif name == "xrf103":
        parchment(d, (.12 * S, .5 * S, .88 * S, .84 * S))
        d.rectangle([P(.3, .12), P(.7, .3)], fill=(90, 96, 110, 255), outline=INK, width=lw)
        d.polygon([P(.44, .3), P(.56, .3), P(.52, .44), P(.48, .44)], fill=(60, 64, 76, 255), outline=INK)
        d.line([P(.5, .44), P(.5, .6)], fill=TI, width=lw * 2)
        for x in (.3, .42, .5, .6, .72): d.ellipse([P(x - .015, .66), P(x + .015, .69)], fill=TI)
        cap("SCANSIONE A RAGGI X · SCHEMA")
    elif name == "ink103":
        d.polygon([P(.3, .4), P(.7, .4), P(.76, .8), P(.24, .8)], fill=(40, 44, 60, 255), outline=INK)
        d.rectangle([P(.42, .26), P(.58, .4)], fill=(60, 64, 80, 255), outline=INK, width=lw)
        d.line([P(.58, .2), P(.8, .02)], fill=WHT, width=lw * 2)
        d.text(P(.5, .6), "TiO2", font=f(.09), fill=WHT, anchor="mm"); cap("BIOSSIDO DI TITANIO · ANATASIO")
    elif name == "speculum103":
        d.rectangle([P(.24, .12), P(.76, .84)], fill=(120, 60, 40, 255), outline=INK, width=lw * 2)
        d.rectangle([P(.3, .18), P(.7, .78)], outline=GD, width=lw)
        d.text(P(.5, .4), "SPECULUM", font=f(.07), fill=GD, anchor="mm"); d.text(P(.5, .52), "HISTORIALE", font=f(.06), fill=GD, anchor="mm")
        cap("UN'ENCICLOPEDIA MEDIEVALE")
    elif name == "tartar103":
        d.rectangle([P(.3, .2), P(.7, .8)], fill=(190, 170, 130, 255), outline=INK, width=lw * 2)
        d.text(P(.5, .42), "YSTORIA", font=f(.065), fill=INK, anchor="mm"); d.text(P(.5, .54), "TARTARORUM", font=f(.055), fill=INK, anchor="mm")
        cap("LA «TARTAR RELATION»")
    elif name == "runestone103":
        d.polygon([P(.34, .86), P(.3, .2), P(.5, .1), P(.7, .2), P(.66, .86)], fill=(130, 130, 124, 255), outline=INK)
        for y in (.3, .4, .5, .6, .7):
            for x in (.4, .46, .52, .58): d.line([P(x, y - .03), P(x, y + .03)], fill=INK, width=lw); d.line([P(x, y - .03), P(x + .03, y)], fill=INK, width=lw)
        cap("LA PIETRA DI KENSINGTON · SCHEMA")
    elif name == "library103":
        d.polygon([P(.1, .34), P(.5, .14), P(.9, .34)], fill=(210, 206, 196, 255), outline=INK)
        d.rectangle([P(.12, .34), P(.88, .8)], fill=(226, 222, 210, 255), outline=INK, width=lw)
        for x in (.2, .34, .48, .62, .76): d.rectangle([P(x, .4), P(x + .06, .8)], fill=(200, 196, 186, 255), outline=INK)
        cap("UNA GRANDE BIBLIOTECA · SCHEMA")
    elif name == "dealer103":
        d.rectangle([P(.1, .3), P(.9, .82)], fill=(120, 84, 50, 255), outline=INK, width=lw)
        for r in range(3):
            for c in range(8):
                d.rectangle([P(.14 + c * .09, .36 + r * .15), P(.2 + c * .09, .48 + r * .15)], fill=[(160, 50, 40, 255), (60, 90, 130, 255), (180, 150, 80, 255)][(r + c) % 3], outline=INK)
        d.rectangle([P(.2, .16), P(.8, .28)], fill=PAP, outline=INK); d.text(P(.5, .22), "LIBRI ANTICHI", font=f(.06), fill=INK, anchor="mm")
        cap("UN LIBRAIO ANTIQUARIO · SCHEMA")
    elif name == "cathlib103":
        d.polygon([P(.2, .4), P(.5, .1), P(.8, .4)], fill=(190, 160, 120, 255), outline=INK)
        d.rectangle([P(.22, .4), P(.78, .84)], fill=(210, 180, 136, 255), outline=INK, width=lw)
        d.rectangle([P(.44, .6), P(.56, .84)], fill=INK); d.line([P(.5, .02), P(.5, .14)], fill=INK, width=lw * 2); d.line([P(.46, .06), P(.54, .06)], fill=INK, width=lw * 2)
        for x in (.28, .64): d.rectangle([P(x, .48), P(x + .08, .6)], fill=(60, 70, 100, 255))
        cap("BIBLIOTECA DI UNA CATTEDRALE · SCHEMA")
    elif name == "worm103":
        parchment(d, (.14 * S, .14 * S, .86 * S, .84 * S)); rnd = random.Random(2)
        for _ in range(12):
            x = rnd.uniform(.2, .8); y = rnd.uniform(.2, .78); d.ellipse([P(x - .02, y - .02), P(x + .02, y + .02)], fill=(40, 30, 22, 255))
        cap("FORI DI TARLO · SCHEMA")
    elif name == "calendar103":
        d.rectangle([P(.2, .2), P(.8, .84)], fill=WHT, outline=INK, width=lw); d.rectangle([P(.2, .2), P(.8, .36)], fill=RD)
        d.text(P(.5, .28), "OTTOBRE 1965", font=f(.055), fill=WHT, anchor="mm"); d.text(P(.5, .56), "11", font=f(.2), fill=INK, anchor="mm")
        d.text(P(.5, .76), "poi: Columbus Day", font=font(COURR, int(S * .05)), fill=RD, anchor="mm"); cap("L'ANNUNCIO")
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c103[k] = im
    return im

_prev_icon_103 = fx.icon
def _icon_103(name, size, color=None):
    if isinstance(name, str):
        m = spic103(name, size)
        if m is not None: return m
    return _prev_icon_103(name, size, color)
fx.icon = _icon_103
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_103
        except Exception: pass
