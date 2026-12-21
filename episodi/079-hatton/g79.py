# Elementi grafici del caso 079 (il furto al caveau di Hatton Garden, Londra, Pasqua 2015).
# Tutto disegnato da codice: luoghi, oggetti e persone sono SCHEMI e SAGOME stilizzate. Nessuna foto reale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "078-gardner"))
from g78 import *
import g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Londra": (-0.13, 51.51), "Hatton Garden": (-0.108, 51.52), "Twickenham": (-0.33, 51.45), "Enfield": (-0.08, 51.65),
            "Islington": (-0.10, 51.54), "Dartford": (0.22, 51.44), "Woolwich": (0.07, 51.49), "Heathrow": (-0.45, 51.47),
            "Cambridge": (0.12, 52.2), "Londra Bridge": (-0.086, 51.505), "Edmonton": (-0.06, 51.61), "Spagna": (-3.7, 40.4), "Johannesburg": (28.05, -26.2)})

_c79 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
STEEL = (150, 156, 166, 255); STEEL2 = (96, 102, 112, 255); CONC = (128, 124, 116, 255); SKIN = (214, 178, 150, 255)
NAVY = (36, 44, 78, 255); WHT = (238, 234, 226, 255); GRN = (60, 110, 70, 255); GINGER = (200, 110, 40, 255)

def _fig(d, P, lw, x, y, s, body=NAVY, cap=None, hair=None):
    d.rectangle([P(x - .09 * s, y + .2 * s), P(x + .09 * s, y + .62 * s)], fill=body, outline=INK)
    d.ellipse([P(x - .065 * s, y + .02 * s), P(x + .065 * s, y + .18 * s)], fill=SKIN, outline=INK, width=lw)
    if cap:
        d.rectangle([P(x - .07 * s, y + .0 * s), P(x + .07 * s, y + .06 * s)], fill=cap, outline=INK)
        d.rectangle([P(x, y + .045 * s), P(x + .11 * s, y + .07 * s)], fill=cap)
    if hair:
        d.ellipse([P(x - .08 * s, y - .0 * s), P(x + .08 * s, y + .09 * s)], fill=hair)
        d.rectangle([P(x - .08 * s, y + .05 * s), P(x - .05 * s, y + .16 * s)], fill=hair); d.rectangle([P(x + .05 * s, y + .05 * s), P(x + .08 * s, y + .16 * s)], fill=hair)

def _boxes(d, P, lw, x0, y0, x1, y1, nx, ny, open_=0):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=STEEL2, outline=INK, width=lw)
    w = (x1 - x0) / nx; h = (y1 - y0) / ny; k = 0
    for j in range(ny):
        for i in range(nx):
            a = (x0 + i * w + .006, y0 + j * h + .006, x0 + (i + 1) * w - .006, y0 + (j + 1) * h - .006)
            op = k < open_ and (k * 7) % 3 != 1
            d.rectangle([P(a[0], a[1]), P(a[2], a[3])], fill=(30, 30, 34, 255) if op else STEEL, outline=INK)
            if not op: d.ellipse([P((a[0] + a[2]) / 2 - .008, (a[1] + a[3]) / 2 - .008), P((a[0] + a[2]) / 2 + .008, (a[1] + a[3]) / 2 + .008)], fill=INK)
            k += 1

