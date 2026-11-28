# Elementi grafici del caso 033 (Bruno Pontecorvo, il fisico scomparso nel 1950): bicicletta, reattore, torre di trivellazione,
# sbarra di confine, istituto di ricerca, rivelatore di neutrini, aereo di linea d'epoca, conferenza stampa, cartella del caso.
# Tutto disegnato da codice: nessuna foto, nessun logo, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "032-olio"))
sys.path.insert(0, os.path.join(HERE, "..", "005-majorana"))
from olio import *
import olio, fx
import maj

WPL.update({"Pisa": (10.40, 43.72), "Roma": (12.50, 41.90), "Parigi": (2.35, 48.86), "Tolosa": (1.44, 43.60), "Lisbona": (-9.14, 38.72),
            "New York": (-74.00, 40.71), "Tulsa": (-95.99, 36.15), "Montreal": (-73.57, 45.50), "Chalk River": (-77.45, 46.02),
            "Harwell": (-1.30, 51.60), "Liverpool": (-2.98, 53.41), "Stoccolma": (18.07, 59.33), "Helsinki": (24.94, 60.17),
            "Leningrado": (30.32, 59.94), "Mosca": (37.62, 55.76), "Dubna": (37.17, 56.74), "Circeo": (13.05, 41.24),
            "Londra": (-0.13, 51.51), "Madrid": (-3.70, 40.42), "Ottawa": (-75.70, 45.42)})

