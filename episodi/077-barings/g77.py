# Elementi grafici del caso 077 (Nick Leeson e il crollo della Barings, Singapore-Londra 1992-1995).
# Tutto disegnato da codice: luoghi, oggetti e persone sono SCHEMI stilizzati. Nessuna foto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "076-beck"))
from g76 import *
import g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Londra": (-0.13, 51.51), "Singapore": (103.82, 1.35), "Tokyo": (139.69, 35.69), "Osaka": (135.50, 34.69), "Kobe": (135.19, 34.69),
            "Kuala Lumpur": (101.69, 3.14), "Kota Kinabalu": (116.07, 5.98), "Brunei": (114.94, 4.89), "Bangkok": (100.50, 13.75), "Abu Dhabi": (54.37, 24.45),
            "Francoforte": (8.68, 50.11), "Watford": (-0.40, 51.66), "Giacarta": (106.85, -6.21), "Galway": (-9.05, 53.27), "Amsterdam": (4.90, 52.37),
            "New Orleans": (-90.07, 29.95), "Hong Kong": (114.17, 22.32), "Washington": (-77.04, 38.90), "Parigi": (2.35, 48.86)})

_c77 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
SKIN = (214, 178, 150, 255); NAVY = (40, 46, 70, 255); GRN = (50, 150, 90, 255); BLU = (50, 90, 170, 255); DARK = (30, 34, 40, 255)

def _trader(d, P, lw, x, y, s, jacket=(40, 90, 170, 255), arm=True):
    """sagoma di operatore di borsa con la giacca colorata (schema, non un ritratto)"""
    d.polygon([P(x - .16 * s, y + .62 * s), P(x - .13 * s, y + .2 * s), P(x + .13 * s, y + .2 * s), P(x + .16 * s, y + .62 * s)], fill=jacket, outline=INK)
    d.rectangle([P(x - .07 * s, y + .3 * s), P(x + .01 * s, y + .36 * s)], fill=PAP, outline=INK)
    d.ellipse([P(x - .08 * s, y - .02 * s), P(x + .08 * s, y + .18 * s)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(x - .085 * s, y - .04 * s), P(x + .085 * s, y + .08 * s)], 180, 360, fill=(70, 50, 36, 255))
    if arm:
        d.line([P(x + .12 * s, y + .24 * s), P(x + .24 * s, y - .06 * s)], fill=jacket, width=int(lw * 4))
        d.ellipse([P(x + .21 * s, y - .12 * s), P(x + .28 * s, y - .04 * s)], fill=SKIN, outline=INK)