def spic79(name, size):
    k = (name, size)
    if k in _c79: return _c79[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name == "boxes79":            # parete di cassette di sicurezza
        _boxes(d, P, lw, .08, .1, .92, .82, 7, 6); lab = "CASSETTE DI SICUREZZA"
    elif name == "boxes79_open":
        _boxes(d, P, lw, .08, .1, .92, .82, 7, 6, open_=42); lab = "CASSETTE SVUOTATE"
    elif name == "vault79":          # porta blindata del caveau
        d.rectangle([P(.1, .08), P(.9, .84)], fill=CONC, outline=INK, width=lw)
        d.ellipse([P(.2, .14), P(.8, .78)], fill=STEEL, outline=INK, width=lw * 2)
        d.ellipse([P(.32, .26), P(.68, .66)], fill=STEEL2, outline=INK, width=lw)
        for a in range(0, 360, 60):
            r = math.radians(a); d.line([P(.5, .46), P(.5 + .16 * math.cos(r), .46 + .16 * math.sin(r))], fill=INK, width=lw * 2)
        d.ellipse([P(.46, .42), P(.54, .5)], fill=GD, outline=INK); lab = "IL CAVEAU · SCHEMA"
    elif name == "lift79":           # vano ascensore
        d.rectangle([P(.3, .04), P(.7, .86)], fill=(40, 42, 48, 255), outline=INK, width=lw)
        for y in (.2, .42, .64): d.line([P(.3, y), P(.7, y)], fill=GRY, width=lw)
        d.rectangle([P(.36, .06), P(.64, .19)], fill=STEEL, outline=INK, width=lw)
        d.line([P(.4, .19), P(.4, .84)], fill=GD, width=lw); d.line([P(.6, .19), P(.6, .84)], fill=GD, width=lw)
        _fig(d, P, lw, .5, .5, .45, body=(80, 80, 90, 255))
        lab = "IL VANO DELL'ASCENSORE"
    elif name == "drill79":          # carotatrice (sagoma generica)
        d.rectangle([P(.1, .7), P(.6, .78)], fill=STEEL2, outline=INK, width=lw)
        d.rectangle([P(.15, .14), P(.22, .72)], fill=STEEL2, outline=INK, width=lw)
        d.rectangle([P(.2, .3), P(.5, .5)], fill=RD, outline=INK, width=lw)
        d.rectangle([P(.5, .35), P(.86, .45)], fill=STEEL, outline=INK, width=lw)
        for x in (.6, .68, .76): d.line([P(x, .35), P(x, .45)], fill=INK, width=lw)
        lab = "CAROTATRICE · SAGOMA"
    elif name == "hole79":           # muro con tre fori sovrapposti
        d.rectangle([P(.06, .08), P(.94, .84)], fill=CONC, outline=INK, width=lw)
        for yy in range(0, 8): d.line([P(.06, .08 + yy * .1), P(.94, .08 + yy * .1)], fill=(110, 106, 100, 255), width=lw)
        for cx in (.4, .5, .6): d.ellipse([P(cx - .1, .28), P(cx + .1, .62)], fill=(14, 14, 16, 255), outline=INK, width=lw)
        lab = "3 FORI NEL MURO · SCHEMA"
    elif name == "cabinet79":        # armadio imbullonato
        d.rectangle([P(.06, .06), P(.94, .1)], fill=INK); d.rectangle([P(.06, .8), P(.94, .84)], fill=INK)
        _boxes(d, P, lw, .2, .1, .8, .8, 3, 6)
        for x in (.24, .76):
            for y in (.08, .82): d.ellipse([P(x - .02, y - .02), P(x + .02, y + .02)], fill=GD, outline=INK)
        lab = "ARMADIO IMBULLONATO"
    elif name == "pump79":           # pompa idraulica
        d.rectangle([P(.12, .5), P(.42, .78)], fill=RD, outline=INK, width=lw)
        d.rectangle([P(.18, .42), P(.36, .5)], fill=STEEL2, outline=INK)
        d.line([P(.42, .6), P(.6, .6)], fill=INK, width=lw * 3)
        d.rectangle([P(.6, .52), P(.9, .68)], fill=STEEL, outline=INK, width=lw)
        lab = "POMPA IDRAULICA · SAGOMA"
    elif name == "pump79_bad":
        out = spic79("pump79", size).copy(); dd = ImageDraw.Draw(out); s = size
        dd.line([(s * .1, s * .3), (s * .9, s * .8)], fill=RD, width=max(4, s // 30)); dd.line([(s * .9, s * .3), (s * .1, s * .8)], fill=RD, width=max(4, s // 30))
        _c79[k] = out; return out
    elif name == "bin79":            # bidone con ruote
        d.rectangle([P(.28, .2), P(.72, .74)], fill=GRN, outline=INK, width=lw)
        d.rectangle([P(.24, .14), P(.76, .22)], fill=(40, 80, 50, 255), outline=INK, width=lw)
        for x in (.32, .68): d.ellipse([P(x - .06, .72), P(x + .06, .84)], fill=INK)
        lab = "BIDONI CON LE RUOTE"
    elif name == "van79":            # furgone bianco
        d.rectangle([P(.06, .34), P(.68, .7)], fill=WHT, outline=INK, width=lw)
        d.polygon([P(.68, .42), P(.84, .46), P(.92, .58), P(.92, .7), P(.68, .7)], fill=WHT, outline=INK)
        d.polygon([P(.72, .46), P(.83, .49), P(.88, .58), P(.72, .58)], fill=(120, 160, 190, 255))
        for x in (.22, .76): d.ellipse([P(x - .07, .64), P(x + .07, .78)], fill=INK)
        lab = "FURGONE BIANCO"
    elif name == "car79":            # berlina chiara
        d.polygon([P(.08, .62), P(.12, .5), P(.3, .46), P(.42, .34), P(.66, .34), P(.78, .46), P(.92, .5), P(.94, .62)], fill=WHT, outline=INK)
        d.polygon([P(.44, .38), P(.64, .38), P(.72, .46), P(.38, .46)], fill=(120, 160, 190, 255))
        for x in (.26, .76): d.ellipse([P(x - .07, .56), P(x + .07, .7)], fill=INK)
        lab = "L'AUTO DI COLLINS"
    elif name == "pub79":            # facciata di pub
        d.rectangle([P(.12, .24), P(.88, .82)], fill=(40, 70, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .16), P(.88, .26)], fill=INK); d.text(P(.5, .21), "THE CASTLE", font=f(.06), fill=GD, anchor="mm")
        d.rectangle([P(.2, .36), P(.44, .6)], fill=(230, 200, 120, 255), outline=INK, width=lw)
        d.rectangle([P(.56, .4), P(.76, .82)], fill=(90, 50, 30, 255), outline=INK, width=lw)
        lab = "IL PUB · SCHEMA"
    elif name == "bug79":            # microspia
        d.rectangle([P(.3, .4), P(.7, .62)], fill=INK, outline=GRY, width=lw)
        d.line([P(.62, .4), P(.74, .14)], fill=GRY, width=lw * 2)
        for r in (.12, .2, .28): d.arc([P(.74 - r, .14 - r), P(.74 + r, .14 + r)], 200, 340, fill=RD, width=lw)
        d.ellipse([P(.36, .46), P(.42, .52)], fill=RD)
        lab = "MICROSPIA · SCHEMA"
    elif name == "gem79":            # diamanti e gioielli
        for (cx, cy, r) in [(.35, .5, .16), (.62, .42, .12), (.62, .66, .1)]:
            d.polygon([P(cx - r, cy - r * .3), P(cx - r * .5, cy - r * .8), P(cx + r * .5, cy - r * .8), P(cx + r, cy - r * .3), P(cx, cy + r)], fill=(180, 220, 240, 255), outline=INK)
            d.line([P(cx - r, cy - r * .3), P(cx + r, cy - r * .3)], fill=INK, width=lw)
        d.arc([P(.12, .6), P(.5, .9)], 180, 360, fill=GD, width=lw * 2)
        lab = "GIOIELLI E PIETRE"
    elif name == "gold79":           # lingotti
        for (x, y) in [(.2, .56), (.48, .56), (.34, .4)]:
            d.polygon([P(x, y + .14), P(x + .06, y), P(x + .26, y), P(x + .32, y + .14)], fill=GD, outline=INK)
        lab = "ORO"
    elif name == "pass79":           # tessera dei trasporti per anziani
        d.rounded_rectangle([P(.12, .28), P(.88, .72)], radius=int(S * .04), fill=(70, 110, 190, 255), outline=INK, width=lw)
        d.text(P(.5, .4), "TESSERA BUS", font=f(.07), fill=WHT, anchor="mm")
        d.text(P(.5, .55), "OVER 60 · GRATIS", font=f(.06, 400), fill=WHT, anchor="mm")
        lab = "TESSERA GRATUITA · SCHEMA"
    elif name == "basil79":          # sagoma con parrucca rossa
        _fig(d, P, lw, .5, .14, 1.05, body=(60, 64, 72, 255), cap=(40, 40, 40, 255), hair=GINGER)
        d.text(P(.5, .06), "?", font=f(.12), fill=GD, anchor="mm")
        lab = "«BASIL» · SAGOMA"
    elif name == "gang79":           # sei sagome di anziani
        xs = [.14, .3, .46, .62, .78]
        for j, x in enumerate(xs): _fig(d, P, lw, x, .22, .62, body=[NAVY, (70, 70, 80, 255), (90, 60, 50, 255), (50, 80, 60, 255), (80, 80, 90, 255)][j], hair=(200, 200, 200, 255))
        lab = "LA BANDA · SAGOME"
    elif name == "hg79":             # facciata dell'edificio
        d.rectangle([P(.2, .1), P(.8, .84)], fill=(150, 120, 90, 255), outline=INK, width=lw)
        for y in (.18, .34, .5):
            for x in (.28, .44, .6): d.rectangle([P(x, y), P(x + .1, y + .1)], fill=(60, 70, 90, 255), outline=INK)
        d.rectangle([P(.42, .66), P(.58, .84)], fill=(50, 40, 30, 255), outline=INK)
        d.text(P(.5, .62), "88-90", font=f(.05), fill=PAP, anchor="mm")
        lab = "HATTON GARDEN · SCHEMA"
    elif name == "alarm79":
        d.ellipse([P(.24, .2), P(.76, .72)], fill=RD, outline=INK, width=lw * 2)
        d.ellipse([P(.42, .38), P(.58, .54)], fill=INK)
        for r in (.32, .4): d.arc([P(.5 - r, .46 - r), P(.5 + r, .46 + r)], 300, 60, fill=GD, width=lw)
        lab = "ALLARME"
    elif name == "bags79":           # borsoni sportivi
        for x in (.14, .4, .62):
            d.rounded_rectangle([P(x, .44), P(x + .24, .7)], radius=int(S * .03), fill=(40, 50, 90, 255), outline=INK, width=lw)
            d.arc([P(x + .05, .34), P(x + .19, .5)], 180, 360, fill=INK, width=lw * 2)
        lab = "TRE BORSONI"
    elif name == "court79":          # tribunale
        d.polygon([P(.1, .3), P(.5, .1), P(.9, .3)], fill=PAP, outline=INK)
        for x in (.18, .34, .5, .66, .78): d.rectangle([P(x, .32), P(x + .05, .74)], fill=PAP, outline=INK)
        d.rectangle([P(.08, .74), P(.92, .82)], fill=PAP, outline=INK)
        lab = "WOOLWICH CROWN COURT"
    elif name == "film79":           # ciak
        d.rectangle([P(.14, .36), P(.86, .8)], fill=INK)
        d.polygon([P(.14, .24), P(.86, .14), P(.88, .28), P(.16, .38)], fill=WHT, outline=INK)
        for j in range(5): d.line([P(.2 + j * .14, .23 - j * .02), P(.26 + j * .14, .34 - j * .02)], fill=INK, width=lw * 2)
        lab = "FILM E SERIE"
    elif name == "calc79":           # cifra non ritrovata
        d.ellipse([P(.15, .12), P(.85, .82)], fill=(60, 64, 72, 255), outline=INK)
        d.pieslice([P(.15, .12), P(.85, .82)], -90, 30, fill=GD, outline=INK)
        lab = "RITROVATO: CIRCA 1/3"
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c79[k] = out
    return out

_prev_icon_79 = fx.icon
def _icon_79(name, size, color=None):
    if isinstance(name, str):
        m = spic79(name, size)
        if m is not None: return m
    return _prev_icon_79(name, size, color)
fx.icon = _icon_79
for _m in (g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_79
    except Exception: pass

def cover_folder79(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 79, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 079", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL CAVEAU DI\nPASQUA", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "LONDRA · APRILE 2015", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

# ---------------- SCENOGRAFIA PRINCIPALE: la sezione dell'edificio che si riempie (schema semplificato, non in scala)
STEPS = [  # (zone evidenziate, cassette aperte finora, titolo)
    ([], 0, "L'EDIFICIO · SEZIONE SCHEMATICA"),
    (["fire"], 0, "GIOVEDÌ 2 APRILE · L'USCITA DI SICUREZZA"),
    (["fire", "lift"], 0, "IL VANO DELL'ASCENSORE"),
    (["lift", "base"], 0, "IL SEMINTERRATO"),
    (["wall"], 0, "IL MURO DEL CAVEAU · 3 FORI"),
    (["wall", "cab"], 0, "L'ARMADIO NON SI MUOVE"),
    (["fire"], 0, "VENERDÌ MATTINA · VIA"),
    (["fire", "lift", "base"], 0, "SABATO 4 APRILE · IL RITORNO"),
    (["cab", "vault"], 73, "DENTRO IL CAVEAU · 73 CASSETTE"),
    (["fire"], 73, "DOMENICA 5 APRILE · L'USCITA"),
    (["vault"], 73, "MARTEDÌ 7 APRILE · LA SCOPERTA"),
]
_sec = {}
def section_img(n):
    if n in _sec: return _sec[n]
    hl, opened, tit = STEPS[n]
    W_, H_ = 1500, 860
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    f = font(OSW, 28, 700); fs = font(COURR, 22)
    d.text((60, 50), "88-90 HATTON GARDEN · SEZIONE SEMPLIFICATA", font=font(OSW, 32, 700), fill=GD, anchor="lm")
    on = lambda z: (150, 60, 50, 255) if z in hl else (52, 58, 66, 255)
    ol = lambda z: (220, 200, 160, 255) if z in hl else (140, 140, 140, 255)
    # piani
    for j, lab in enumerate(["2° PIANO", "1° PIANO", "PIANO TERRA"]):
        y = 110 + j * 150
        d.rectangle([60, y, 900, y + 140], fill=(52, 58, 66, 255), outline=(140, 140, 140, 255), width=2)
        d.text((76, y + 10), lab, font=fs, fill=(200, 190, 170, 255))
    d.line([(40, 560), (1180, 560)], fill=(120, 160, 100, 255), width=4); d.text((1000, 548), "STRADA", font=fs, fill=(150, 190, 130, 255), anchor="ls")
    # seminterrato
    d.rectangle([60, 580, 900, 800], fill=on("base"), outline=ol("base"), width=3)
    d.text((76, 590), "SEMINTERRATO", font=fs, fill=(200, 190, 170, 255))
    # vano ascensore
    d.rectangle([700, 110, 790, 800], fill=on("lift"), outline=ol("lift"), width=3)
    d.multiline_text((745, 330), "V\nA\nN\nO", font=f, fill=WHITE + (255,), anchor="mm", align="center")
    d.rectangle([706, 120, 784, 200], fill=(150, 156, 166, 255), outline=INK, width=2)
    # uscita di sicurezza
    d.rectangle([40, 420, 160, 550], fill=on("fire"), outline=ol("fire"), width=3)
    d.multiline_text((100, 485), "USCITA DI\nSICUREZZA", font=font(OSW, 20, 700), fill=WHITE + (255,), anchor="mm", align="center")
    # muro e caveau
    d.rectangle([900, 580, 950, 800], fill=(150, 140, 120, 255) if "wall" not in hl else (200, 90, 60, 255), outline=ol("wall"), width=3)
    if n >= 4:
        for cy in (650, 690, 730): d.ellipse([905, cy - 22, 945, cy + 22], fill=(14, 14, 16, 255))
    d.rectangle([950, 580, 1300, 800], fill=on("vault"), outline=ol("vault"), width=3)
    d.text((1125, 600), "CAVEAU", font=f, fill=WHITE + (255,), anchor="mt")
    cab = (960, 640, 1010, 790)
    d.rectangle(cab, fill=on("cab"), outline=ol("cab"), width=3)
    d.text((1150, 700), "996 CASSETTE", font=font(OSW, 24, 700), fill=(200, 190, 170, 255), anchor="mm")
    # contatore cassette
    d.text((1390, 120), "CASSETTE\nAPERTE", font=font(OSW, 26, 700), fill=GD, anchor="ma", align="center")
    for j in range(10):
        y = 210 + j * 52; c = (200, 50, 40, 255) if opened >= (j + 1) * 7.3 else (70, 74, 80, 255)
        d.rectangle([1360, y, 1420, y + 42], fill=c, outline=(200, 190, 170, 255), width=2)
    d.text((1390, 760), f"{opened}/73", font=font(OSW, 34, 700), fill=GD, anchor="mm")
    d.text((640, 830), tit, font=font(OSW, 30, 700), fill=WHITE + (255,), anchor="mm")
    d.text((W_ - 20, H_ - 14), "schema · non in scala · posizioni indicative", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    _sec[n] = im
    return im
