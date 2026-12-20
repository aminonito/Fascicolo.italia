# Elementi grafici del caso 076 (Adolf Beck, Londra 1895-1909: condannato due volte per i reati di un altro).
# Tutto disegnato da codice: luoghi, oggetti e persone sono SCHEMI stilizzati. Nessuna foto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "075-alcatraz"))
from g75 import *
import g75, g74, g73, g72, g71, g70, g69, g68, fx, fi
from g75 import cover_folder75

WPL.update({"Londra": (-0.13, 51.51), "Norvegia": (10.75, 59.91), "Sud America": (-58.4, -34.6), "Buenos Aires": (-58.4, -34.6), "Lima": (-77.03, -12.05),
            "Portland (Dorset)": (-2.44, 50.55), "Vienna": (16.37, 48.21), "Costa Azzurra": (7.27, 43.70), "Stati Uniti": (-74.0, 40.7)})

_c76 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
SKIN = (214, 178, 150, 255); GREYH = (200, 200, 204, 255); BRICK = (150, 90, 70, 255); FOG = (110, 110, 120, 255); NAVY = (40, 46, 70, 255)

def _gent(d, P, lw, x, y, s, hair=GREYH, coat=NAVY, hat=True, q=False):
    """sagoma di gentiluomo vittoriano: cilindro, capelli grigi, baffi, redingote (schema, non un ritratto)"""
    d.polygon([P(x - .16 * s, y + .62 * s), P(x - .12 * s, y + .2 * s), P(x + .12 * s, y + .2 * s), P(x + .16 * s, y + .62 * s)], fill=coat, outline=INK)
    d.polygon([P(x - .03 * s, y + .2 * s), P(x, y + .34 * s), P(x + .03 * s, y + .2 * s)], fill=PAP)
    d.ellipse([P(x - .08 * s, y - .02 * s), P(x + .08 * s, y + .18 * s)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(x - .085 * s, y - .03 * s), P(x + .085 * s, y + .1 * s)], 180, 360, fill=hair)
    d.rectangle([P(x - .05 * s, y + .11 * s), P(x + .05 * s, y + .13 * s)], fill=hair)
    if hat:
        d.rectangle([P(x - .065 * s, y - .2 * s), P(x + .065 * s, y + .0 * s)], fill=(20, 20, 24, 255))
        d.rectangle([P(x - .11 * s, y - .01 * s), P(x + .11 * s, y + .02 * s)], fill=(20, 20, 24, 255))
    if q: d.text(P(x, y + .08 * s), "?", font=font(OSW, int(P(.12 * s, 0)[0] + 1), 700), fill=RD, anchor="mm")

