# Elementi grafici del caso 042 (il Cupido dormiente di Michelangelo: Firenze, Roma, Urbino, Mantova, Londra).
# Tutto disegnato da codice: la statua e le persone sono SCHEMI stilizzati, non riproduzioni di opere reali. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "041-fiorentino"))
from fio import *
import fio, fx

WPL.update({"Firenze": (11.25, 43.77), "Roma": (12.50, 41.90), "Urbino": (12.64, 43.73), "Mantova": (10.79, 45.16),
            "Londra": (-0.13, 51.51), "Bologna": (11.34, 44.49), "Venezia": (12.33, 45.44), "Savona": (8.48, 44.31),
            "Caprese": (11.99, 43.64)})

MARB = (236, 232, 222, 255); MARB2 = (196, 190, 178, 255); MARB3 = (150, 144, 134, 255)
INK2 = (40, 36, 34, 255); FL1 = (240, 120, 40, 255); FL2 = (250, 200, 60, 255); RED4 = (200, 52, 42, 255)
_c42 = {}

def spic42(name, size):
    k = (name, size)
    if k in _c42: return _c42[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 45)
    if name in ("cupid", "cupid_old"):   # statua stilizzata di un amorino addormentato su una base (SCHEMA, non l'opera)
        c1, c2 = (MARB, MARB2) if name == "cupid" else ((214, 204, 184, 255), (168, 156, 136, 255))
        d.rectangle([P(.08, .70), P(.92, .86)], fill=c2, outline=MARB3, width=lw)
        d.ellipse([P(.22, .50), P(.80, .74)], fill=c1, outline=MARB3, width=lw)           # corpo disteso
        d.ellipse([P(.10, .44), P(.34, .68)], fill=c1, outline=MARB3, width=lw)           # testa
        d.arc([P(.16, .54), P(.24, .60)], 200, 340, fill=MARB3, width=lw)                 # occhio chiuso
        d.polygon([P(.40, .52), P(.52, .26), P(.62, .30), P(.56, .52)], fill=c1, outline=MARB3)   # ala
        d.line([P(.46, .48), P(.54, .32)], fill=MARB3, width=lw)
        d.ellipse([P(.70, .56), P(.90, .70)], fill=c1, outline=MARB3, width=lw)           # gambe
        if name == "cupid_old":
            for (a, b, c, e) in ((.3, .55, .36, .62), (.62, .6, .7, .66), (.2, .76, .3, .8)):
                d.line([P(a, b), P(c, e)], fill=(120, 108, 90, 255), width=lw)
    elif name == "chisel":        # scalpello e mazzuolo
        d.polygon([P(.18, .78), P(.58, .38), P(.66, .46), P(.26, .86)], fill=(170, 170, 178, 255), outline=(90, 90, 96, 255))
        d.polygon([P(.58, .38), P(.80, .16), P(.88, .24), P(.66, .46)], fill=(150, 104, 60, 255), outline=(90, 60, 30, 255))
        d.rounded_rectangle([P(.56, .62), P(.92, .78)], S // 40, fill=(130, 90, 50, 255), outline=(80, 50, 25, 255), width=lw)
        d.line([P(.74, .78), P(.74, .94)], fill=(110, 75, 40, 255), width=lw * 2)
    elif name == "fire":          # palazzo in fiamme (schema generico)
        d.rectangle([P(.12, .48), P(.88, .9)], fill=(120, 100, 90, 255), outline=(70, 60, 55, 255), width=lw)
        for x in (.2, .4, .6, .76):
            d.rectangle([P(x, .58), P(x + .08, .72)], fill=(250, 190, 60, 255))
        for (cx, h) in ((.28, .34), (.5, .46), (.72, .3)):
            d.polygon([P(cx - .12, .5), P(cx, .5 - h), P(cx + .12, .5)], fill=FL1)
            d.polygon([P(cx - .06, .5), P(cx, .5 - h * .6), P(cx + .06, .5)], fill=FL2)
    elif name == "brazier":       # braciere con panni stesi (schema)
        d.polygon([P(.3, .62), P(.7, .62), P(.62, .82), P(.38, .82)], fill=(90, 80, 74, 255), outline=(50, 45, 40, 255))
        d.line([P(.42, .82), P(.38, .94)], fill=(50, 45, 40, 255), width=lw); d.line([P(.58, .82), P(.62, .94)], fill=(50, 45, 40, 255), width=lw)
        for x in (.4, .5, .6): d.ellipse([P(x - .05, .56), P(x + .05, .64)], fill=(240, 110, 40, 255))
        d.line([P(.08, .2), P(.92, .2)], fill=(120, 100, 80, 255), width=lw)
        for x in (.14, .4, .66):
            d.rectangle([P(x, .2), P(x + .2, .44)], fill=(236, 232, 220, 255), outline=(170, 165, 150, 255), width=lw)
    elif name == "album":         # album di disegni aperto con una statuetta disegnata (schema)
        d.polygon([P(.06, .2), P(.5, .26), P(.5, .86), P(.06, .8)], fill=(238, 230, 210, 255), outline=(150, 140, 120, 255))
        d.polygon([P(.94, .2), P(.5, .26), P(.5, .86), P(.94, .8)], fill=(232, 224, 204, 255), outline=(150, 140, 120, 255))
        for j in range(5): d.line([P(.12, .36 + j * .08), P(.42, .38 + j * .08)], fill=(150, 140, 120, 255), width=lw)
        d.ellipse([P(.58, .5), P(.86, .64)], outline=INK2, width=lw); d.ellipse([P(.56, .46), P(.66, .56)], outline=INK2, width=lw)
        d.line([P(.56, .68), P(.88, .68)], fill=INK2, width=lw)
    elif name == "grotto":        # stanzino da collezione con nicchie (schema)
        d.rectangle([P(.08, .2), P(.92, .9)], fill=(110, 80, 60, 255), outline=(70, 50, 35, 255), width=lw)
        d.pieslice([P(.08, .04), P(.92, .38)], 180, 360, fill=(110, 80, 60, 255), outline=(70, 50, 35, 255))
        for x in (.18, .44, .7):
            d.rectangle([P(x, .36), P(x + .14, .62)], fill=(60, 42, 30, 255))
            d.pieslice([P(x, .3), P(x + .14, .42)], 180, 360, fill=(60, 42, 30, 255))
            d.ellipse([P(x + .03, .5), P(x + .11, .6)], fill=MARB)
        d.rectangle([P(.12, .72), P(.88, .78)], fill=(150, 110, 80, 255))
    elif name == "smokepaper":    # foglio ingiallito e annerito ai bordi (schema)
        d.rectangle([P(.18, .1), P(.82, .9)], fill=(214, 190, 140, 255), outline=(120, 90, 50, 255), width=lw)
        for j in range(7): d.line([P(.26, .24 + j * .08), P(.74, .24 + j * .08)], fill=(140, 110, 70, 255), width=lw)
        for (x, y, r) in ((.22, .14, .08), (.78, .86, .1), (.8, .16, .06), (.2, .84, .07)):
            d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(90, 70, 45, 160))
    elif name == "ducatcoin":     # moneta d'oro generica con «D» (nessun conio reale)
        d.ellipse([P(.14, .14), P(.86, .86)], fill=(230, 190, 70, 255), outline=(170, 130, 40, 255), width=lw * 2)
        d.ellipse([P(.24, .24), P(.76, .76)], outline=(190, 150, 50, 255), width=lw)
        d.text(P(.5, .5), "D", font=font(SERIF, int(S * .3), 700), fill=(150, 110, 30, 255), anchor="mm")
    elif name == "hundred":       # statua in frantumi (minaccia del mercante, schema)
        for (x, y, r) in ((.3, .5, .1), (.55, .42, .12), (.72, .62, .09), (.42, .7, .08), (.62, .78, .06), (.22, .72, .05)):
            d.polygon([P(x - r, y), P(x, y - r), P(x + r * .8, y + r * .2), P(x - r * .3, y + r)], fill=MARB, outline=MARB3)
        d.text(P(.5, .2), "100", font=font(OSW, int(S * .14), 700), fill=RED4, anchor="mm")
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c42[k] = m
    return m

