# Elementi grafici del caso 066 (Sacco e Vanzetti, 1920-1977). Tutto disegnato da codice: persone, luoghi e documenti sono SCHEMI stilizzati.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "065-mary-celeste"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g65 import *
import g65, fx, fi

WPL.update({"Torremaggiore": (15.29, 41.69), "Villafalletto": (7.54, 44.55), "Boston": (-71.06, 42.36), "Plymouth": (-70.67, 41.96),
            "South Braintree": (-71.00, 42.20), "Bridgewater": (-70.97, 41.99), "Brockton": (-71.02, 42.08), "Dedham": (-71.17, 42.24),
            "Stoughton": (-71.10, 42.12), "Charlestown": (-71.06, 42.38), "New York": (-74.00, 40.71), "Massachusetts": (-71.8, 42.3),
            "Providence": (-71.41, 41.82), "Washington": (-77.04, 38.90), "Roma": (12.50, 41.90), "Parigi": (2.35, 48.86), "Messico": (-99.13, 19.43),
            "Cuneo": (7.55, 44.39), "Foggia": (15.55, 41.46)})

_c66 = {}
INK6 = (24, 22, 20, 255); GOLD6 = (226, 186, 70, 255); RED6 = (196, 52, 40, 255); PAP6 = (236, 226, 200, 255); BLUE6 = (70, 110, 170, 255)