def spic77(name, size):
    k = (name, size)
    if k in _c77: return _c77[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    ft = lambda r: font(TYPE, int(S * r))
    fs = lambda r: font(SERIF, int(S * r), 700)
    lab = None
    if name in ("trader77", "trader77_q"):                       # l'operatore con la giacca
        _trader(d, P, lw, .5, .3, 1.15)
        if name == "trader77_q": d.text(P(.5, .12), "?", font=f(.14), fill=RD, anchor="mm")
        lab = "OPERATORE DI BORSA · SAGOMA"
    elif name == "pit77":                                        # la sala alle grida
        d.rectangle([P(.04, .62), P(.96, .82)], fill=(90, 70, 50, 255), outline=INK, width=lw)
        cols = [(40, 90, 170, 255), (200, 50, 40, 255), (226, 182, 60, 255), (50, 150, 90, 255), (140, 60, 150, 255)]
        for j in range(5):
            _trader(d, P, lw, .14 + .18 * j, .3 + (.04 if j % 2 else 0), .6, jacket=cols[j], arm=(j % 2 == 0))
        d.rectangle([P(.1, .04), P(.9, .16)], fill=DARK, outline=GD, width=lw)
        d.text(P(.5, .1), "NIKKEI 225 · PREZZI", font=f(.055), fill=(230, 120, 60, 255), anchor="mm")
        lab = "SALA ALLE GRIDA · SCHEMA"
    elif name == "acct77":                                       # il conto 88888
        d.rectangle([P(.14, .1), P(.86, .86)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.14, .1), P(.86, .26)], fill=(120, 30, 30, 255))
        d.text(P(.5, .18), "CONTO", font=f(.07), fill=PAP, anchor="mm")
        d.text(P(.5, .42), "88888", font=f(.16), fill=INK, anchor="mm")
        for j in range(4):
            d.line([P(.22, .58 + .07 * j), P(.78, .58 + .07 * j)], fill=GRY, width=lw)
        d.text(P(.7, .75), "–", font=f(.12), fill=RD, anchor="mm")
        lab = "IL CONTO «ERRORI» · RICOSTRUZIONE"
    elif name == "note77":                                       # il biglietto
        d.polygon([P(.18, .2), P(.84, .14), P(.86, .8), P(.2, .86)], fill=(250, 240, 170, 255), outline=INK)
        d.text(P(.52, .48), "I'm\nsorry", font=font(SERIF, int(S * .13), 700), fill=INK, anchor="mm", align="center")
        lab = "«MI DISPIACE» · RICOSTRUZIONE"
    elif name == "nikkei77":                                     # grafico che scende
        d.rectangle([P(.08, .12), P(.92, .82)], fill=DARK, outline=GD, width=lw)
        pts = [(.12, .34), (.24, .30), (.34, .36), (.42, .32), (.5, .38), (.56, .56), (.64, .52), (.72, .62), (.8, .6), (.88, .7)]
        d.line([P(*p) for p in pts], fill=(230, 90, 60, 255), width=lw * 3)
        d.line([P(.12, .32), P(.88, .32)], fill=(120, 120, 130, 255), width=lw)
        d.text(P(.14, .2), "NIKKEI 225", font=f(.06), fill=PAP, anchor="lm")
        d.text(P(.86, .2), "GIÙ", font=f(.06), fill=RD, anchor="rm")
        lab = "ANDAMENTO · SCHEMA NON IN SCALA"
    elif name == "nikkei77_up":
        d.rectangle([P(.08, .12), P(.92, .82)], fill=DARK, outline=GD, width=lw)
        pts = [(.12, .7), (.24, .66), (.34, .6), (.44, .62), (.54, .5), (.64, .46), (.74, .38), (.88, .3)]
        d.line([P(*p) for p in pts], fill=(80, 200, 110, 255), width=lw * 3)
        d.text(P(.14, .2), "LA SCOMMESSA: RISALE", font=f(.05), fill=PAP, anchor="lm")
        lab = "SCHEMA NON IN SCALA"
    elif name == "straddle77":                                   # la scommessa sulla calma
        d.rectangle([P(.06, .1), P(.94, .84)], fill=DARK, outline=GD, width=lw)
        d.polygon([P(.36, .52), P(.5, .3), P(.64, .52)], fill=(50, 150, 90, 200))
        d.line([P(.1, .74), P(.36, .52), P(.5, .3), P(.64, .52), P(.9, .74)], fill=PAP, width=lw * 2)
        d.line([P(.1, .52), P(.9, .52)], fill=GRY, width=lw)
        d.text(P(.5, .2), "GUADAGNA SE È CALMO", font=f(.05), fill=(120, 220, 140, 255), anchor="mm")
        d.text(P(.17, .8), "CROLLO", font=f(.045), fill=RD, anchor="mm"); d.text(P(.83, .8), "BOOM", font=f(.045), fill=RD, anchor="mm")
        lab = "LA SCOMMESSA SULLA CALMA · SCHEMA"
    elif name == "barings77":                                    # la sede della banca
        d.polygon([P(.1, .3), P(.5, .1), P(.9, .3)], fill=(190, 180, 160, 255), outline=INK)
        d.rectangle([P(.12, .3), P(.88, .82)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        for j in range(5):
            x = .2 + .15 * j; d.rectangle([P(x - .03, .36), P(x + .03, .76)], fill=(225, 215, 195, 255), outline=INK)
        d.rectangle([P(.08, .82), P(.92, .88)], fill=(150, 140, 120, 255), outline=INK)
        d.text(P(.5, .23), "1762", font=f(.07), fill=INK, anchor="mm")
        lab = "LA BANCA · SCHEMA"
    elif name == "twohats77":                                    # una persona, due scrivanie
        for j, (x, t_) in enumerate([(.27, "OPERA"), (.73, "CONTROLLA")]):
            d.rectangle([P(x - .2, .58), P(x + .2, .66)], fill=(120, 90, 60, 255), outline=INK)
            d.rectangle([P(x - .1, .38), P(x + .1, .56)], fill=DARK, outline=GD, width=lw)
            d.text(P(x, .76), t_, font=f(.06), fill=(GD if j == 0 else RD), anchor="mm")
        _trader(d, P, lw, .5, .14, .55, arm=False)
        d.line([P(.4, .34), P(.3, .4)], fill=GD, width=lw * 2); d.line([P(.6, .34), P(.7, .4)], fill=GD, width=lw * 2)
        lab = "LA STESSA PERSONA · SCHEMA"
    elif name == "fax77":                                        # documento falso
        d.rectangle([P(.18, .1), P(.82, .86)], fill=PAP, outline=INK, width=lw)
        for j in range(6): d.line([P(.26, .3 + .08 * j), P(.74, .3 + .08 * j)], fill=GRY, width=lw)
        d.text(P(.5, .18), "CONFERMA", font=f(.07), fill=INK, anchor="mm")
        d.line([P(.2, .84), P(.8, .14)], fill=RD, width=lw * 3)
        lab = "IL DOCUMENTO FALSO · RICOSTRUZIONE"
    elif name == "margin77":                                     # soldi che partono da Londra
        d.text(P(.2, .3), "£", font=f(.3), fill=GD, anchor="mm")
        d.line([P(.32, .5), P(.74, .5)], fill=RD, width=lw * 4); d.polygon([P(.72, .42), P(.86, .5), P(.72, .58)], fill=RD)
        d.text(P(.2, .7), "LONDRA", font=f(.06), fill=PAP, anchor="mm"); d.text(P(.8, .7), "SINGAPORE", font=f(.06), fill=PAP, anchor="mm")
        lab = "I FONDI · SCHEMA"
    elif name == "onepound77":                                   # la banca per una sterlina
        d.ellipse([P(.22, .18), P(.78, .74)], fill=GD, outline=INK, width=lw * 2)
        d.ellipse([P(.28, .24), P(.72, .68)], outline=(160, 120, 40, 255), width=lw)
        d.text(P(.5, .46), "£1", font=f(.2), fill=INK, anchor="mm")
        lab = "UNA STERLINA"
    elif name == "jail77":
        d.rectangle([P(.16, .12), P(.84, .84)], fill=DARK, outline=GRY, width=lw)
        for j in range(6): d.line([P(.22 + .11 * j, .12), P(.22 + .11 * j, .84)], fill=GRY, width=lw * 3)
        d.text(P(.5, .92), "", font=f(.05), fill=PAP, anchor="mm")
        lab = "IL CARCERE · SCHEMA"
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c77[k] = out
    return out

_prev_icon_77 = fx.icon
def _icon_77(name, size, color=None):
    if isinstance(name, str):
        m = spic77(name, size)
        if m is not None: return m
    return _prev_icon_77(name, size, color)
fx.icon = _icon_77
for _m in (g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_77
    except Exception: pass

def cover_folder77(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 77, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 077", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL CONTO\n88888", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "SINGAPORE · 1992-1995", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
