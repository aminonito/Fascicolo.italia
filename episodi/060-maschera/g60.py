# Elementi grafici del caso 060 (la Maschera di ferro, 1669-1703).
# Tutto disegnato da codice: persone, fortezze, maschere e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun ritratto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "059-guerrieri"))
from g59 import *
import g59, fx, pon, fi

WPL.update({"Pinerolo": (7.35, 44.89), "Exilles": (6.93, 45.10), "Santa Margherita": (7.05, 43.52), "Cannes": (7.01, 43.55),
            "Parigi": (2.35, 48.86), "Calais": (1.86, 50.95), "Dunkerque": (2.38, 51.03), "Casale": (8.45, 45.13),
            "Torino": (7.69, 45.07), "Mantova": (10.79, 45.16), "Valenza": (8.64, 45.01), "Versailles": (2.12, 48.80),
            "Bologna": (11.34, 44.49), "Briançon": (6.64, 44.90), "Londra": (-0.13, 51.51), "Saint-Germain": (2.09, 48.90),
            "Venezia": (12.33, 45.44), "Vienna": (16.37, 48.21), "Madrid": (-3.70, 40.42), "Cuneo": (7.55, 44.39)})

_c60 = {}
INK = (36, 30, 28, 255); STONE = (150, 140, 124, 255); STONE_D = (110, 102, 90, 255); STONE_L = (186, 176, 158, 255)
VEL = (26, 24, 30, 255); SKIN = (222, 190, 160, 255); GLD = (222, 178, 70, 255); RED_ = (190, 44, 38, 255)
SEA = (52, 96, 140, 255); SEA_L = (80, 128, 170, 255); GRASS = (90, 120, 70, 255); IRON = (120, 124, 130, 255)
CREAM = (236, 226, 204, 255); WOOD = (120, 82, 50, 255); WOOD_D = (84, 56, 34, 255)

def _tower(d, P, x0, x1, y0, y1, lw, col=STONE, cap=True):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=col, outline=INK, width=lw)
    if cap:
        n = 4; w = (x1 - x0) / (2 * n - 1)
        for k in range(n): d.rectangle([P(x0 + 2 * k * w, y0 - .04), P(x0 + (2 * k + 1) * w, y0)], fill=col, outline=INK, width=lw)

def _head(d, P, lw, mask=True, iron=False, cx=.5):
    d.rounded_rectangle([P(cx - .30, .80), P(cx + .30, 1.0)], radius=40, fill=(70, 64, 70, 255))         # spalle
    d.ellipse([P(cx - .2, .16), P(cx + .2, .70)], fill=SKIN, outline=INK, width=lw)                       # testa
    d.chord([P(cx - .21, .13), P(cx + .21, .5)], 180, 360, fill=(230, 230, 232, 255))                    # capelli bianchi
    d.rectangle([P(cx - .07, .68), P(cx + .07, .82)], fill=SKIN)
    if mask and not iron:
        d.rounded_rectangle([P(cx - .22, .32), P(cx + .22, .50)], radius=30, fill=VEL, outline=INK, width=lw)
        for s in (-1, 1): d.ellipse([P(cx + s * .1 - .045, .38), P(cx + s * .1 + .045, .44)], fill=(10, 10, 12, 255), outline=(90, 90, 100, 255), width=lw)
        d.line([P(cx - .22, .4), P(cx - .3, .36)], fill=VEL, width=lw * 2); d.line([P(cx + .22, .4), P(cx + .3, .36)], fill=VEL, width=lw * 2)
    if iron:
        d.rounded_rectangle([P(cx - .21, .2), P(cx + .21, .66)], radius=50, fill=IRON, outline=INK, width=lw)
        for s in (-1, 1): d.rectangle([P(cx + s * .1 - .05, .38), P(cx + s * .1 + .05, .41)], fill=(15, 15, 18, 255))
        d.rectangle([P(cx - .07, .54), P(cx + .07, .56)], fill=(15, 15, 18, 255))
        for (a, b) in [(-.17, .24), (.17, .24), (-.17, .6), (.17, .6), (0, .22)]: d.ellipse([P(cx + a - .015, b - .015), P(cx + a + .015, b + .015)], fill=(70, 72, 78, 255))
    d.line([P(cx - .04, .6), P(cx + .04, .6)], fill=INK, width=lw)