def spic76(name, size):
    k = (name, size)
    if k in _c76: return _c76[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    ft = lambda r: font(TYPE, int(S * r))
    fs = lambda r: font(SERIF, int(S * r), 700)
    lab = None
    if name in ("gent76", "gent76_nl", "gent76_q"):               # il gentiluomo dai capelli grigi
        _gent(d, P, lw, .5, .28, 1.0, q=(name == "gent76_q"))
        if name == "gent76": lab = "«LORD WILLOUGHBY» · SAGOMA"
        elif name == "gent76_q": lab = "CHI È? · SAGOMA"
    elif name == "double76":                                       # due sagome uguali
        _gent(d, P, lw, .3, .3, .85); _gent(d, P, lw, .7, .3, .85)
        d.text(P(.5, .5), "=?", font=f(.14), fill=RD, anchor="mm")
        d.text(P(.3, .86), "BECK", font=f(.06), fill=GD, anchor="mm"); d.text(P(.7, .86), "L'ALTRO", font=f(.06), fill=GD, anchor="mm")
        lab = "SAGOME · NON RITRATTI"
    elif name == "watch76":                                        # orologio da taschino
        d.line([P(.5, .08), P(.5, .2)], fill=GD, width=lw * 2)
        d.ellipse([P(.44, .12), P(.56, .22)], outline=GD, width=lw * 2)
        d.ellipse([P(.2, .2), P(.8, .8)], fill=GD, outline=INK, width=lw)
        d.ellipse([P(.26, .26), P(.74, .74)], fill=PAP, outline=INK, width=lw)
        for j in range(12):
            a_ = j * math.pi / 6; d.line([P(.5 + .2 * math.cos(a_), .5 + .2 * math.sin(a_)), P(.5 + .22 * math.cos(a_), .5 + .22 * math.sin(a_))], fill=INK, width=lw)
        d.line([P(.5, .5), P(.5, .34)], fill=INK, width=lw * 2); d.line([P(.5, .5), P(.62, .56)], fill=INK, width=lw * 2)
        lab = "L'OROLOGIO"
    elif name == "rings76":                                         # anelli e orecchini
        for j, (x, c) in enumerate([(.3, RD), (.5, (60, 120, 200, 255)), (.7, (40, 160, 90, 255))]):
            d.ellipse([P(x - .12, .4), P(x + .12, .64)], outline=GD, width=lw * 4)
            d.polygon([P(x, .3), P(x - .06, .38), P(x, .44), P(x + .06, .38)], fill=c, outline=INK)
        lab = "ANELLI E GIOIELLI"
    elif name == "cheque76":                                        # assegno senza valore
        d.rectangle([P(.06, .28), P(.94, .7)], fill=PAP, outline=INK, width=lw)
        d.text(P(.1, .34), "PAGATE AL PORTATORE", font=ft(.045), fill=INK, anchor="la")
        d.text(P(.88, .44), "£ 40", font=fs(.1), fill=INK, anchor="rm")
        for j in range(2): d.line([P(.1, .52 + j * .07), P(.62, .52 + j * .07)], fill=GRY, width=lw)
        d.text(P(.75, .62), "L. W.", font=fs(.05), fill=(40, 40, 120, 255), anchor="mm")
        st = stamp_img("SENZA VALORE", size=int(S * .07), rot=-12); place(im, st, P(.5, .5), "mm")
        lab = "L'ASSEGNO · RICOSTRUZIONE"
    elif name == "pawn76":                                          # banco dei pegni: tre sfere
        d.rectangle([P(.2, .4), P(.8, .86)], fill=BRICK, outline=INK, width=lw)
        d.rectangle([P(.3, .56), P(.7, .86)], fill=(60, 50, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.22, .42), P(.78, .52)], fill=(40, 40, 46, 255)); d.text(P(.5, .47), "PEGNI", font=f(.06), fill=GD, anchor="mm")
        d.line([P(.5, .1), P(.5, .26)], fill=INK, width=lw * 2); d.line([P(.34, .18), P(.66, .18)], fill=INK, width=lw * 2)
        for (x, y) in [(.34, .28), (.66, .28), (.5, .36)]: d.ellipse([P(x - .06, y - .06), P(x + .06, y + .06)], fill=GD, outline=INK, width=lw)
        lab = "IL BANCO DEI PEGNI"
    elif name == "street76":                                        # Victoria Street, Londra, 1895
        d.rectangle([P(.02, .1), P(.98, .86)], fill=FOG)
        for j in range(4):
            x = .06 + j * .23
            d.rectangle([P(x, .2 + (j % 2) * .06), P(x + .2, .72)], fill=(BRICK if j % 2 else (170, 160, 140, 255)), outline=INK, width=lw)
            for r in range(3):
                for c in range(2): d.rectangle([P(x + .03 + c * .09, .3 + (j % 2) * .06 + r * .13), P(x + .08 + c * .09, .38 + (j % 2) * .06 + r * .13)], fill=(240, 210, 120, 255))
        d.rectangle([P(.02, .72), P(.98, .86)], fill=(70, 70, 76, 255))
        d.line([P(.84, .5), P(.84, .72)], fill=INK, width=lw * 2); d.rectangle([P(.82, .45), P(.86, .5)], fill=GD, outline=INK)
        d.text(P(.29, .68), "135", font=f(.05), fill=INK, anchor="mm")
        lab = "VICTORIA STREET · 1895 · SCHEMA"
    elif name == "lineup76":                                        # confronto all'americana
        d.rectangle([P(.04, .14), P(.96, .8)], fill=(70, 74, 84, 255), outline=INK, width=lw)
        for j in range(6): d.line([P(.04, .26 + j * .09), P(.96, .26 + j * .09)], fill=(110, 116, 128, 255), width=lw)
        for j in range(6):
            x = .14 + j * .145; grey = (j == 3)
            _gent(d, P, lw, x, .3, .62, hair=(GREYH if grey else (70, 50, 36, 255)), hat=False)
        d.ellipse([P(.49, .18), P(.67, .8)], outline=RD, width=lw * 2)
        lab = "IL CONFRONTO · SCHEMA"
    elif name == "quarry76":                                        # le cave di Portland
        d.rectangle([P(.04, .14), P(.96, .84)], fill=(190, 186, 170, 255), outline=INK, width=lw)
        for r in range(4):
            for c in range(4 - r):
                x = .08 + c * .22 + r * .11; y = .66 - r * .14
                d.rectangle([P(x, y), P(x + .2, y + .13)], fill=(220, 214, 196, 255), outline=INK, width=lw)
        d.line([P(.7, .3), P(.86, .2)], fill=(120, 80, 50, 255), width=lw * 3); d.polygon([P(.82, .16), P(.92, .2), P(.88, .26)], fill=(120, 120, 126, 255))
        lab = "LE CAVE DI PORTLAND · SCHEMA"
    elif name in ("number76", "number76w"):                         # il numero di matricola
        d.rectangle([P(.14, .26), P(.86, .66)], fill=PAP, outline=INK, width=lw * 2)
        d.text(P(.5, .36), "MATRICOLA", font=ft(.05), fill=INK, anchor="mm")
        d.text(P(.5, .52), "D 523" if name == "number76" else "D 523 W", font=fs(.13), fill=INK, anchor="mm")
        if name == "number76w": d.ellipse([P(.68, .44), P(.84, .6)], outline=RD, width=lw * 2)
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "petition76":                                      # pila di petizioni
        for j in range(6):
            y = .7 - j * .07
            d.rectangle([P(.2 + (j % 2) * .03, y), P(.78 + (j % 2) * .03, y + .1)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .26), "PETIZIONI", font=f(.08), fill=GD, anchor="mm")
        st = stamp_img("RESPINTA", size=int(S * .07), rot=-10); place(im, st, P(.52, .58), "mm")
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "files76":                                         # due fascicoli confrontati
        for j, (x, t) in enumerate([(.06, "SMITH 1877"), (.52, "BECK 1896")]):
            d.rectangle([P(x, .2), P(x + .42, .78)], fill=(196, 160, 104, 255), outline=INK, width=lw)
            d.text(P(x + .21, .28), t, font=f(.055), fill=INK, anchor="mm")
            for r in range(5): d.line([P(x + .05, .38 + r * .07), P(x + .37, .38 + r * .07)], fill=(90, 70, 50, 255), width=lw)
        d.text(P(.5, .5), "≠", font=f(.16), fill=RD, anchor="mm")
        lab = "I DUE FASCICOLI · RICOSTRUZIONE"
    elif name == "yacht76":                                         # l'invito sulla Costa Azzurra
        d.rectangle([P(.04, .62), P(.96, .84)], fill=(60, 110, 170, 255))
        d.polygon([P(.2, .62), P(.8, .62), P(.72, .72), P(.28, .72)], fill=PAP, outline=INK)
        d.line([P(.5, .2), P(.5, .62)], fill=INK, width=lw * 2)
        d.polygon([P(.52, .22), P(.52, .58), P(.76, .58)], fill=PAP, outline=INK)
        d.polygon([P(.48, .26), P(.48, .58), P(.3, .58)], fill=(230, 220, 200, 255), outline=INK)
        d.ellipse([P(.78, .14), P(.9, .26)], fill=GD)
        lab = "LA PROMESSA: UNA CROCIERA"
    elif name == "oldbailey76":                                     # tribunale centrale (schema generico)
        d.rectangle([P(.12, .46), P(.88, .84)], fill=(200, 194, 178, 255), outline=INK, width=lw)
        d.rectangle([P(.36, .34), P(.64, .46)], fill=(200, 194, 178, 255), outline=INK, width=lw)
        d.chord([P(.38, .16), P(.62, .5)], 180, 360, fill=(170, 164, 150, 255), outline=INK)
        d.line([P(.5, .06), P(.5, .17)], fill=GD, width=lw * 2)
        for j in range(6): d.rectangle([P(.16 + j * .12, .52), P(.2 + j * .12, .8)], fill=(230, 224, 210, 255), outline=INK)
        lab = "OLD BAILEY · SCHEMA"
    elif name == "hospital76":
        d.rectangle([P(.14, .3), P(.86, .84)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.rectangle([P(.42, .14), P(.58, .3)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.47, .17), P(.53, .27)], fill=RD); d.rectangle([P(.44, .2), P(.56, .24)], fill=RD)
        for r in range(2):
            for c in range(5): d.rectangle([P(.2 + c * .13, .4 + r * .18), P(.28 + c * .13, .5 + r * .18)], fill=(240, 220, 150, 255), outline=INK)
        lab = "L'OSPEDALE · SCHEMA"
    elif name == "appeal76":                                        # corte d'appello penale: tre giudici
        d.rectangle([P(.06, .5), P(.94, .74)], fill=(110, 70, 40, 255), outline=INK, width=lw)
        for x in (.26, .5, .74):
            d.ellipse([P(x - .07, .22), P(x + .07, .36)], fill=SKIN, outline=INK, width=lw)
            d.chord([P(x - .09, .2), P(x + .09, .4)], 160, 380, fill=PAP)
            d.rectangle([P(x - .1, .36), P(x + .1, .5)], fill=(150, 30, 40, 255), outline=INK)
        d.text(P(.5, .62), "APPELLO PENALE", font=f(.06), fill=GD, anchor="mm")
        lab = "1907 · SCHEMA"
    elif name == "pardon76":                                        # la grazia
        d.rectangle([P(.16, .1), P(.84, .82)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "FREE PARDON", font=fs(.07), fill=INK, anchor="mm")
        for j in range(5): d.line([P(.24, .32 + j * .07), P(.76, .32 + j * .07)], fill=GRY, width=lw)
        d.ellipse([P(.42, .64), P(.58, .8)], fill=RD, outline=INK, width=lw)
        lab = "29 LUGLIO 1904 · RICOSTRUZIONE"
    elif name == "memory76":                                        # la memoria dei testimoni
        d.ellipse([P(.18, .16), P(.82, .74)], fill=(60, 64, 78, 255), outline=GD, width=lw * 2)
        _gent(d, P, lw, .5, .3, .62)
        for j in range(5): d.line([P(.2 + j * .15, .2), P(.3 + j * .12, .72)], fill=(60, 64, 78, 160), width=lw * 3)
        lab = "IL RICORDO · SCHEMA"
    elif name == "grave76":                                         # tomba senza nome
        d.rectangle([P(.06, .7), P(.94, .84)], fill=(80, 110, 70, 255))
        d.rounded_rectangle([P(.34, .3), P(.66, .74)], radius=int(S * .12), fill=(150, 150, 150, 255), outline=INK, width=lw)
        lab = "UNA TOMBA SENZA NOME"
    elif name == "question76":
        d.ellipse([P(.18, .12), P(.82, .76)], fill=(40, 44, 54, 255), outline=GD, width=lw * 3)
        d.text(P(.5, .46), "?", font=f(.4), fill=GD, anchor="mm")
    elif name == "scar76":                                          # il ricordo di un dettaglio
        _gent(d, P, lw, .5, .28, 1.0, hat=False)
        d.ellipse([P(.38, .2), P(.62, .5)], outline=GD, width=lw * 2)
        lab = "UN DETTAGLIO · SAGOMA"
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c76[k] = out
    return out

_prev_icon_76 = fx.icon
def _icon_76(name, size, color=None):
    if isinstance(name, str):
        m = spic76(name, size)
        if m is not None: return m
    return _prev_icon_76(name, size, color)
fx.icon = _icon_76
for _m in (g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_76
    except Exception: pass

def cover_folder76(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 76, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 076", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL CASO\nADOLF BECK", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "LONDRA · 1895-1909", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
