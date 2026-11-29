# Elementi grafici del caso 035 (le reliquie di San Nicola portate da Myra a Bari, 1087): mitria, cassetta delle reliquie,
# ampolla della manna, berretto rosso, nave medievale con vela quadra, lastra spezzata, calza con le monete.
# Tutto disegnato da codice: nessuna foto, nessuna icona sacra originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "034-casanova"))
from cas import *
import cas, fx

WPL.update({"Bari": (16.87, 41.12), "Myra": (29.98, 36.25), "Antiochia": (36.16, 36.20), "Venezia": (12.34, 45.44),
            "Patara": (29.32, 36.26), "Roma": (12.50, 41.90), "Mosca": (37.62, 55.75), "Amsterdam": (4.90, 52.37),
            "Costantinopoli": (28.98, 41.01), "Creta": (24.80, 35.24), "Modone": (21.70, 36.82), "Monemvasia": (23.06, 36.69),
            "Nicea": (29.72, 40.43), "Manzicerta": (42.54, 39.14), "New York": (-74.0, 40.71), "Lione": (4.84, 45.76)})

GD = (214, 172, 70, 255); RD = (186, 40, 40, 255); WH = (240, 236, 226, 255); WDc = (126, 88, 52, 255); WDk = (88, 60, 36, 255)
STN = (196, 190, 176, 255); STD = (140, 134, 122, 255)
_c35 = {}
def spic35(name, size):
    k = (name, size)
    if k in _c35: return _c35[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 50)
    if name == "mitre":
        d.polygon([P(.26, .86), P(.26, .40), P(.50, .10), P(.74, .40), P(.74, .86)], fill=WH, outline=GD, width=lw)
        d.line([P(.50, .14), P(.50, .86)], fill=GD, width=lw * 2); d.line([P(.26, .62), P(.74, .62)], fill=GD, width=lw * 2)
        d.polygon([P(.34, .86), P(.40, .86), P(.36, .98), P(.30, .98)], fill=GD); d.polygon([P(.60, .86), P(.66, .86), P(.70, .98), P(.64, .98)], fill=GD)
    elif name == "reliquary":
        d.rectangle([P(.14, .44), P(.86, .84)], fill=WDc, outline=WDk, width=lw)
        d.polygon([P(.10, .44), P(.50, .22), P(.90, .44)], fill=WDk)
        d.rectangle([P(.44, .52), P(.56, .66)], fill=GD)
        for x in (.22, .78): d.line([P(x, .48), P(x, .80)], fill=GD, width=lw)
        d.line([P(.50, .26), P(.50, .14)], fill=GD, width=lw); d.line([P(.44, .18), P(.56, .18)], fill=GD, width=lw)
    elif name == "vial":
        d.rectangle([P(.42, .10), P(.58, .22)], fill=WDc)
        d.polygon([P(.44, .22), P(.56, .22), P(.56, .36), P(.72, .52), P(.72, .86), P(.28, .86), P(.28, .52), P(.44, .36)], fill=(200, 220, 236, 160), outline=(140, 170, 190, 255), width=lw)
        d.rectangle([P(.30, .60), P(.70, .84)], fill=(160, 200, 230, 220))
        for j in range(3): d.ellipse([P(.38 + j * .1, .66), P(.42 + j * .1, .70)], fill=WH)
    elif name == "redcap":
        d.polygon([P(.14, .70), P(.40, .24), P(.66, .18), P(.86, .70)], fill=RD)
        d.rounded_rectangle([P(.10, .66), P(.90, .84)], radius=int(S * .06), fill=WH)
        d.ellipse([P(.58, .06), P(.78, .26)], fill=WH)
    elif name == "medship":
        d.polygon([P(.06, .62), P(.94, .62), P(.82, .82), P(.18, .82)], fill=WDc, outline=WDk, width=lw)
        d.line([P(.50, .62), P(.50, .10)], fill=WDk, width=lw * 2)
        d.polygon([P(.24, .16), P(.76, .16), P(.72, .56), P(.28, .56)], fill=WH, outline=(190, 180, 160, 255), width=lw)
        d.line([P(.20, .16), P(.80, .16)], fill=WDk, width=lw)
        d.line([P(.50, .24), P(.50, .48)], fill=RD, width=lw * 2); d.line([P(.40, .34), P(.60, .34)], fill=RD, width=lw * 2)
        for j in range(4): d.arc([P(.0 + j * .26, .80), P(.26 + j * .26, .96)], 200, 340, fill=(90, 150, 200, 255), width=lw)
    elif name == "slab":
        d.polygon([P(.08, .40), P(.48, .40), P(.42, .56), P(.52, .70), P(.46, .84), P(.08, .84)], fill=STN, outline=STD, width=lw)
        d.polygon([P(.56, .36), P(.92, .40), P(.92, .84), P(.56, .84), P(.62, .70), P(.52, .56)], fill=STN, outline=STD, width=lw)
        for j in range(5): d.line([P(.48 + j * .01, .30 - j * .04), P(.50, .38)], fill=STD, width=lw)
    elif name == "stocking":
        d.polygon([P(.36, .14), P(.62, .14), P(.62, .62), P(.80, .74), P(.74, .90), P(.40, .82), P(.36, .62)], fill=RD)
        d.rectangle([P(.32, .10), P(.66, .24)], fill=WH)
        for j, (x, y) in enumerate([(.20, .30), (.80, .36), (.16, .52)]):
            d.ellipse([P(x - .07, y - .07), P(x + .07, y + .07)], fill=GD, outline=(160, 120, 40, 255), width=lw)
    elif name == "column":
        d.rectangle([P(.38, .22), P(.62, .84)], fill=STN, outline=STD, width=lw)
        d.rectangle([P(.30, .14), P(.70, .22)], fill=STD); d.rectangle([P(.30, .84), P(.70, .92)], fill=STD)
        for x in (.44, .50, .56): d.line([P(x, .24), P(x, .82)], fill=STD, width=lw // 2)
    elif name == "church35":
        d.rectangle([P(.24, .40), P(.76, .88)], fill=STN, outline=STD, width=lw)
        d.polygon([P(.20, .42), P(.50, .22), P(.80, .42)], fill=STD)
        for x0 in (.06, .78):
            d.rectangle([P(x0, .26), P(x0 + .16, .88)], fill=STN, outline=STD, width=lw)
            d.rectangle([P(x0 + .05, .34), P(x0 + .11, .44)], fill=(60, 56, 50, 255))
        d.rounded_rectangle([P(.42, .64), P(.58, .88)], radius=int(S * .06), fill=(70, 50, 36, 255))
        d.ellipse([P(.44, .46), P(.56, .58)], outline=STD, width=lw)
    elif name == "venflag":
        d.line([P(.18, .08), P(.18, .94)], fill=WDk, width=lw * 2)
        d.polygon([P(.20, .12), P(.86, .12), P(.86, .56), P(.74, .64), P(.62, .56), P(.50, .64), P(.38, .56), P(.20, .56)], fill=RD)
        d.rectangle([P(.24, .16), P(.82, .52)], outline=GD, width=lw)
        d.text(P(.53, .34), "VENEZIA", font=font(SERIF, int(S * .09)), fill=GD, anchor="mm")
    elif name == "carbon":
        d.ellipse([P(.12, .12), P(.88, .88)], outline=GD, width=lw * 2)
        d.text(P(.50, .50), "C14", font=font(SERIF, int(S * .26)), fill=WH, anchor="mm")
    elif name == "dna":
        for j in range(40):
            y = .10 + j * .02; x1 = .50 + .22 * math.sin(j * .35); x2 = .50 - .22 * math.sin(j * .35)
            d.ellipse([P(x1 - .025, y - .012), P(x1 + .025, y + .012)], fill=(90, 150, 220, 255))
            d.ellipse([P(x2 - .025, y - .012), P(x2 + .025, y + .012)], fill=RD)
            if j % 4 == 0: d.line([P(x1, y), P(x2, y)], fill=(200, 200, 200, 255), width=lw // 2)
    elif name == "lab":
        d.polygon([P(.40, .12), P(.60, .12), P(.60, .40), P(.80, .84), P(.20, .84), P(.40, .40)], fill=(200, 220, 236, 170), outline=(160, 180, 200, 255), width=lw)
        d.polygon([P(.30, .62), P(.70, .62), P(.80, .84), P(.20, .84)], fill=(120, 200, 150, 230))
        d.rectangle([P(.36, .08), P(.64, .14)], fill=(160, 180, 200, 255))
    elif name == "puzzle":
        d.rectangle([P(.10, .30), P(.48, .70)], fill=GD); d.ellipse([P(.40, .42), P(.58, .58)], fill=GD)
        d.rectangle([P(.54, .30), P(.90, .70)], fill=(200, 200, 196, 255)); d.ellipse([P(.46, .42), P(.62, .58)], fill=(0, 0, 0, 0))
        d.ellipse([P(.22, .20), P(.36, .34)], fill=GD); d.ellipse([P(.66, .64), P(.80, .78)], fill=(200, 200, 196, 255))
    elif name == "sack":
        d.polygon([P(.30, .26), P(.70, .26), P(.84, .64), P(.76, .88), P(.24, .88), P(.16, .64)], fill=(196, 170, 120, 255), outline=(140, 116, 76, 255), width=lw)
        d.line([P(.32, .30), P(.68, .30)], fill=(120, 90, 50, 255), width=lw * 2)
        d.ellipse([P(.38, .10), P(.62, .28)], fill=(196, 170, 120, 255))
    elif name == "sledge":
        d.polygon([P(.22, .40), P(.80, .40), P(.80, .66), P(.22, .66)], fill=RD)
        d.polygon([P(.16, .26), P(.30, .26), P(.30, .66), P(.16, .66)], fill=RD)
        d.line([P(.10, .80), P(.88, .80)], fill=GD, width=lw * 2); d.arc([P(.80, .62), P(.96, .82)], 270, 90, fill=GD, width=lw * 2)
        for x in (.30, .70): d.line([P(x, .66), P(x, .80)], fill=GD, width=lw)
    elif name == "waves":
        for k in range(3):
            for j in range(4): d.arc([P(.04 + j * .23, .30 + k * .18), P(.27 + j * .23, .46 + k * .18)], 200, 340, fill=(90, 150, 210, 255), width=lw * 2)
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c35[k] = im
    return im

_prev_icon_35 = fx.icon
def _icon_35(name, size, color=None):
    if isinstance(name, str):
        m = spic35(name, size)
        if m is not None: return m
    return _prev_icon_35(name, size, color)
fx.icon = _icon_35

def cover_folder35(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 43, 0.6); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, w - 30, h - 30], outline=(120, 90, 50, 255), width=3)
    d.text((w / 2, h * .28), "FASCICOLO N. 035", font=font(TYPE, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .50), "IL FURTO DEL SANTO", font=font(SERIF, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .66), "MYRA · BARI · 1087", font=font(TYPE, int(w * .05)), fill=(90, 70, 50, 255), anchor="mm")
    recon_label(d, w, h)
    return im
