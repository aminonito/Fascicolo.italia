# Elementi grafici del caso 052 (la filiale BNL di Atlanta e i prestiti all'Iraq, 1985-1993).
# Tutto disegnato da codice: persone, luoghi e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "051-baffi"))
from g51 import *
import g51, fx

WPL.update({"Atlanta": (-84.39, 33.75), "Baghdad": (44.37, 33.31), "Roma": (12.50, 41.90), "New York": (-74.0, 40.71),
            "Washington": (-77.04, 38.90), "Kuwait": (47.98, 29.37), "Teheran": (51.39, 35.69), "Londra": (-0.13, 51.51)})
_c52 = {}

def spic52(name, size):
    k = (name, size)
    if k in _c52: return _c52[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (170, 44, 38, 255); GLD = (230, 190, 60, 255)
    def head(t, y=.18, c=RED_, x0=.2, x1=.8):
        d.rectangle([P(x0, y - .08), P(x1, y + .06)], fill=c)
        d.text(P((x0 + x1) / 2, y - .01), t, font=font(OSW, int(S * .068), 700), fill=(250, 240, 220, 255), anchor="mm")
    if name == "filiale":                       # piccola filiale bancaria (schema generico)
        d.rectangle([P(.12, .34), P(.88, .88)], fill=(214, 204, 182, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .22), P(.88, .34)], fill=(60, 70, 96, 255), outline=INK, width=lw)
        d.text(P(.5, .28), "FILIALE", font=font(OSW, int(S * .08), 700), fill=(250, 245, 230, 255), anchor="mm")
        for c in range(3): d.rectangle([P(.18 + c * .24, .42), P(.34 + c * .24, .58)], fill=(150, 176, 196, 255), outline=INK, width=lw)
        d.rectangle([P(.42, .64), P(.58, .88)], fill=(110, 80, 56, 255), outline=INK, width=lw)
        d.rectangle([P(.06, .88), P(.94, .93)], fill=(150, 140, 120, 255))
    elif name == "skyline":                     # città americana generica (schema)
        for x, h_, c in ((.08, .5, 120), (.22, .3, 100), (.38, .15, 140), (.54, .35, 110), (.7, .22, 130), (.84, .45, 100)):
            d.rectangle([P(x, h_), P(x + .13, .9)], fill=(c, c + 6, c + 18, 255), outline=INK, width=lw)
            for r in range(int((.85 - h_) / .07)):
                d.line([P(x + .03, h_ + .06 + r * .07), P(x + .1, h_ + .06 + r * .07)], fill=(220, 200, 120, 255), width=lw)
        d.rectangle([P(.04, .9), P(.96, .94)], fill=(80, 80, 86, 255))
    elif name in ("registro2", "registro_x"):    # due registri: quello ufficiale e quello parallelo (schema)
        d.rectangle([P(.06, .2), P(.46, .86)], fill=(60, 90, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .26), P(.42, .4)], fill=PAP); d.text(P(.26, .33), "UFFICIALE", font=font(OSW, int(S * .05), 700), fill=INK, anchor="mm")
        d.rectangle([P(.54, .2), P(.94, .86)], fill=(90, 50, 46, 255), outline=INK, width=lw)
        d.rectangle([P(.58, .26), P(.9, .4)], fill=PAP); d.text(P(.74, .33), "PARALLELO", font=font(OSW, int(S * .05), 700), fill=INK, anchor="mm")
        if name == "registro_x":
            d.line([P(.5, .1), P(.98, .96)], fill=RED_, width=lw * 3); d.line([P(.98, .1), P(.5, .96)], fill=RED_, width=lw * 3)
        else:
            d.text(P(.74, .62), "?", font=font(OSW, int(S * .2), 700), fill=GLD, anchor="mm")
    elif name == "lcredit":                     # lettera di credito (schema generico)
        d.rectangle([P(.18, .08), P(.82, .92)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "LETTERA", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
        d.text(P(.5, .26), "DI CREDITO", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
        for r in range(5): d.line([P(.26, .38 + r * .08), P(.74 - (r % 2) * .12, .38 + r * .08)], fill=(120, 110, 96, 255), width=lw)
        d.ellipse([P(.56, .74), P(.74, .9)], outline=RED_, width=lw)
        d.line([P(.26, .82), P(.48, .8)], fill=(40, 60, 130, 255), width=lw)
    elif name == "garanzia":                    # garanzia pubblica sul credito (schema)
        d.rectangle([P(.14, .08), P(.74, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.44, .18), "GARANZIA", font=font(OSW, int(S * .075), 700), fill=INK, anchor="mm")
        for r in range(4): d.line([P(.22, .32 + r * .08), P(.66, .32 + r * .08)], fill=(120, 110, 96, 255), width=lw)
        d.polygon([P(.58, .56), P(.88, .56), P(.88, .76), P(.73, .94), P(.58, .76)], fill=(40, 90, 150, 255), outline=INK)
        d.text(P(.73, .72), "90%", font=font(OSW, int(S * .07), 700), fill=(250, 245, 230, 255), anchor="mm")
    elif name == "ricesack":                    # sacco di riso / grano (schema)
        d.polygon([P(.24, .3), P(.76, .3), P(.86, .9), P(.14, .9)], fill=(214, 196, 150, 255), outline=INK)
        d.polygon([P(.3, .3), P(.4, .14), P(.6, .14), P(.7, .3)], fill=(200, 180, 130, 255), outline=INK)
        d.line([P(.36, .26), P(.64, .26)], fill=(120, 84, 50, 255), width=lw * 2)
        d.text(P(.5, .62), "RISO", font=font(OSW, int(S * .12), 700), fill=(110, 80, 50, 255), anchor="mm")
    elif name == "whistle":                     # fischietto: chi segnala (schema)
        d.ellipse([P(.14, .36), P(.56, .78)], fill=(200, 200, 205, 255), outline=INK, width=lw)
        d.rectangle([P(.4, .36), P(.88, .52)], fill=(200, 200, 205, 255), outline=INK, width=lw)
        d.ellipse([P(.28, .5), P(.4, .62)], fill=INK)
        for j in range(3): d.arc([P(.6 + j * .06, .1 - j * .02), P(.96 + j * .02, .34)], 200, 300, fill=GLD, width=lw)
    elif name == "fronte":                      # due paesi in guerra: schema senza armi
        d.ellipse([P(.04, .26), P(.5, .8)], fill=(190, 170, 120, 255), outline=INK, width=lw)
        d.ellipse([P(.5, .2), P(.96, .78)], fill=(170, 150, 110, 255), outline=INK, width=lw)
        pts = [P(.5, .18 + j * .08 + (0.0 if j % 2 else .03)) for j in range(9)]
        d.line([(x + (S * .03 if j % 2 else -S * .03), y) for j, (x, y) in enumerate(pts)], fill=RED_, width=lw * 2)
        d.text(P(.26, .54), "IRAQ", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
        d.text(P(.74, .5), "IRAN", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
    elif name == "debito":                      # debito non pagato (schema)
        d.rectangle([P(.16, .1), P(.84, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "DEBITO", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
        for r in range(4): d.line([P(.24, .34 + r * .08), P(.76, .34 + r * .08)], fill=(120, 110, 96, 255), width=lw)
        d.text(P(.5, .76), "NON PAGATO", font=font(OSW, int(S * .07), 700), fill=RED_, anchor="mm")
    elif name == "fattoria":                    # fattoria / esportatore agricolo (schema)
        d.rectangle([P(.14, .46), P(.6, .86)], fill=(170, 50, 44, 255), outline=INK, width=lw)
        d.polygon([P(.08, .48), P(.37, .22), P(.66, .48)], fill=(120, 40, 36, 255), outline=INK)
        d.rectangle([P(.3, .62), P(.44, .86)], fill=(240, 230, 210, 255), outline=INK, width=lw)
        d.rectangle([P(.7, .3), P(.86, .86)], fill=(190, 190, 196, 255), outline=INK, width=lw)
        d.ellipse([P(.7, .22), P(.86, .38)], fill=(190, 190, 196, 255), outline=INK, width=lw)
        d.rectangle([P(.04, .86), P(.96, .92)], fill=(110, 140, 70, 255))
    elif name == "telex":                       # telescrivente (schema)
        d.rectangle([P(.12, .44), P(.88, .82)], fill=(150, 146, 136, 255), outline=INK, width=lw)
        for r in range(2):
            for c in range(8): d.rectangle([P(.18 + c * .085, .6 + r * .09), P(.24 + c * .085, .66 + r * .09)], fill=(60, 56, 52, 255))
        d.rectangle([P(.3, .08), P(.7, .46)], fill=PAP, outline=INK, width=lw)
        for r in range(4): d.line([P(.36, .16 + r * .07), P(.64, .16 + r * .07)], fill=(120, 110, 96, 255), width=lw)
    elif name == "counts":                      # capi d'accusa impilati (schema)
        for j in range(5):
            d.rectangle([P(.2 + j * .03, .12 + j * .05), P(.74 + j * .03, .82 + j * .03)], fill=(236 - j * 8, 226 - j * 8, 204 - j * 8, 255), outline=INK, width=lw)
        d.text(P(.6, .5), "347", font=font(OSW, int(S * .2), 700), fill=RED_, anchor="mm")
    elif name == "dollar":                      # banconota generica con il segno del dollaro (schema)
        d.rounded_rectangle([P(.08, .3), P(.92, .7)], radius=S // 30, fill=(150, 180, 140, 255), outline=INK, width=lw)
        d.ellipse([P(.38, .36), P(.62, .64)], fill=(120, 150, 110, 255), outline=INK, width=lw)
        d.text(P(.5, .5), "$", font=font(OSW, int(S * .16), 700), fill=(30, 60, 30, 255), anchor="mm")
    elif name == "gear52":                      # ingranaggio: macchinari (schema generico)
        cx, cy, r0, r1 = .5, .5, .3, .4
        pts = []
        for j in range(24):
            ang = j * math.pi / 12; r = r1 if (j // 2) % 2 == 0 else r0
            pts.append(P(cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=(150, 150, 158, 255), outline=INK)
        d.ellipse([P(.38, .38), P(.62, .62)], fill=(60, 60, 66, 255), outline=INK, width=lw)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c52[k] = m
    return m

_prev_icon_52 = fx.icon
def _icon_52(name, size, color=None):
    if isinstance(name, str):
        m = spic52(name, size)
        if m is not None: return m
    return _prev_icon_52(name, size, color)
fx.icon = _icon_52
import pon
pon.icon = _icon_52

def cover_folder52(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 52, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 052", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA FILIALE\nDI ATLANTA", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1985 · 4.8.1989 · 1993", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