def spic60(name, size):
    k = (name, size)
    if k in _c60: return _c60[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 70)
    if name == "vmask":                                    # uomo con maschera di velluto nero (sagoma)
        _head(d, P, lw)
    elif name == "imask":                                  # la maschera di ferro della leggenda
        _head(d, P, lw, mask=False, iron=True)
    elif name == "nomask":                                 # uomo senza volto (sagoma, punto interrogativo)
        _head(d, P, lw, mask=False)
        d.ellipse([P(.3, .16), P(.7, .7)], fill=(60, 56, 62, 255), outline=INK, width=lw)
        d.text(P(.5, .45), "?", font=font(SERIF, int(S * .34), 700), fill=GLD, anchor="mm")
    elif name == "maskobj":                                # maschera di velluto (oggetto)
        d.rounded_rectangle([P(.1, .32), P(.9, .64)], radius=S // 9, fill=(58, 42, 66, 255), outline=(150, 140, 160, 255), width=lw)
        for s in (-1, 1): d.ellipse([P(.5 + s * .2 - .09, .4), P(.5 + s * .2 + .09, .53)], fill=(0, 0, 0, 0), outline=(110, 106, 120, 255), width=lw)
        d.polygon([P(.46, .64), P(.54, .64), P(.5, .58)], fill=(0, 0, 0, 0))
        d.line([P(.1, .46), P(.02, .3)], fill=VEL, width=lw * 2); d.line([P(.9, .46), P(.98, .3)], fill=VEL, width=lw * 2)
        for k_ in range(10): d.line([P(.14 + k_ * .075, .35), P(.18 + k_ * .075, .6)], fill=(74, 56, 84, 255), width=2)
    elif name == "bastille":                               # la Bastiglia: torri rotonde (schema)
        d.rectangle([P(.05, .92), P(.95, .97)], fill=(80, 74, 66, 255))
        d.rectangle([P(.1, .38), P(.9, .92)], fill=STONE_D, outline=INK, width=lw)
        for k_, x in enumerate((.06, .3, .54, .78)):
            d.rectangle([P(x, .22), P(x + .16, .92)], fill=STONE, outline=INK, width=lw)
            d.ellipse([P(x, .18), P(x + .16, .26)], fill=STONE_L, outline=INK, width=lw)
            for j in range(3): d.rectangle([P(x + .065, .36 + j * .17), P(x + .095, .43 + j * .17)], fill=(30, 28, 30, 255))
        d.rectangle([P(.44, .72), P(.56, .92)], fill=(40, 34, 30, 255))
    elif name == "donjon":                                 # fortezza di Pinerolo: mastio sulla collina (schema)
        d.polygon([P(0, .95), P(.2, .6), P(.8, .55), P(1, .95)], fill=GRASS)
        d.rectangle([P(.18, .45), P(.82, .62)], fill=STONE_D, outline=INK, width=lw)
        _tower(d, P, .4, .6, .14, .62, lw)
        _tower(d, P, .16, .28, .36, .62, lw); _tower(d, P, .72, .84, .36, .62, lw)
        for j in range(3): d.rectangle([P(.48, .24 + j * .12), P(.52, .3 + j * .12)], fill=(30, 28, 30, 255))
    elif name == "smarg":                                  # isola di Santa Margherita con il forte (schema)
        d.rectangle([P(0, .55), P(1, 1)], fill=SEA)
        for j in range(4): d.arc([P(.05 + j * .24, .8), P(.21 + j * .24, .9)], 200, 340, fill=SEA_L, width=lw)
        d.ellipse([P(.06, .5), P(.94, .74)], fill=(214, 196, 150, 255)); d.ellipse([P(.1, .47), P(.9, .68)], fill=GRASS)
        d.rectangle([P(.3, .32), P(.7, .58)], fill=STONE_L, outline=INK, width=lw)
        for x in (.27, .63): d.rectangle([P(x, .28), P(x + .1, .58)], fill=STONE, outline=INK, width=lw)
        for j in range(3): d.rectangle([P(.38 + j * .1, .42), P(.42 + j * .1, .47)], fill=(30, 28, 30, 255))
        d.line([P(.5, .32), P(.5, .14)], fill=INK, width=lw); d.polygon([P(.5, .14), P(.62, .18), P(.5, .22)], fill=(235, 235, 240, 255))
    elif name == "litter":                                 # portantina chiusa da tende (schema)
        d.line([P(.02, .62), P(.98, .62)], fill=WOOD_D, width=lw * 3)
        d.rectangle([P(.28, .22), P(.72, .78)], fill=WOOD, outline=INK, width=lw)
        d.polygon([P(.24, .24), P(.5, .1), P(.76, .24)], fill=WOOD_D, outline=INK)
        d.rectangle([P(.34, .3), P(.66, .62)], fill=(70, 60, 54, 255))
        for j in range(5): d.line([P(.36 + j * .07, .3), P(.36 + j * .07, .62)], fill=(110, 96, 80, 255), width=lw)
    elif name == "doors3":                                 # tre porte una dopo l'altra (schema)
        for j, (m, c) in enumerate([(.0, (90, 66, 44, 255)), (.1, (110, 80, 52, 255)), (.2, (130, 96, 62, 255))]):
            d.rectangle([P(.12 + m, .08 + m * .8), P(.88 - m, .96 - m * .3)], fill=(40, 36, 34, 255), outline=INK, width=lw)
            d.rectangle([P(.16 + m, .12 + m * .8), P(.84 - m, .94 - m * .3)], fill=c, outline=INK, width=lw)
            d.ellipse([P(.74 - m, .55), P(.79 - m, .6)], fill=GLD)
        d.rectangle([P(.42, .34), P(.58, .4)], fill=(20, 18, 18, 255))
    elif name == "twins":                                  # due sagome identiche con corona (ipotesi)
        for x in (.28, .72):
            d.ellipse([P(x - .11, .22), P(x + .11, .46)], fill=SKIN, outline=INK, width=lw)
            d.polygon([P(x - .2, .95), P(x - .16, .5), P(x + .16, .5), P(x + .2, .95)], fill=(60, 80, 150, 255), outline=INK)
            d.polygon([P(x - .1, .22), P(x - .1, .12), P(x - .05, .17), P(x, .1), P(x + .05, .17), P(x + .1, .12), P(x + .1, .22)], fill=GLD, outline=INK)
        d.text(P(.5, .4), "=", font=font(OSW, int(S * .2), 700), fill=WHITE + (255,), anchor="mm")
    elif name == "sunking":                                # il sole (emblema del re, schema)
        for k_ in range(16):
            a = k_ * math.pi / 8; r0, r1 = .3, (.48 if k_ % 2 == 0 else .42)
            d.polygon([P(.5 + r0 * math.cos(a - .12), .5 + r0 * math.sin(a - .12)), P(.5 + r1 * math.cos(a), .5 + r1 * math.sin(a)), P(.5 + r0 * math.cos(a + .12), .5 + r0 * math.sin(a + .12))], fill=GLD)
        d.ellipse([P(.22, .22), P(.78, .78)], fill=(236, 196, 80, 255), outline=(170, 120, 40, 255), width=lw)
    elif name == "guitar":
        d.ellipse([P(.18, .5), P(.58, .9)], fill=(190, 130, 70, 255), outline=INK, width=lw); d.ellipse([P(.26, .34), P(.56, .62)], fill=(190, 130, 70, 255), outline=INK, width=lw)
        d.ellipse([P(.33, .58), P(.45, .7)], fill=(50, 34, 24, 255))
        d.line([P(.4, .64), P(.86, .12)], fill=WOOD_D, width=lw * 4); d.rectangle([P(.8, .06), P(.92, .16)], fill=WOOD_D)
    elif name == "starfort":                               # cittadella a stella (Casale, schema)
        d.rectangle([P(0, 0), P(1, 1)], fill=(0, 0, 0, 0))
        pts = []
        for k_ in range(12):
            a = k_ * math.pi / 6 - math.pi / 2; r = .46 if k_ % 2 == 0 else .28
            pts.append(P(.5 + r * math.cos(a), .5 + r * math.sin(a)))
        d.polygon(pts, fill=STONE_L, outline=INK); d.ellipse([P(.36, .36), P(.64, .64)], fill=GRASS, outline=INK, width=lw)
        d.rectangle([P(.45, .42), P(.55, .58)], fill=STONE_D, outline=INK, width=lw)
    elif name == "whitewash":                              # muro imbiancato con pennello
        d.rectangle([P(.06, .1), P(.94, .9)], fill=(140, 130, 116, 255), outline=INK, width=lw)
        d.rectangle([P(.06, .1), P(.6, .9)], fill=(240, 238, 230, 255))
        d.line([P(.6, .3), P(.82, .62)], fill=WOOD, width=lw * 4); d.rectangle([P(.54, .22), P(.66, .34)], fill=(230, 226, 210, 255), outline=INK, width=lw)
    elif name == "musket":                                 # moschettiere (sagoma con cappello piumato)
        d.polygon([P(.36, .95), P(.38, .5), P(.62, .5), P(.64, .95)], fill=(50, 70, 140, 255), outline=INK)
        d.polygon([P(.38, .5), P(.5, .62), P(.62, .5)], fill=(235, 235, 240, 255))
        d.line([P(.5, .52), P(.5, .9)], fill=(235, 235, 240, 255), width=lw * 2); d.line([P(.42, .66), P(.58, .66)], fill=(235, 235, 240, 255), width=lw * 2)
        d.ellipse([P(.4, .26), P(.6, .48)], fill=SKIN, outline=INK, width=lw)
        d.ellipse([P(.28, .22), P(.72, .3)], fill=(40, 34, 30, 255)); d.chord([P(.4, .12), P(.6, .3)], 180, 360, fill=(40, 34, 30, 255))
        d.line([P(.58, .2), P(.74, .06)], fill=(230, 60, 50, 255), width=lw * 3)
    elif name == "waxseal":                                # lettera piegata con sigillo di ceralacca (schema)
        d.polygon([P(.1, .25), P(.9, .25), P(.9, .8), P(.1, .8)], fill=CREAM, outline=INK)
        d.line([P(.1, .25), P(.5, .55), P(.9, .25)], fill=(170, 160, 140, 255), width=lw)
        d.ellipse([P(.38, .44), P(.62, .68)], fill=(170, 30, 34, 255), outline=(110, 20, 20, 255), width=lw)
        d.line([P(.48, .66), P(.44, .78)], fill=(170, 30, 34, 255), width=lw * 2); d.line([P(.52, .66), P(.56, .78)], fill=(170, 30, 34, 255), width=lw * 2)
    elif name == "dumasbook":                              # romanzo (copertina generica, non originale)
        d.rectangle([P(.2, .08), P(.8, .92)], fill=(110, 30, 34, 255), outline=INK, width=lw)
        d.rectangle([P(.26, .14), P(.74, .86)], outline=GLD, width=lw)
        im2 = spic60("maskobj", size); 
    else:
        _c60[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    if name == "dumasbook":
        m = spic60("maskobj", int(size * .45)); out.paste(m, (int(size * .275), int(size * .3)), m)
    _c60[k] = out
    return out

_prev_icon_60 = fx.icon
def _icon_60(name, size, color=None):
    if isinstance(name, str):
        m = spic60(name, size)
        if m is not None: return m
    return _prev_icon_60(name, size, color)
fx.icon = _icon_60
pon.icon = _icon_60

def cover_folder60(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 60, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 060", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA MASCHERA\nDI FERRO", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1669 · 1681 · 1687 · 1698 · 1703", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