_prev_icon_42 = fx.icon
def _icon_42(name, size, color=None):
    if isinstance(name, str):
        m = spic42(name, size)
        if m is not None: return m
    return _prev_icon_42(name, size, color)
fx.icon = _icon_42

def cover_folder42(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 42, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 042", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL FALSO\nDI UN RAGAZZO\nDI 21 ANNI", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "FIRENZE · ROMA · MANTOVA · LONDRA", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

def _sub_btn(scale=1.0):
    """pulsante rosso «ISCRIVITI» disegnato da noi + campanella (nessun logo ufficiale)"""
    w, h = int(330 * scale), int(92 * scale)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 5, fill=(204, 30, 30, 255), outline=(255, 255, 255, 255), width=max(2, int(3 * scale)))
    d.text((w // 2, h // 2), "ISCRIVITI", font=font(OSW, int(52 * scale), 700), fill=(255, 255, 255, 255), anchor="mm")
    return im

def _bell(sz):
    S = sz * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = lambda a, b: (a * S, b * S)
    d.ellipse([P(.44, .06), P(.56, .18)], fill=(240, 236, 226, 255))
    d.chord([P(.2, .14), P(.8, .74)], 180, 360, fill=(240, 236, 226, 255))
    d.rectangle([P(.2, .44), P(.8, .74)], fill=(240, 236, 226, 255))
    d.polygon([P(.2, .72), P(.8, .72), P(.92, .82), P(.08, .82)], fill=(240, 236, 226, 255))
    d.ellipse([P(.42, .8), P(.58, .96)], fill=(240, 236, 226, 255))
    return im.resize((sz, sz), Image.LANCZOS)

class SubBell(El):
    """pulsante ISCRIVITI + campanella che oscilla, in basso a destra (area utile), 4 secondi"""
    def __init__(self, xy, t0, dur=4.0, scale=1.0):
        super().__init__(t0, t0 + dur, 0.2); self.xy = xy
        self.btn = _sub_btn(scale); self.bell = _bell(int(84 * scale)); self.scale = scale
    def draw(self, lay, t, a):
        k = t - self.t0; x, y = self.xy
        s = back(k / 0.35) if k < 0.35 else 1.0
        b = self.btn
        if abs(s - 1) > 0.003: b = b.resize((max(1, int(b.width * s)), max(1, int(b.height * s))), Image.BILINEAR)
        place(lay, b, (x, y), "mm", a)
        ang = 22 * math.sin(k * 9.0) * max(0.0, 1 - k / 3.5)
        bl = self.bell.rotate(ang, resample=Image.BICUBIC, expand=True)
        place(lay, bl, (x + int(230 * self.scale), y), "mm", a)

def follow_card(w=900):
    """cartello finale del reel: STORIA COMPLETA SU YOUTUBE · FASCICOLO ITALIA · SEGUICI (tasto play generico)"""
    h = int(w * 0.62); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=(24, 22, 22, 235), outline=(218, 176, 96, 255), width=5)
    d.text((w // 2, int(h * .17)), "STORIA COMPLETA", font=font(OSW, int(w * .085), 700), fill=(238, 234, 226, 255), anchor="mm")
    d.text((w // 2, int(h * .32)), "SU YOUTUBE", font=font(OSW, int(w * .085), 700), fill=(218, 176, 96, 255), anchor="mm")
    place(im, wordmark(int(w * .075)), (w // 2, int(h * .52)), "mm")
    bw, bh = int(w * .56), int(h * .2); x0, y0 = (w - bw) // 2, int(h * .68)
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], bh // 4, fill=(204, 30, 30, 255))
    cx, cy = x0 + int(bh * .62), y0 + bh // 2; r = int(bh * .26)
    d.polygon([(cx - r * .6, cy - r), (cx - r * .6, cy + r), (cx + r, cy)], fill=(255, 255, 255, 255))
    d.text((x0 + bw // 2 + int(bh * .3), y0 + bh // 2), "SEGUICI", font=font(OSW, int(bh * .55), 700), fill=(255, 255, 255, 255), anchor="mm")
    return im
