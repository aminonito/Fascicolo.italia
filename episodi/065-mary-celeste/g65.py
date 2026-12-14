# Elementi grafici del caso 065 (la Mary Celeste, 1861-1885). Tutto disegnato da codice: navi, persone e documenti sono SCHEMI stilizzati.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "064-tavola-doria"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g64 import *
import g64, fx, fi

WPL.update({"New York": (-74.00, 40.71), "Genova": (8.93, 44.41), "Gibilterra": (-5.35, 36.14), "Santa Maria": (-25.10, 36.97), "Azzorre": (-27.5, 38.5),
            "Spencer's Island": (-64.71, 45.35), "Cape Breton": (-60.5, 46.2), "Haiti": (-72.33, 18.54), "Boston": (-71.06, 42.36), "Lisbona": (-9.14, 38.72),
            "Ritrovamento": (-17.25, 38.33), "Marion": (-70.76, 41.70), "Nuova Scozia": (-63.6, 44.9), "Londra": (-0.13, 51.51), "Port-au-Prince": (-72.34, 18.59)})

_c65 = {}
SEA = (40, 80, 130, 255); SEA_D = (28, 56, 96, 255); HULL = (70, 50, 36, 255); SAIL = (236, 228, 206, 255); SAIL_T = (200, 190, 168, 255)
WOOD5 = (150, 106, 62, 255); INK5 = (24, 22, 20, 255); GOLD5 = (226, 186, 70, 255); RED5 = (196, 52, 40, 255)

def _brig(d, P, x, y, s, lw, torn=False, sails=True, flag=True, tilt=0):
    """brigantino stilizzato a due alberi (schema)"""
    d.polygon([P(x - .40 * s, y), P(x + .44 * s, y), P(x + .34 * s, y + .12 * s), P(x - .32 * s, y + .12 * s)], fill=HULL, outline=INK5)
    d.line([P(x - .38 * s, y + .03 * s), P(x + .42 * s, y + .03 * s)], fill=GOLD5, width=lw)
    for mx in (-.14, .16):
        d.line([P(x + mx * s, y), P(x + mx * s, y - .62 * s)], fill=WOOD5, width=lw * 2)
    d.line([P(x + .44 * s, y - .01 * s), P(x + .62 * s, y - .16 * s)], fill=WOOD5, width=lw * 2)   # bompresso
    if sails:
        if not torn:
            for mx in (.16,):
                for k, (h0, h1, wd) in enumerate([(.58, .42, .16), (.40, .24, .19), (.22, .06, .21)]):
                    d.polygon([P(x + (mx - wd) * s, y - h0 * s), P(x + (mx + wd) * s, y - h0 * s), P(x + (mx + wd + .02) * s, y - h1 * s), P(x + (mx - wd - .02) * s, y - h1 * s)], fill=SAIL, outline=INK5)
            d.polygon([P(x - .14 * s, y - .58 * s), P(x - .14 * s, y - .06 * s), P(x - .40 * s, y - .08 * s)], fill=SAIL, outline=INK5)
            d.polygon([P(x + .17 * s, y - .56 * s), P(x + .58 * s, y - .15 * s), P(x + .2 * s, y - .12 * s)], fill=SAIL_T, outline=INK5)
        else:
            d.polygon([P(x + .02 * s, y - .58 * s), P(x + .30 * s, y - .58 * s), P(x + .26 * s, y - .46 * s), P(x + .12 * s, y - .50 * s), P(x + .04 * s, y - .44 * s)], fill=SAIL_T, outline=INK5)
            d.polygon([P(x - .14 * s, y - .58 * s), P(x - .14 * s, y - .30 * s), P(x - .26 * s, y - .36 * s), P(x - .22 * s, y - .48 * s)], fill=SAIL_T, outline=INK5)
            d.line([P(x + .16 * s, y - .40 * s), P(x + .30 * s, y - .20 * s)], fill=SAIL_T, width=lw)
    if flag:
        d.polygon([P(x + .16 * s, y - .62 * s), P(x + .26 * s, y - .65 * s), P(x + .16 * s, y - .68 * s)], fill=RED5)