def spic66(name, size):
    k = (name, size)
    if k in _c66: return _c66[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    if name == "fish":
        d.polygon([P(.12, .5), P(.34, .32), P(.64, .30), P(.80, .44), P(.80, .56), P(.64, .70), P(.34, .68)], fill=(120, 150, 170, 255), outline=INK6)
        d.polygon([P(.78, .5), P(.94, .32), P(.94, .68)], fill=(100, 130, 150, 255), outline=INK6)
        d.ellipse([P(.22, .44), P(.28, .50)], fill=INK6)
        for k_ in range(3): d.arc([P(.36 + k_ * .1, .36), P(.50 + k_ * .1, .64)], 300, 60, fill=(80, 110, 130, 255), width=lw)
        d.rectangle([P(.1, .78), P(.9, .9)], fill=(150, 106, 62, 255), outline=INK6)
    elif name == "eels":
        d.rectangle([P(.1, .62), P(.9, .9)], fill=(150, 106, 62, 255), outline=INK6, width=lw)
        for k_, c_ in enumerate([(70, 80, 60, 255), (90, 100, 70, 255), (60, 70, 55, 255)]):
            pts = [P(.14 + j * .04, .40 + k_ * .07 + .05 * math.sin(j * 1.1 + k_)) for j in range(19)]
            d.line(pts, fill=c_, width=lw * 5, joint="curve")
        d.text(P(.5, .76), "ANGUILLE", font=font(OSW, S // 11, 700), fill=PAP6, anchor="mm")
    elif name == "tram":
        d.line([P(.1, .14), P(.9, .14)], fill=(90, 90, 96, 255), width=lw)
        d.line([P(.5, .14), P(.42, .30)], fill=(90, 90, 96, 255), width=lw * 2)
        d.rounded_rectangle([P(.1, .30), P(.9, .80)], S // 30, fill=(170, 60, 44, 255), outline=INK6, width=lw)
        for k_ in range(5): d.rectangle([P(.15 + k_ * .15, .38), P(.25 + k_ * .15, .54)], fill=(230, 220, 170, 255), outline=INK6)
        for xx in (.26, .74): d.ellipse([P(xx - .07, .76), P(xx + .07, .90)], fill=(50, 50, 56, 255))
        d.line([P(0, .9), P(1, .9)], fill=(120, 120, 120, 255), width=lw * 2)
    elif name == "bullet3":
        d.rounded_rectangle([P(.36, .30), P(.64, .80)], S // 40, fill=(190, 150, 80, 255), outline=INK6, width=lw)
        d.pieslice([P(.36, .12), P(.64, .50)], 180, 360, fill=(160, 110, 70, 255), outline=INK6, width=lw)
        for k_ in range(4): d.line([P(.40 + k_ * .07, .34), P(.44 + k_ * .07, .78)], fill=(120, 90, 50, 255), width=lw)
        d.text(P(.5, .58), "III", font=font(OSW, S // 9, 700), fill=INK6, anchor="mm")
    elif name == "cap":
        d.ellipse([P(.18, .30), P(.82, .70)], fill=(90, 84, 76, 255), outline=INK6, width=lw)
        d.polygon([P(.18, .55), P(.82, .55), P(.96, .70), P(.62, .74)], fill=(70, 64, 58, 255), outline=INK6)
        for k_ in range(4): d.line([P(.26 + k_ * .14, .34), P(.30 + k_ * .12, .56)], fill=(70, 66, 60, 255), width=lw)
        d.ellipse([P(.46, .26), P(.54, .32)], fill=(70, 64, 58, 255))
        d.line([P(.40, .62), P(.56, .46)], fill=RED6, width=lw * 2)
    elif name == "wreath":
        for k_ in range(18):
            a_ = k_ * math.pi / 9; x = .5 + .30 * math.cos(a_); y = .48 + .30 * math.sin(a_)
            d.ellipse([P(x - .07, y - .045), P(x + .07, y + .045)], fill=(70, 120, 70, 255), outline=(40, 80, 40, 255))
        d.polygon([P(.44, .74), P(.56, .74), P(.62, .94), P(.5, .86), P(.38, .94)], fill=RED6)
    elif name == "note66":
        d.polygon([P(.16, .12), P(.80, .10), P(.86, .86), P(.20, .90)], fill=PAP6, outline=INK6)
        for k_ in range(7): d.line([P(.26, .24 + k_ * .09), P(.74 - (k_ % 3) * .1, .22 + k_ * .09)], fill=(60, 70, 140, 255), width=lw)
        d.line([P(.18, .50), P(.84, .48)], fill=(200, 190, 170, 255), width=lw)
    elif name == "relief":
        d.rectangle([P(.08, .1), P(.92, .9)], fill=(150, 110, 60, 255), outline=INK6, width=lw * 2)
        d.rectangle([P(.14, .16), P(.86, .84)], fill=(176, 134, 76, 255))
        for xx in (.36, .64):
            d.ellipse([P(xx - .09, .26), P(xx + .09, .46)], fill=(140, 100, 54, 255), outline=(110, 76, 40, 255), width=lw)
            d.rounded_rectangle([P(xx - .13, .48), P(xx + .13, .78)], S // 30, fill=(140, 100, 54, 255), outline=(110, 76, 40, 255), width=lw)
        d.text(P(.5, .86), "BASSORILIEVO", font=font(OSW, S // 16, 700), fill=PAP6, anchor="mm")
    elif name == "garage":
        d.polygon([P(.08, .36), P(.5, .12), P(.92, .36)], fill=(120, 80, 60, 255), outline=INK6)
        d.rectangle([P(.12, .36), P(.88, .88)], fill=(200, 180, 150, 255), outline=INK6, width=lw)
        d.rectangle([P(.24, .48), P(.76, .88)], fill=(70, 70, 80, 255), outline=INK6, width=lw)
        for k_ in range(5): d.line([P(.24, .54 + k_ * .07), P(.76, .54 + k_ * .07)], fill=(100, 100, 110, 255), width=lw)
        d.text(P(.5, .42), "GARAGE", font=font(OSW, S // 14, 700), fill=INK6, anchor="mm")
    elif name == "jury":
        for r in range(2):
            for c in range(6):
                x = .16 + c * .136; y = .40 + r * .28
                d.ellipse([P(x - .045, y - .12), P(x + .045, y - .03)], fill=(220, 190, 150, 255))
                d.rounded_rectangle([P(x - .06, y - .02), P(x + .06, y + .14)], S // 60, fill=[(60, 60, 70, 255), (90, 70, 50, 255), (50, 60, 90, 255)][(r + c) % 3])
        d.rectangle([P(.06, .86), P(.94, .94)], fill=(150, 106, 62, 255))
        d.text(P(.5, .14), "12 GIURATI", font=font(OSW, S // 11, 700), fill=GOLD6, anchor="mm")
    elif name == "workshoe":
        d.polygon([P(.12, .70), P(.12, .44), P(.40, .40), P(.56, .56), P(.88, .62), P(.90, .74), P(.12, .74)], fill=(110, 70, 40, 255), outline=INK6)
        d.rectangle([P(.10, .74), P(.92, .80)], fill=(40, 30, 24, 255))
        d.line([P(.60, .20), P(.72, .48)], fill=(160, 160, 170, 255), width=lw * 3); d.rectangle([P(.54, .10), P(.66, .22)], fill=(120, 80, 50, 255))
    elif name == "steamship":
        d.rectangle([P(0, .78), P(1, 1)], fill=(40, 80, 130, 255))
        d.polygon([P(.06, .60), P(.94, .60), P(.84, .80), P(.14, .80)], fill=(40, 40, 46, 255), outline=INK6)
        d.rectangle([P(.24, .46), P(.76, .60)], fill=PAP6, outline=INK6)
        for xx in (.36, .56): d.rectangle([P(xx, .22), P(xx + .08, .46)], fill=RED6, outline=INK6)
        for k_ in range(6): d.ellipse([P(.28 + k_ * .08, .50), P(.32 + k_ * .08, .54)], fill=(60, 60, 70, 255))
        d.text(P(.5, .90), "1908", font=font(OSW, S // 10, 700), fill=PAP6, anchor="mm")
    elif name == "eyes2":
        for xx in (.3, .7):
            d.ellipse([P(xx - .16, .36), P(xx + .16, .60)], fill=PAP6, outline=INK6, width=lw)
            d.ellipse([P(xx - .06, .42), P(xx + .06, .54)], fill=(60, 90, 140, 255))
        d.text(P(.5, .78), "60-80 PIEDI · 1-3 SECONDI", font=font(OSW, S // 15, 700), fill=GOLD6, anchor="mm")
    elif name == "rally":
        d.rectangle([P(.12, .12), P(.88, .86)], fill=PAP6, outline=INK6, width=lw)
        d.text(P(.5, .24), "COMIZIO", font=font(OSW, S // 9, 700), fill=RED6, anchor="mm")
        for k_ in range(5): d.line([P(.2, .40 + k_ * .08), P(.8 - (k_ % 2) * .15, .40 + k_ * .08)], fill=(110, 100, 90, 255), width=lw)
        d.text(P(.5, .80), "VOLANTINO · SCHEMA", font=font(OSW, S // 18, 700), fill=INK6, anchor="mm")
    elif name == "deathrow":
        d.rectangle([P(.14, .14), P(.86, .86)], fill=(70, 70, 80, 255), outline=INK6, width=lw * 2)
        for k_ in range(6): d.line([P(.2 + k_ * .12, .14), P(.2 + k_ * .12, .86)], fill=(30, 30, 34, 255), width=lw * 3)
        d.text(P(.5, .50), "7 ANNI", font=font(OSW, S // 7, 700), fill=GOLD6, anchor="mm")
    elif name == "statehouse":
        d.rectangle([P(.1, .5), P(.9, .86)], fill=(190, 120, 90, 255), outline=INK6, width=lw)
        d.pieslice([P(.32, .2), P(.68, .62)], 180, 360, fill=GOLD6, outline=INK6)
        for k_ in range(6): d.rectangle([P(.16 + k_ * .12, .56), P(.22 + k_ * .12, .84)], fill=PAP6, outline=INK6)
        d.text(P(.5, .94), "STATE HOUSE · BOSTON", font=font(OSW, S // 16, 700), fill=PAP6, anchor="mm")
    elif name == "proclaim":
        d.rectangle([P(.16, .08), P(.84, .92)], fill=PAP6, outline=INK6, width=lw)
        d.text(P(.5, .18), "PROCLAMA", font=font(SERIF, S // 10, 700), fill=INK6, anchor="mm")
        d.text(P(.5, .30), "23 · 8 · 1977", font=font(OSW, S // 14, 700), fill=RED6, anchor="mm")
        for k_ in range(6): d.line([P(.24, .42 + k_ * .07), P(.76 - (k_ % 3) * .08, .42 + k_ * .07)], fill=(120, 110, 100, 255), width=lw)
        d.ellipse([P(.58, .76), P(.76, .90)], fill=RED6)
    else:
        _c66[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    _c66[k] = out
    return out

_prev_icon_66 = fx.icon
def _icon_66(name, size, color=None):
    if isinstance(name, str):
        m = spic66(name, size)
        if m is not None: return m
    return _prev_icon_66(name, size, color)
fx.icon = _icon_66
try:
    import pon; pon.icon = _icon_66
except Exception:
    pass

def cover_folder66(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 66, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 066", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL PESCIVENDOLO\nE IL CALZOLAIO", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "BOSTON · DEDHAM · 1920-1977", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
