# Elementi grafici del caso 074 (Gregor MacGregor e il paese inventato di Poyais, 1820-1845).
# Tutto disegnato da codice: oggetti, luoghi e persone sono SCHEMI stilizzati. Nessuna foto, nessuna riproduzione di documenti originali.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "073-urlo"))
sys.path.insert(0, os.path.join(HERE, "..", "042-cupido"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g73 import *
import g73, g72, g71, g70, g69, g68, fx, fi
from cup import follow_card

WPL.update({"Londra": (-0.13, 51.51), "Edimburgo": (-3.19, 55.95), "Leith": (-3.17, 55.98), "Glasgow": (-4.25, 55.86),
            "Black River": (-84.95, 15.95), "Belize": (-88.19, 17.50), "Caracas": (-66.90, 10.49), "Parigi": (2.35, 48.86),
            "Le Havre": (0.11, 49.49), "Amelia Island": (-81.45, 30.62), "Cartagena": (-75.51, 10.39), "Porto Bello": (-79.65, 9.55),
            "Barcellona (Ven.)": (-64.69, 10.13), "Maracay": (-67.59, 10.25), "Lisbona": (-9.14, 38.72), "Gibilterra": (-5.35, 36.14),
            "Capo Gracias a Dios": (-83.17, 15.0), "Giamaica": (-77.3, 18.1), "Nassau": (-77.35, 25.06)})

_c74 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
GRN = (46, 110, 60, 255); GRND = (28, 70, 40, 255); GRNL = (90, 150, 80, 255); SEA = (40, 80, 130, 255); SAND = (210, 190, 140, 255)
WOOD = (150, 110, 70, 255); BLUE = (40, 70, 140, 255)

def _palm(d, P, lw, x, y, h):
    d.line([P(x, y), P(x + .02, y - h)], fill=(110, 80, 50, 255), width=lw * 3)
    tx, ty = x + .02, y - h
    for a in (-150, -110, -70, -30, 10):
        r = math.radians(a); d.line([P(tx, ty), P(tx + .09 * math.cos(r), ty + .06 * math.sin(r) + .03)], fill=GRN, width=lw * 3)

def spic74(name, size):
    k = (name, size)
    if k in _c74: return _c74[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    ft = lambda r: font(TYPE, int(S * r))
    fs = lambda r: font(SERIF, int(S * r), 700)
    if name in ("jungle74", "jungle74_nl"):                               # la costa vera: giungla, palude, nessuna città
        d.rectangle([P(.04, .1), P(.96, .84)], fill=(60, 90, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.04, .68), P(.96, .84)], fill=(70, 90, 80, 255))
        for j in range(5): d.line([P(.06 + j * .18, .76), P(.16 + j * .18, .76)], fill=(120, 140, 130, 255), width=lw * 2)
        for j in range(14):
            x = .08 + (j * .37) % .84; y = .2 + ((j * .29) % .45)
            d.ellipse([P(x - .07, y - .05), P(x + .07, y + .07)], fill=[GRN, GRND, GRNL][j % 3])
        for x in (.18, .5, .8): _palm(d, P, lw, x, .7, .3)
        if name == "jungle74": d.text(P(.5, .94), "LA COSTA VERA · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "city74":                               # la capitale promessa: Saint Joseph, mai esistita
        d.rectangle([P(.04, .7), P(.96, .84)], fill=SEA)
        for j, (x, w_, h_) in enumerate([(.1, .14, .3), (.26, .12, .42), (.4, .2, .5), (.62, .12, .36), (.76, .16, .28)]):
            d.rectangle([P(x, .7 - h_), P(x + w_, .7)], fill=(236, 226, 200, 90), outline=GD, width=lw)
            for r in range(int(h_ / .1)):
                d.rectangle([P(x + .03, .7 - h_ + .04 + r * .09), P(x + .06, .7 - h_ + .08 + r * .09)], outline=GD, width=max(1, lw // 2))
        d.polygon([P(.44, .2), P(.5, .1), P(.56, .2)], outline=GD, fill=None)
        d.text(P(.5, .5), "?", font=f(.3), fill=RD, anchor="mm")
        d.text(P(.5, .94), "SAINT JOSEPH · LA CITTÀ PROMESSA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "guide74":                              # la guida del 1822 (ricostruzione)
        d.polygon([P(.2, .1), P(.78, .1), P(.8, .82), P(.22, .82)], fill=(110, 40, 36, 255), outline=INK)
        d.rectangle([P(.27, .17), P(.73, .74)], outline=GD, width=lw)
        d.text(P(.5, .27), "SKETCH", font=fs(.07), fill=GD, anchor="mm")
        d.text(P(.5, .36), "OF THE", font=fs(.04), fill=GD, anchor="mm")
        d.text(P(.5, .44), "MOSQUITO", font=fs(.065), fill=GD, anchor="mm")
        d.text(P(.5, .52), "SHORE", font=fs(.065), fill=GD, anchor="mm")
        d.text(P(.5, .62), "1822 · 355 pp.", font=ft(.04), fill=PAP, anchor="mm")
        d.text(P(.5, .93), "LA GUIDA · RICOSTRUZIONE", font=f(.055), fill=PAP, anchor="mm")
    elif name == "pnote74":                              # banconota di Poyais (ricostruzione stilizzata)
        d.rectangle([P(.06, .28), P(.94, .7)], fill=(225, 215, 185, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .32), P(.9, .66)], outline=BLUE, width=lw * 2)
        d.text(P(.5, .4), "BANK OF POYAIS", font=fs(.065), fill=BLUE, anchor="mm")
        d.ellipse([P(.13, .44), P(.29, .62)], outline=BLUE, width=lw * 2); d.text(P(.21, .53), "1", font=f(.08), fill=BLUE, anchor="mm")
        d.ellipse([P(.71, .44), P(.87, .62)], outline=BLUE, width=lw * 2); d.text(P(.79, .53), "1", font=f(.08), fill=BLUE, anchor="mm")
        d.text(P(.5, .53), "ONE DOLLAR", font=f(.055), fill=INK, anchor="mm")
        d.text(P(.5, .61), "valore reale: zero", font=ft(.035), fill=RD, anchor="mm")
        d.text(P(.5, .2), "RICOSTRUZIONE GRAFICA", font=f(.045), fill=PAP, anchor="mm")
        d.text(P(.5, .82), "IL DOLLARO DI POYAIS", font=f(.06), fill=PAP, anchor="mm")
    elif name == "bond74":                               # obbligazione del prestito (ricostruzione)
        d.rectangle([P(.12, .1), P(.88, .8)], fill=(232, 222, 196, 255), outline=INK, width=lw)
        d.rectangle([P(.16, .14), P(.84, .76)], outline=(120, 90, 50, 255), width=lw * 2)
        d.text(P(.5, .23), "POYAIS LOAN", font=fs(.07), fill=INK, anchor="mm")
        d.text(P(.5, .33), "1822", font=ft(.05), fill=INK, anchor="mm")
        d.text(P(.5, .47), "£100", font=fs(.13), fill=(120, 40, 30, 255), anchor="mm")
        for j in range(4): d.line([P(.24, .58 + j * .04), P(.76, .58 + j * .04)], fill=GRY, width=lw)
        d.ellipse([P(.62, .62), P(.78, .76)], fill=(170, 40, 40, 255))
        d.text(P(.5, .9), "OBBLIGAZIONE · RICOSTRUZIONE", font=f(.05), fill=PAP, anchor="mm")
    elif name == "land74":                               # certificato di terra (ricostruzione)
        d.rectangle([P(.1, .16), P(.9, .76)], fill=(236, 226, 200, 255), outline=INK, width=lw)
        d.text(P(.5, .25), "LAND CERTIFICATE", font=fs(.06), fill=INK, anchor="mm")
        d.text(P(.5, .35), "TERRITORY OF POYAIS", font=ft(.04), fill=INK, anchor="mm")
        d.rectangle([P(.2, .42), P(.5, .68)], fill=(120, 160, 110, 255), outline=INK, width=lw)
        for j in range(3): d.line([P(.2, .48 + j * .07), P(.5, .46 + j * .07)], fill=GRND, width=lw)
        d.text(P(.7, .5), "4 s.", font=fs(.09), fill=(120, 40, 30, 255), anchor="mm")
        d.text(P(.7, .6), "per acro", font=ft(.04), fill=INK, anchor="mm")
        d.text(P(.5, .88), "TERRA IN VENDITA · RICOSTRUZIONE", font=f(.05), fill=PAP, anchor="mm")
    elif name == "flag74":                               # bandiera inventata (schema, non quella storica)
        d.line([P(.2, .08), P(.2, .92)], fill=(150, 130, 100, 255), width=lw * 3)
        d.rectangle([P(.2, .12), P(.82, .5)], fill=(40, 110, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .12), P(.44, .3)], fill=PAP, outline=INK, width=lw)
        d.text(P(.32, .21), "?", font=f(.1), fill=RD, anchor="mm")
        d.text(P(.5, .96), "UNA BANDIERA INVENTATA · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "cazique74":                            # il «principe»: corona su un ritratto vuoto
        d.ellipse([P(.25, .2), P(.75, .82)], fill=(60, 50, 44, 255), outline=GD, width=lw * 3)
        d.ellipse([P(.4, .34), P(.6, .54)], fill=(150, 140, 130, 255))
        d.pieslice([P(.32, .5), P(.68, .9)], 180, 360, fill=(150, 140, 130, 255))
        d.polygon([P(.36, .26), P(.4, .14), P(.45, .22), P(.5, .1), P(.55, .22), P(.6, .14), P(.64, .26)], fill=GD, outline=INK)
        d.text(P(.5, .94), "IL «CAZIQUE» · SAGOMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "grant74":                              # la concessione del 1820 (ricostruzione)
        d.rectangle([P(.14, .1), P(.86, .78)], fill=(236, 226, 200, 255), outline=INK, width=lw)
        d.text(P(.5, .2), "CONCESSIONE · 1820", font=f(.06), fill=INK, anchor="mm")
        d.text(P(.5, .34), "8.000.000", font=fs(.1), fill=(120, 40, 30, 255), anchor="mm")
        d.text(P(.5, .44), "di acri", font=ft(.05), fill=INK, anchor="mm")
        for j in range(3): d.line([P(.24, .54 + j * .05), P(.76, .54 + j * .05)], fill=GRY, width=lw)
        d.ellipse([P(.64, .64), P(.8, .76)], fill=(170, 40, 40, 255))
        d.text(P(.5, .9), "RICOSTRUZIONE GRAFICA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "tent74":                               # il campo dei coloni sulla spiaggia
        d.rectangle([P(.04, .62), P(.96, .84)], fill=SAND)
        d.rectangle([P(.04, .82), P(.96, .9)], fill=SEA)
        for x in (.2, .45, .7):
            d.polygon([P(x - .1, .7), P(x, .5), P(x + .1, .7)], fill=(220, 210, 180, 255), outline=INK)
            d.line([P(x, .5), P(x, .7)], fill=INK, width=lw)
        _palm(d, P, lw, .88, .7, .4); _palm(d, P, lw, .08, .66, .3)
        for j in range(5): d.line([P(.1 + j * .18, .3), P(.14 + j * .18, .4)], fill=(150, 170, 200, 255), width=lw)
        d.text(P(.5, .97), "IL CAMPO · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "ballad74":                             # ballata di strada (foglio volante)
        d.rectangle([P(.2, .08), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "A NEW SONG", font=fs(.06), fill=INK, anchor="mm")
        d.text(P(.5, .25), "OF POYAIS", font=fs(.06), fill=INK, anchor="mm")
        for j in range(9): d.line([P(.28, .34 + j * .05), P(.72 - (j % 3) * .06, .34 + j * .05)], fill=GRY, width=lw)
        d.text(P(.5, .94), "LE BALLATE · RICOSTRUZIONE", font=f(.05), fill=PAP, anchor="mm")
    elif name == "legation74":                           # la legazione: una porta con targa
        d.rectangle([P(.12, .12), P(.88, .84)], fill=(170, 150, 130, 255), outline=INK, width=lw)
        d.rectangle([P(.38, .44), P(.62, .84)], fill=(60, 40, 30, 255), outline=INK, width=lw)
        d.rectangle([P(.28, .26), P(.72, .38)], fill=GD, outline=INK, width=lw)
        d.text(P(.5, .32), "LEGATION OF POYAIS", font=f(.04), fill=INK, anchor="mm")
        for x in (.18, .7): d.rectangle([P(x, .46), P(x + .12, .66)], fill=(150, 190, 210, 255), outline=INK, width=lw)
        d.text(P(.5, .94), "LONDRA · LA «LEGAZIONE» · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "states74":                             # nuovi Stati: bandiere generiche (non reali)
        for j, (c1, c2) in enumerate([((150, 40, 40, 255), GD), ((40, 70, 140, 255), PAP), ((40, 110, 70, 255), GD)]):
            x = .14 + j * .27
            d.line([P(x, .2), P(x, .82)], fill=(150, 130, 100, 255), width=lw * 2)
            d.rectangle([P(x, .22), P(x + .2, .44)], fill=c1, outline=INK, width=lw)
            d.text(P(x + .1, .33), "★", font=font(SERIF, int(S * .08), 700), fill=c2, anchor="mm") if False else d.regular_polygon((x * S + .1 * S, .33 * S, .05 * S), 5, fill=c2)
        d.text(P(.5, .94), "BANDIERE GENERICHE · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS)
    _c74[k] = out
    return out

_prev_icon_74 = fx.icon
def _icon_74(name, size, color=None):
    if isinstance(name, str):
        m = spic74(name, size)
        if m is not None: return m
    return _prev_icon_74(name, size, color)
fx.icon = _icon_74
for _m in (g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_74
    except Exception: pass

def cover_folder74(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 74, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 074", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL PAESE\nINVENTATO", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "POYAIS · 1820-1845", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