def _sea(d, P, y0=.78, wave=True):
    d.rectangle([P(0, y0), P(1, 1)], fill=SEA)
    if wave:
        for k in range(5):
            d.arc([P(.02 + k * .2, y0 - .03), P(.18 + k * .2, y0 + .05)], 200, 340, fill=(150, 190, 230, 255), width=4)

def spic65(name, size):
    k = (name, size)
    if k in _c65: return _c65[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    if name == "brig":
        _sea(d, P); _brig(d, P, .46, .74, 1.0, lw)
    elif name == "brig_ghost":
        _sea(d, P); _brig(d, P, .46, .74, 1.0, lw, torn=True)
        d.text(P(.5, .14), "?", font=font(SERIF, S // 5, 700), fill=GOLD5, anchor="mm")
    elif name == "brig_amazon":
        _sea(d, P); _brig(d, P, .46, .74, 1.0, lw, flag=False)
        d.rectangle([P(.18, .80), P(.74, .88)], fill=(20, 30, 50, 255)); d.text(P(.46, .84), "AMAZON", font=font(OSW, S // 14, 700), fill=SAIL, anchor="mm")
    elif name == "brig_reef":
        d.rectangle([P(0, .74), P(1, 1)], fill=(60, 150, 170, 255))
        for k in range(7): d.ellipse([P(.05 + k * .13, .76), P(.17 + k * .13, .86)], fill=(190, 170, 120, 255))
        im2 = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d2 = ImageDraw.Draw(im2); _brig(d2, P, .5, .74, .95, lw, torn=True)
        im.alpha_composite(im2.rotate(-12, center=P(.5, .74)))
    elif name == "brig_two":
        _sea(d, P); _brig(d, P, .27, .76, .55, lw, torn=True, flag=False); _brig(d, P, .74, .74, .55, lw)
    elif name == "yawl":
        _sea(d, P, .66)
        d.polygon([P(.14, .56), P(.86, .56), P(.74, .70), P(.24, .70)], fill=WOOD5, outline=INK5, width=lw)
        d.line([P(.2, .6), P(.8, .6)], fill=(110, 76, 44, 255), width=lw)
        d.line([P(.30, .40), P(.12, .78)], fill=(180, 140, 90, 255), width=lw * 2); d.line([P(.70, .40), P(.88, .78)], fill=(180, 140, 90, 255), width=lw * 2)
    elif name == "yawl_empty":
        d.rectangle([P(.1, .74), P(.9, .82)], fill=(180, 170, 150, 255))
        d.rectangle([P(.1, .70), P(.9, .74)], fill=(120, 100, 80, 255))
        d.line([P(.2, .42), P(.2, .74)], fill=(110, 90, 70, 255), width=lw * 2); d.line([P(.8, .42), P(.8, .74)], fill=(110, 90, 70, 255), width=lw * 2)
        d.line([P(.2, .42), P(.8, .42)], fill=(110, 90, 70, 255), width=lw * 2)
        d.rectangle([P(.28, .52), P(.72, .68)], outline=GOLD5, width=lw * 2)
        d.text(P(.5, .60), "?", font=font(SERIF, S // 6, 700), fill=GOLD5, anchor="mm")
    elif name == "sextant":
        d.pieslice([P(.16, .1), P(.84, .78)], 55, 125, fill=None, outline=GOLD5, width=lw * 3)
        d.line([P(.5, .14), P(.30, .74)], fill=GOLD5, width=lw * 3); d.line([P(.5, .14), P(.70, .74)], fill=GOLD5, width=lw * 3)
        d.arc([P(.16, .1), P(.84, 1.38)], 245, 295, fill=GOLD5, width=lw * 4)
        d.line([P(.5, .14), P(.6, .7)], fill=(200, 200, 210, 255), width=lw * 2)
        d.rectangle([P(.40, .28), P(.52, .38)], fill=(120, 170, 210, 255), outline=INK5)
        d.ellipse([P(.46, .10), P(.54, .18)], fill=GOLD5)
    elif name == "slate":
        d.rectangle([P(.1, .18), P(.9, .84)], fill=(150, 106, 62, 255)); d.rectangle([P(.15, .23), P(.85, .79)], fill=(48, 54, 56, 255))
        for k in range(5): d.line([P(.22, .32 + k * .1), P(.78 - (k % 3) * .1, .32 + k * .1)], fill=(220, 220, 210, 255), width=lw)
        d.text(P(.5, .13), "25 NOV", font=font(OSW, S // 12, 700), fill=GOLD5, anchor="mm")
    elif name == "logbook":
        d.rectangle([P(.16, .16), P(.84, .86)], fill=(90, 60, 40, 255), outline=INK5, width=lw)
        d.rectangle([P(.22, .22), P(.78, .80)], fill=(236, 226, 200, 255))
        d.text(P(.5, .32), "LOG", font=font(OSW, S // 10, 700), fill=(90, 60, 40, 255), anchor="mm")
        for k in range(5): d.line([P(.28, .46 + k * .07), P(.72, .46 + k * .07)], fill=(120, 110, 100, 255), width=lw)
    elif name == "sword":
        d.line([P(.2, .82), P(.72, .30)], fill=(190, 194, 200, 255), width=lw * 4)
        d.line([P(.66, .20), P(.82, .36)], fill=GOLD5, width=lw * 4); d.line([P(.74, .28), P(.88, .14)], fill=(90, 60, 40, 255), width=lw * 5)
        d.polygon([P(.14, .74), P(.30, .90), P(.62, .58), P(.46, .42)], fill=(80, 56, 40, 255), outline=INK5)
    elif name == "barrel1":
        d.ellipse([P(.22, .12), P(.78, .26)], fill=(170, 120, 70, 255), outline=INK5, width=lw)
        d.polygon([P(.22, .19), P(.78, .19), P(.84, .5), P(.78, .82), P(.22, .82), P(.16, .5)], fill=(150, 100, 56, 255), outline=INK5)
        for yy in (.3, .7): d.line([P(.18, yy), P(.82, yy)], fill=(70, 70, 76, 255), width=lw * 2)
        d.text(P(.5, .5), "ALCOL", font=font(OSW, S // 11, 700), fill=SAIL, anchor="mm")
    elif name == "barrel_empty":
        d.ellipse([P(.22, .12), P(.78, .26)], fill=(40, 30, 20, 255), outline=INK5, width=lw)
        d.polygon([P(.22, .19), P(.78, .19), P(.84, .5), P(.78, .82), P(.22, .82), P(.16, .5)], fill=(150, 100, 56, 255), outline=INK5)
        for yy in (.3, .7): d.line([P(.18, yy), P(.82, yy)], fill=(70, 70, 76, 255), width=lw * 2)
        d.text(P(.5, .5), "VUOTO", font=font(OSW, S // 11, 700), fill=SAIL, anchor="mm")
    elif name == "hatch":
        d.rectangle([P(.08, .5), P(.92, .9)], fill=(120, 86, 52, 255))
        d.rectangle([P(.28, .56), P(.72, .80)], fill=(20, 16, 14, 255))
        d.polygon([P(.28, .56), P(.72, .56), P(.66, .22), P(.34, .22)], fill=(160, 116, 70, 255), outline=INK5)
        for k in range(4): d.line([P(.34 + k * .1, .24), P(.30 + k * .12, .55)], fill=(110, 76, 44, 255), width=lw)
    elif name == "fumes":
        d.polygon([P(.22, .45), P(.78, .45), P(.84, .9), P(.16, .9)], fill=(150, 100, 56, 255), outline=INK5)
        for k in range(3):
            d.arc([P(.25 + k * .17, .08), P(.45 + k * .17, .5)], 100, 260, fill=(170, 210, 140, 255), width=lw * 3)
        d.text(P(.5, .7), "VAPORI", font=font(OSW, S // 12, 700), fill=SAIL, anchor="mm")
    elif name == "puff":
        for k in range(10):
            a_ = k * math.pi / 5; r1, r2 = .14, .42
            d.line([P(.5 + r1 * math.cos(a_), .5 + r1 * math.sin(a_)), P(.5 + r2 * math.cos(a_), .5 + r2 * math.sin(a_))], fill=(150, 190, 240, 255), width=lw * 3)
        d.ellipse([P(.36, .36), P(.64, .64)], fill=(120, 160, 220, 120), outline=(200, 220, 255, 255), width=lw * 2)
        d.text(P(.5, .92), "SENZA FIAMME", font=font(OSW, S // 13, 700), fill=SAIL, anchor="mm")
    elif name == "waterspout":
        _sea(d, P, .82)
        d.ellipse([P(.18, .06), P(.82, .26)], fill=(110, 116, 130, 255))
        d.polygon([P(.40, .2), P(.60, .2), P(.54, .82), P(.46, .82)], fill=(150, 170, 200, 200))
        for k in range(5): d.arc([P(.42, .26 + k * .11), P(.58, .34 + k * .11)], 0, 180, fill=(220, 230, 250, 255), width=lw)
    elif name == "quake":
        _sea(d, P, .4)
        d.rectangle([P(0, .78), P(1, 1)], fill=(110, 86, 60, 255))
        d.line([P(.3, .78), P(.42, .88), P(.36, .94), P(.5, 1.0)], fill=INK5, width=lw * 2)
        for k in range(3): d.arc([P(.3 - k * .1, .5 - k * .06), P(.7 + k * .1, .9 + k * .06)], 200, 340, fill=(200, 220, 250, 255), width=lw * 2)
    elif name == "magazine":
        d.rectangle([P(.2, .1), P(.82, .9)], fill=(214, 120, 60, 255), outline=INK5, width=lw)
        d.text(P(.51, .24), "RIVISTA", font=font(OSW, S // 11, 700), fill=INK5, anchor="mm")
        d.text(P(.51, .40), "1884", font=font(SERIF, S // 9, 700), fill=INK5, anchor="mm")
        d.rectangle([P(.28, .52), P(.74, .80)], outline=INK5, width=lw)
        d.text(P(.51, .66), "RACCONTO", font=font(OSW, S // 16, 700), fill=INK5, anchor="mm")
    elif name == "shipyard":
        d.rectangle([P(0, .82), P(1, 1)], fill=SEA_D)
        d.polygon([P(.1, .82), P(.9, .82), P(.9, .9), P(.1, .9)], fill=(110, 90, 70, 255))
        d.polygon([P(.2, .56), P(.8, .56), P(.72, .74), P(.28, .74)], fill=(176, 132, 80, 255), outline=INK5)
        for k in range(6): d.line([P(.26 + k * .1, .74), P(.22 + k * .1, .82)], fill=(110, 80, 50, 255), width=lw * 2)
        for k in range(5): d.arc([P(.26 + k * .1, .44), P(.36 + k * .1, .70)], 180, 360, fill=(120, 86, 52, 255), width=lw * 2)
    elif name == "chronometer":
        d.rectangle([P(.14, .2), P(.86, .86)], fill=(120, 80, 46, 255), outline=INK5, width=lw)
        d.ellipse([P(.26, .3), P(.74, .78)], fill=(236, 228, 206, 255), outline=GOLD5, width=lw * 2)
        d.line([P(.5, .54), P(.5, .36)], fill=INK5, width=lw * 2); d.line([P(.5, .54), P(.64, .6)], fill=INK5, width=lw * 2)
    elif name == "flag_us":
        d.line([P(.18, .1), P(.18, .92)], fill=(150, 150, 150, 255), width=lw * 2)
        for k in range(7): d.rectangle([P(.2, .14 + k * .06), P(.86, .2 + k * .06)], fill=(RED5 if k % 2 == 0 else SAIL))
        d.rectangle([P(.2, .14), P(.46, .38)], fill=(40, 60, 120, 255))
    elif name == "sounding":
        d.line([P(.5, .08), P(.5, .84)], fill=(150, 110, 70, 255), width=lw * 4)
        for k in range(7): d.line([P(.44, .16 + k * .1), P(.56, .16 + k * .1)], fill=INK5, width=lw)
        d.rectangle([P(.2, .84), P(.8, .96)], fill=SEA); d.rectangle([P(.44, .62), P(.56, .84)], fill=(80, 140, 200, 180))
        d.text(P(.78, .64), "3,5", font=font(OSW, S // 10, 700), fill=GOLD5, anchor="mm"); d.text(P(.78, .74), "PIEDI", font=font(OSW, S // 16, 700), fill=GOLD5, anchor="mm")
    elif name == "pump":
        d.rectangle([P(.40, .30), P(.60, .92)], fill=(120, 84, 50, 255), outline=INK5, width=lw)
        d.rectangle([P(.30, .86), P(.70, .96)], fill=(90, 64, 40, 255))
        d.line([P(.50, .30), P(.86, .14)], fill=(150, 110, 70, 255), width=lw * 4)
        d.ellipse([P(.46, .26), P(.54, .34)], fill=GOLD5)
        d.line([P(.40, .44), P(.18, .50)], fill=(120, 84, 50, 255), width=lw * 4)
        for k in range(3): d.ellipse([P(.10 - k * .02, .54 + k * .08), P(.16 - k * .02, .60 + k * .08)], fill=(120, 170, 220, 255))
    elif name in ("folder", "folder_x"):
        d.polygon([P(.10, .26), P(.40, .26), P(.46, .32), P(.90, .32), P(.90, .84), P(.10, .84)], fill=(196, 160, 104, 255), outline=INK5)
        d.rectangle([P(.16, .38), P(.84, .80)], fill=(236, 226, 200, 255))
        for k in range(4): d.line([P(.22, .48 + k * .08), P(.78, .48 + k * .08)], fill=(120, 110, 100, 255), width=lw)
        if name == "folder_x":
            d.ellipse([P(.62, .12), P(.90, .40)], fill=RED5); d.text(P(.76, .26), "?", font=font(SERIF, S // 6, 700), fill=SAIL, anchor="mm")
    elif name == "food":
        for k, (x0, c_) in enumerate([(.10, (170, 140, 96, 255)), (.38, (190, 160, 110, 255)), (.66, (160, 128, 86, 255))]):
            d.rounded_rectangle([P(x0, .40), P(x0 + .24, .86)], S // 20, fill=c_, outline=INK5, width=lw)
            d.line([P(x0 + .04, .48), P(x0 + .20, .48)], fill=INK5, width=lw)
        d.text(P(.5, .26), "VIVERI", font=font(OSW, S // 9, 700), fill=GOLD5, anchor="mm")
    elif name == "crowd":
        cols = [(70, 90, 140, 255), (150, 70, 60, 255), (80, 120, 80, 255), (120, 100, 70, 255), (90, 90, 100, 255)]
        for k, (x, y, s_) in enumerate([(.2, .62, .9), (.38, .56, 1.0), (.56, .60, .95), (.74, .56, 1.0), (.46, .70, .85)]):
            d.ellipse([P(x - .06 * s_, y - .30 * s_), P(x + .06 * s_, y - .18 * s_)], fill=(220, 190, 150, 255))
            d.rounded_rectangle([P(x - .09 * s_, y - .16 * s_), P(x + .09 * s_, y + .22 * s_)], S // 30, fill=cols[k])
    elif name == "tree_rings":
        for k in range(8): d.ellipse([P(.5 - .05 * k - .04, .5 - .05 * k - .04), P(.5 + .05 * k + .04, .5 + .05 * k + .04)], outline=(150, 106, 62, 255), width=lw * 2)
        d.ellipse([P(.07, .07), P(.93, .93)], outline=(90, 60, 40, 255), width=lw * 5)
    else:
        _c65[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    _c65[k] = out
    return out

_prev_icon_65 = fx.icon
def _icon_65(name, size, color=None):
    if isinstance(name, str):
        m = spic65(name, size)
        if m is not None: return m
    return _prev_icon_65(name, size, color)
fx.icon = _icon_65
try:
    import pon; pon.icon = _icon_65
except Exception:
    pass

def cover_folder65(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 65, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 065", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA NAVE\nSENZA NESSUNO", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "NEW YORK · AZZORRE · GIBILTERRA · GENOVA", font=font(TYPE, int(w * 0.036)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

import json
_geo65 = None
def _geo():
    global _geo65
    if _geo65 is None:
        _geo65 = json.load(open(os.path.join(fi.HERE, "countries.geojson")))["features"]
    return _geo65

_atl = {}
def atl_img(pins, route=(), W_=1400, H_=640, bbox=None, hl=(), ship_at=None, title="SCHEMA"):
    """mappa (Natural Earth) disegnata da codice: pins = nomi in WPL, route = percorso, bbox = (lon0, lon1, lat0, lat1)"""
    key = (tuple(pins), tuple(route), W_, H_, bbox, tuple(hl), ship_at, title)
    if key in _atl: return _atl[key]
    if bbox is None:
        los = [WPL[q][0] for q in pins]; las = [WPL[q][1] for q in pins]
        lo0, lo1, la0, la1 = min(los), max(los), min(las), max(las)
        pl = max(3, (lo1 - lo0) * .18); pa = max(2, (la1 - la0) * .25)
        lo0, lo1, la0, la1 = lo0 - pl, lo1 + pl, la0 - pa, la1 + pa
    else:
        lo0, lo1, la0, la1 = bbox
    k = math.cos(math.radians((la0 + la1) / 2))
    sx = (W_) / ((lo1 - lo0) * k); sy = (H_) / (la1 - la0); s = min(sx, sy)
    cx, cy = (lo0 + lo1) / 2, (la0 + la1) / 2
    P = lambda lo, la: (W_ / 2 + (lo - cx) * k * s, H_ / 2 - (la - cy) * s)
    im = Image.new("RGBA", (W_, H_), (24, 44, 70, 255)); d = ImageDraw.Draw(im)
    for g_ in range(-180, 181, 10):
        d.line([P(g_, -80), P(g_, 85)], fill=(34, 56, 84, 255), width=2)
    for g_ in range(-80, 81, 10):
        d.line([P(-180, g_), P(180, g_)], fill=(34, 56, 84, 255), width=2)
    for ft in _geo():
        g = ft["geometry"]; name = ft["properties"].get("ADMIN", "")
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for p in polys:
            xs = [x for x, y in p[0]]
            if max(xs) < lo0 - 20 or min(xs) > lo1 + 20: continue
            pts = [P(x, y) for x, y in p[0]]
            d.polygon(pts, fill=((120, 96, 62, 255) if name in hl else (70, 64, 56, 255)), outline=(130, 120, 104, 255))
    if len(route) > 1:
        pts = [P(*WPL[q]) for q in route]
        for a_, b_ in zip(pts, pts[1:]):
            L = math.dist(a_, b_); n = max(2, int(L / 22))
            for j in range(0, n, 2):
                u0, u1 = j / n, min(1, (j + 1) / n)
                d.line([(a_[0] + (b_[0] - a_[0]) * u0, a_[1] + (b_[1] - a_[1]) * u0), (a_[0] + (b_[0] - a_[0]) * u1, a_[1] + (b_[1] - a_[1]) * u1)], fill=(220, 70, 50, 255), width=6)
    f = font(OSW, 34, 700); placed = []
    for j, q in enumerate(pins):
        x, y = P(*WPL[q])
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=((220, 60, 45, 255) if j == 0 else (235, 195, 60, 255)), outline=(20, 18, 16, 255), width=3)
        lab = q.upper(); tw = d.textlength(lab, font=f)
        cands = [(x + 20, y - 20), (x - 20 - tw, y - 20), (x + 20, y - 62), (x - 20 - tw, y - 62), (x + 20, y + 16), (x - 20 - tw, y + 16), (x - tw / 2, y + 22), (x - tw / 2, y - 66)]
        box = None
        for (lx, ly) in cands:
            b = (lx - 6, ly, lx + tw + 6, ly + 42)
            if all(b[2] < c[0] or b[0] > c[2] or b[3] < c[1] or b[1] > c[3] for c in placed) and b[0] > 4 and b[2] < W_ - 4 and b[1] > 4 and b[3] < H_ - 40:
                box = b; break
        if box is None:
            lx, ly = min(max(8, x - tw / 2), W_ - tw - 8), min(max(8, y + 18), H_ - 90); box = (lx - 6, ly, lx + tw + 6, ly + 42)
        placed.append(box)
        d.rectangle(box, fill=(14, 12, 11, 225)); d.text((box[0] + 6, box[1] + 2), lab, font=f, fill=(255, 255, 255, 255))
    if ship_at:
        x, y = P(*WPL[ship_at]); place(im, fx.icon("brig_ghost", 120), (x, y - 70), "mm")
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(150, 130, 100, 255), width=4)
    d.text((18, 14), title, font=font(OSW, 30, 700), fill=(230, 190, 60, 255), anchor="la")
    d.text((W_ - 16, H_ - 14), "mappa: Natural Earth · schema non in scala · posizioni approssimate", font=font(COURR, 20), fill=(190, 180, 160, 255), anchor="rs")
    _atl[key] = im
    return im