BLU = (70, 110, 170, 255); BLD = (40, 70, 120, 255); WH = (236, 232, 222, 255); INKC = (28, 26, 30, 255)
RD2 = (196, 48, 40, 255); GD2 = (222, 180, 62, 255); GRY = (150, 156, 164, 255); GRD = (96, 102, 110, 255)
_c33 = {}
def spic33(name, size):
    k = (name, size)
    if k in _c33: return _c33[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 50)
    if name == "bike":
        for cx in (.26, .74):
            d.ellipse([P(cx - .2, .44), P(cx + .2, .84)], outline=WH, width=lw * 2)
            d.ellipse([P(cx - .03, .61), P(cx + .03, .67)], fill=WH)
        for a_, b_ in [((.26, .64), (.46, .64)), ((.46, .64), (.38, .40)), ((.38, .40), (.66, .40)), ((.66, .40), (.46, .64)),
                       ((.66, .40), (.74, .64)), ((.64, .32), (.66, .40)), ((.36, .34), (.40, .40))]:
            d.line([P(*a_), P(*b_)], fill=RD2, width=lw * 2)
        d.line([P(.58, .30), P(.70, .30)], fill=WH, width=lw * 2)
        d.line([P(.30, .34), P(.44, .34)], fill=INKC, width=lw * 3)
    elif name == "reactor":
        d.rectangle([P(.14, .36), P(.86, .88)], fill=GRY, outline=GRD, width=lw)
        d.rectangle([P(.26, .48), P(.74, .76)], fill=(60, 66, 76, 255), outline=GRD, width=lw)
        for j in range(5):
            x = .32 + j * .09; d.rectangle([P(x, .52), P(x + .04, .72)], fill=(90, 150, 220, 255))
        d.polygon([P(.14, .36), P(.50, .14), P(.86, .36)], fill=(176, 182, 190, 255), outline=GRD)
        d.ellipse([P(.44, .22), P(.56, .32)], fill=GD2)
    elif name == "derrick":
        d.polygon([P(.36, .90), P(.47, .10), P(.53, .10), P(.64, .90)], outline=(200, 170, 110, 255), width=lw * 2)
        for j in range(1, 6):
            y = .10 + j * .135; w = .03 + j * .028
            d.line([P(.5 - w, y), P(.5 + w, y)], fill=(200, 170, 110, 255), width=lw)
            if j < 5: d.line([P(.5 - w, y), P(.5 + w + .028, y + .135)], fill=(200, 170, 110, 255), width=max(2, lw // 2))
        d.rectangle([P(.12, .88), P(.88, .94)], fill=(110, 80, 50, 255))
        d.line([P(.5, .4), P(.5, .97)], fill=(40, 40, 40, 255), width=lw)
    elif name == "barrier":
        d.rectangle([P(.12, .30), P(.20, .90)], fill=GRD)
        for j in range(6):
            x0 = .20 + j * .12; d.rectangle([P(x0, .40), P(x0 + .12, .50)], fill=(RD2 if j % 2 == 0 else WH))
        d.rectangle([P(.80, .60), P(.92, .90)], fill=GRD)
        for j in range(5):
            x = .30 + j * .12; d.line([P(x, .62), P(x + .06, .92)], fill=(220, 226, 236, 255), width=lw)
        d.text(P(.50, .20), "CONFINE", font=font(OSW, int(S * .11), 700), fill=WH, anchor="mm")
    elif name == "institute":
        d.rectangle([P(.10, .40), P(.90, .88)], fill=(196, 186, 166, 255), outline=(120, 110, 96, 255), width=lw)
        for r in range(2):
            for c in range(6):
                x = .16 + c * .12; y = .48 + r * .18; d.rectangle([P(x, y), P(x + .07, y + .11)], fill=(70, 100, 140, 255))
        d.rectangle([P(.44, .70), P(.56, .88)], fill=(90, 70, 50, 255))
        d.polygon([P(.06, .40), P(.50, .20), P(.94, .40)], fill=(150, 140, 124, 255))
        cx, cy, r = .5, .30, .07
        for a0 in (0, 60, 120):
            d.ellipse([P(cx - r, cy - r * .4), P(cx + r, cy + r * .4)], outline=GD2, width=max(2, lw // 2)) if a0 == 0 else None
        d.ellipse([P(cx - .015, cy - .015), P(cx + .015, cy + .015)], fill=GD2)
    elif name == "detector":
        d.ellipse([P(.10, .30), P(.90, .80)], fill=(150, 170, 190, 255), outline=GRD, width=lw)
        d.rectangle([P(.12, .74), P(.88, .80)], fill=GRD)
        d.text(P(.50, .55), "Cl", font=font(OSW, int(S * .2), 700), fill=INKC, anchor="mm")
        d.line([P(.20, .10), P(.42, .44)], fill=GD2, width=lw)
        d.ellipse([P(.40, .40), P(.46, .46)], fill=GD2)
        d.rectangle([P(.04, .86), P(.96, .96)], fill=(90, 80, 70, 255))
    elif name == "pressconf":
        d.rectangle([P(.10, .56), P(.90, .70)], fill=(120, 60, 40, 255))
        d.rectangle([P(.14, .70), P(.86, .90)], fill=(100, 50, 34, 255))
        for x in (.36, .50, .64):
            d.line([P(x, .56), P(x + (.5 - x) * .3, .38)], fill=(40, 40, 40, 255), width=lw)
            d.ellipse([P(x + (.5 - x) * .3 - .035, .32), P(x + (.5 - x) * .3 + .035, .40)], fill=(30, 30, 30, 255))
        d.ellipse([P(.42, .10), P(.58, .26)], fill=(200, 196, 188, 255))
        d.rectangle([P(.38, .26), P(.62, .56)], fill=(70, 74, 84, 255))
        for x in (.12, .88):
            d.polygon([P(x - .06, .12), P(x + .06, .12), P(x, .22)], fill=(250, 240, 200, 255))
    elif name == "holiday":
        d.ellipse([P(.62, .08), P(.86, .32)], fill=GD2)
        d.rectangle([P(.04, .62), P(.96, .96)], fill=(60, 120, 170, 255))
        d.polygon([P(.04, .62), P(.96, .62), P(.96, .70), P(.04, .74)], fill=(226, 206, 150, 255))
        d.line([P(.30, .66), P(.30, .26)], fill=(110, 80, 50, 255), width=lw)
        d.pieslice([P(.10, .14), P(.50, .44)], 180, 360, fill=RD2)
    elif name == "ticket5":
        for j in range(5):
            x = .08 + j * .05; y = .20 + j * .1
            d.rounded_rectangle([P(x, y), P(x + .62, y + .30)], radius=S * .02, fill=(236, 224, 196, 255), outline=(150, 120, 80, 255), width=lw)
        d.text(P(.60, .74), "x5", font=font(OSW, int(S * .16), 700), fill=RD2, anchor="mm")
    elif name == "kids3":
        for j, (x, h_) in enumerate(((.26, .40), (.50, .30), (.72, .22))):
            d.ellipse([P(x - .07, .86 - h_ - .14), P(x + .07, .86 - h_)], fill=(220, 214, 204, 255))
            d.rounded_rectangle([P(x - .09, .86 - h_), P(x + .09, .88)], radius=S * .03, fill=[BLU, RD2, GD2][j])
    elif name == "starrow":
        d.ellipse([P(.06, .06), P(.40, .40)], fill=GD2)
        for j in range(3):
            y = .48 + j * .14; d.line([P(.30 + j * .1, .30), P(.80, y + .1)], fill=WH, width=lw)
        d.rectangle([P(.62, .62), P(.96, .92)], fill=(150, 170, 190, 255))
        d.text(P(.79, .77), "Cl", font=font(OSW, int(S * .11), 700), fill=INKC, anchor="mm")
    elif name == "ussr_gate":
        d.rectangle([P(.10, .20), P(.90, .88)], fill=(60, 60, 70, 255))
        d.rectangle([P(.16, .26), P(.84, .88)], fill=(30, 30, 36, 255))
        d.text(P(.50, .58), "?", font=font(SERIF, int(S * .44)), fill=GD2, anchor="mm")
    elif name == "medal0":
        d.polygon([P(.34, .06), P(.46, .06), P(.56, .40), P(.44, .40)], fill=(60, 90, 170, 255))
        d.polygon([P(.54, .06), P(.66, .06), P(.56, .40), P(.44, .40)], fill=RD2)
        d.ellipse([P(.24, .36), P(.76, .88)], fill=GD2, outline=(170, 126, 30, 255), width=lw)
        d.ellipse([P(.34, .46), P(.66, .78)], outline=(250, 220, 120, 255), width=lw)
        d.polygon([P(.50, .52), P(.54, .60), P(.62, .61), P(.56, .67), P(.58, .75), P(.50, .70), P(.42, .75), P(.44, .67), P(.38, .61), P(.46, .60)], fill=(250, 230, 150, 255))
    elif name == "radiation":
        d.ellipse([P(.08, .08), P(.92, .92)], fill=GD2, outline=INKC, width=lw)
        for a0 in (90, 210, 330):
            d.pieslice([P(.18, .18), P(.82, .82)], a0 - 30, a0 + 30, fill=INKC)
        d.ellipse([P(.40, .40), P(.60, .60)], fill=GD2)
        d.ellipse([P(.44, .44), P(.56, .56)], fill=INKC)
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c33[k] = im; return im

_prev_icon_33 = fx.icon
def _icon_33(name, size, color=None):
    if isinstance(name, str):
        m = spic33(name, size)
        if m is not None: return m
    return _prev_icon_33(name, size, color)
fx.icon = _icon_33

def cover_folder33(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 42, 0.6); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, w - 30, h - 30], outline=(120, 90, 50, 255), width=3)
    d.text((w / 2, h * .28), "FASCICOLO N. 033", font=font(TYPE, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .50), "IL FISICO SCOMPARSO", font=font(SERIF, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .66), "ROMA · HELSINKI · 1950", font=font(TYPE, int(w * .05)), fill=(90, 70, 50, 255), anchor="mm")
    recon_label(d, w, h)
    return im
