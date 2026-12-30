# Elementi grafici del caso 097 (il "robo del siglo" al Banco Río di Acassuso, San Isidro, 13/1/2006).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessun logo reale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "096-whitney"))
from g96 import *
import g96, fx, fi
from g96 import _man

WPL.update({"Buenos Aires": (-58.38, -34.6), "Acassuso": (-58.50, -34.475), "San Isidro": (-58.53, -34.47), "Montevideo": (-56.16, -34.9),
            "San José de Mayo": (-56.71, -34.34), "Aeroparque": (-58.42, -34.56), "Río de la Plata": (-57.9, -34.8), "Paraguay": (-57.6, -25.3),
            "Ramallo": (-60.0, -33.49), "La Plata": (-57.95, -34.92), "Uruguay": (-56.0, -32.8)})

_c97 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
WHT = (240, 238, 232, 255); ORG = (236, 130, 40, 255); BLU = (60, 110, 190, 255); WATER = (70, 110, 140, 255); WOOD = (150, 104, 62, 255)
EARTH = (96, 74, 54, 255); STONE = (190, 184, 170, 255); DARK = (34, 36, 42, 255); YEL = (240, 200, 60, 255); SKIN = (214, 178, 150, 255)


def spic97(name, size):
    k = (name, size)
    if k in _c97: return _c97[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name == "pizza97":
        d.rectangle([P(.12, .3), P(.88, .82)], fill=(210, 180, 130, 255), outline=INK, width=lw)
        d.ellipse([P(.18, .2), P(.82, .74)], fill=(230, 170, 70, 255), outline=INK, width=lw)
        d.ellipse([P(.23, .25), P(.77, .69)], fill=(244, 222, 150, 255))
        for (x, y) in [(.36, .38), (.6, .36), (.46, .56), (.66, .55), (.34, .58)]:
            d.ellipse([P(x - .035, y - .035), P(x + .035, y + .035)], fill=(200, 70, 50, 255))
        for a_ in range(0, 360, 60):
            r = .27; d.line([P(.5, .47), P(.5 + r * math.cos(math.radians(a_)), .47 + r * math.sin(math.radians(a_)))], fill=(200, 150, 70, 255), width=lw)
        lab = "LE PIZZE · SCHEMA"
    elif name in ("toy97", "toy97_x"):
        # pistola giocattolo stilizzata, arancione, con tappo rosso: oggetto finto
        d.polygon([P(.18, .38), P(.78, .38), P(.82, .46), P(.78, .5), P(.46, .5), P(.4, .74), P(.28, .74), P(.32, .5), P(.18, .5)], fill=ORG, outline=INK)
        d.rectangle([P(.78, .4), P(.86, .48)], fill=RD, outline=INK, width=lw)
        d.text(P(.5, .44), "TOY", font=f(.07), fill=INK, anchor="mm")
        d.rounded_rectangle([P(.22, .8), P(.78, .9)], radius=int(S * .02), fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .85), "GIOCATTOLO", font=f(.06), fill=INK, anchor="mm")
        if name.endswith("_x"):
            d.text(P(.5, .2), "VERE O FINTE?", font=f(.08), fill=RD, anchor="mm")
        lab = "OGGETTO FINTO · SCHEMA"
    elif name == "note97":
        d.polygon([P(.14, .14), P(.86, .1), P(.88, .82), P(.12, .86)], fill=(246, 240, 222, 255), outline=INK)
        for j in range(7):
            y = .24 + j * .085; d.line([P(.18, y), P(.84, y - .01)], fill=(170, 190, 220, 255), width=lw)
        fh = font(SERIF, int(S * .062))
        for j, t in enumerate(["En barrio de", "ricachones,", "sin armas", "ni rencores,", "es sólo plata", "y no amores"]):
            d.text(P(.5, .23 + j * .095), t, font=fh, fill=(30, 40, 90, 255), anchor="mm")
        lab = "IL BIGLIETTO · RICOSTRUZIONE"
    elif name == "dam97":
        d.rectangle([P(.05, .55), P(.95, .9)], fill=WATER, outline=INK, width=lw)
        d.rectangle([P(.05, .38), P(.5, .9)], fill=(90, 130, 160, 255))
        for j in range(5):
            x = .46 + j * .022; d.rectangle([P(x, .3), P(x + .02, .9)], fill=WOOD, outline=INK, width=lw)
        d.line([P(.05, .38), P(.46, .38)], fill=WHT, width=lw * 2)
        d.line([P(.58, .55), P(.95, .55)], fill=WHT, width=lw * 2)
        d.text(P(.26, .25), "PIÙ ACQUA", font=f(.065), fill=PAP, anchor="mm")
        lab = "LA DIGA DI LEGNO · SCHEMA"
    elif name == "boat97":
        d.rectangle([P(.02, .62), P(.98, .9)], fill=WATER)
        d.rounded_rectangle([P(.14, .48), P(.86, .66)], radius=int(S * .09), fill=(60, 60, 64, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.2, .44), P(.8, .56)], radius=int(S * .06), fill=(90, 90, 96, 255), outline=INK, width=lw)
        d.rectangle([P(.84, .4), P(.9, .64)], fill=DARK, outline=INK, width=lw)
        for x in (.34, .5, .64):
            d.rectangle([P(x - .05, .34), P(x + .05, .46)], fill=(120, 96, 70, 255), outline=INK, width=lw)
        lab = "UN GOMMONE · SCHEMA"
    elif name == "cake97":
        d.rectangle([P(.2, .48), P(.8, .82)], fill=(236, 200, 210, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .48), P(.8, .56)], fill=WHT, outline=INK, width=lw)
        for x in (.32, .44, .56, .68):
            d.rectangle([P(x - .012, .34), P(x + .012, .48)], fill=BLU)
            d.ellipse([P(x - .02, .28), P(x + .02, .35)], fill=YEL)
        lab = "«FELIZ CUMPLEAÑOS»"
    elif name == "nextel97":
        d.rounded_rectangle([P(.36, .12), P(.64, .86)], radius=int(S * .04), fill=DARK, outline=INK, width=lw)
        d.rectangle([P(.56, .02), P(.6, .14)], fill=DARK, outline=INK)
        d.rectangle([P(.4, .2), P(.6, .4)], fill=(150, 190, 150, 255), outline=INK, width=lw)
        for r in range(3):
            for c in range(3):
                d.rectangle([P(.41 + c * .065, .48 + r * .1), P(.46 + c * .065, .54 + r * .1)], fill=GRY)
        for j in range(3):
            d.arc([P(.66 + j * .04 - .1, .2 - .1), P(.66 + j * .04 + .1, .2 + .1)], -50, 50, fill=GD, width=lw * 2)
        lab = "IL TELEFONO · SCHEMA"
    elif name == "manhole97":
        d.ellipse([P(.15, .3), P(.85, .8)], fill=(80, 80, 86, 255), outline=INK, width=lw * 2)
        for j in range(5):
            d.line([P(.22, .4 + j * .08), P(.78, .4 + j * .08)], fill=(60, 60, 66, 255), width=lw * 2)
        d.text(P(.5, .18), "14 ISOLATI PIÙ IN LÀ", font=f(.06), fill=PAP, anchor="mm")
        lab = "IL TOMBINO · SCHEMA"
    elif name == "wife97":
        d.polygon([P(.36, .98), P(.38, .44), P(.62, .44), P(.64, .98)], fill=(120, 60, 90, 255), outline=INK)
        d.ellipse([P(.41, .18), P(.59, .42)], fill=SKIN, outline=INK, width=lw)
        d.chord([P(.38, .12), P(.62, .46)], 180, 360, fill=(70, 46, 34, 255), outline=INK)
        d.rectangle([P(.38, .28), P(.42, .5)], fill=(70, 46, 34, 255)); d.rectangle([P(.58, .28), P(.62, .5)], fill=(70, 46, 34, 255))
        d.text(P(.78, .2), "?", font=f(.3), fill=RD, anchor="mm")
        lab = "UNA DONNA · SAGOMA"
    elif name == "uru97":
        _man(d, P, lw, .5, .04, .92, coat=(110, 110, 118, 255), hair=(150, 150, 150, 255), tie=(40, 60, 120, 255))
        lab = "IL NEGOZIATORE DELLA BANDA · SAGOMA"
    elif name == "art97":
        _man(d, P, lw, .5, .04, .92, coat=(70, 90, 70, 255), hair=(40, 34, 30, 255), tie=(200, 160, 40, 255))
        d.rectangle([P(.74, .5), P(.9, .62)], fill=WHT, outline=INK, width=lw)
        for j, c in enumerate([(200, 50, 40, 255), (60, 110, 190, 255), (230, 190, 60, 255)]):
            d.ellipse([P(.76 + j * .045, .53), P(.8 + j * .045, .57)], fill=c)
        lab = "L'IDEATORE · SAGOMA"
    elif name == "eng97":
        _man(d, P, lw, .5, .04, .92, coat=(60, 80, 110, 255), hair=(80, 60, 40, 255), tie=(90, 90, 90, 255))
        d.line([P(.7, .6), P(.86, .44)], fill=GRY, width=lw * 3); d.ellipse([P(.83, .4), P(.9, .47)], outline=GRY, width=lw * 2)
        lab = "«L'INGEGNERE» · SAGOMA"
    elif name == "beto97":
        _man(d, P, lw, .5, .04, .92, coat=(240, 240, 236, 255), hair=(40, 34, 30, 255), tie=(150, 150, 150, 255))
        lab = "IL CAMICE · SAGOMA"
    elif name == "driver97":
        _man(d, P, lw, .5, .04, .92, coat=(90, 70, 50, 255), hair=(30, 26, 22, 255), tie=(120, 40, 40, 255))
        lab = "L'AUTISTA · SAGOMA"
    elif name == "nego97":
        _man(d, P, lw, .5, .04, .92, coat=(30, 40, 70, 255), hair=(60, 50, 44, 255), tie=(30, 40, 70, 255))
        d.text(P(.5, .7), "POLIZIA", font=f(.05), fill=WHT, anchor="mm")
        lab = "IL NEGOZIATORE DELLA POLIZIA · SAGOMA"
    elif name == "vault97":
        d.rectangle([P(.06, .1), P(.94, .88)], fill=(150, 150, 156, 255), outline=INK, width=lw)
        for r in range(6):
            for c in range(7):
                x0, y0 = .1 + c * .12, .14 + r * .12
                open_ = (r * 7 + c) % 3 != 1
                d.rectangle([P(x0, y0), P(x0 + .1, y0 + .1)], fill=((40, 40, 44, 255) if open_ else (190, 190, 196, 255)), outline=INK, width=lw)
                if not open_: d.ellipse([P(x0 + .04, y0 + .04), P(x0 + .06, y0 + .06)], fill=INK)
        lab = "CASSETTE APERTE · SCHEMA"
    elif name == "tv97":
        d.rectangle([P(.14, .24), P(.86, .8)], fill=(110, 80, 56, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .3), P(.66, .74)], fill=(80, 110, 130, 255), outline=INK, width=lw)
        for y in (.4, .56):
            d.ellipse([P(.72, y), P(.8, y + .08)], fill=GD, outline=INK)
        d.line([P(.4, .24), P(.3, .1)], fill=INK, width=lw * 2); d.line([P(.5, .24), P(.62, .1)], fill=INK, width=lw * 2)
        d.ellipse([P(.38, .4), P(.48, .5)], fill=SKIN); d.rectangle([P(.36, .5), P(.5, .74)], fill=DARK)
        lab = "LE TELEVISIONI · SCHEMA"
    elif name == "strip97":
        d.rectangle([P(.12, .3), P(.88, .7)], fill=DARK, outline=INK, width=lw)
        for j in range(6):
            d.rectangle([P(.15 + j * .125, .33), P(.22 + j * .125, .37)], fill=PAP); d.rectangle([P(.15 + j * .125, .63), P(.22 + j * .125, .67)], fill=PAP)
        for j in range(3):
            d.rectangle([P(.17 + j * .24, .41), P(.35 + j * .24, .59)], fill=(80, 100, 130, 255), outline=INK)
        lab = "CINEMA E VIDEO · SCHEMA"
    elif name == "film97":
        d.rectangle([P(.12, .22), P(.88, .78)], fill=DARK, outline=INK, width=lw)
        for j in range(6):
            d.rectangle([P(.15 + j * .125, .25), P(.22 + j * .125, .3)], fill=PAP); d.rectangle([P(.15 + j * .125, .7), P(.22 + j * .125, .75)], fill=PAP)
        d.rectangle([P(.18, .34), P(.82, .66)], fill=(80, 100, 130, 255))
        d.text(P(.5, .5), "2 MILIONI", font=f(.1), fill=WHT, anchor="mm")
        lab = "SPETTATORI AL CINEMA"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c97[k] = out
    return out


def plan97_img(n, W_=1400, H_=640):
    """SCENOGRAFIA PRINCIPALE: sezione semplificata della filiale, del condotto sotto la strada e dell'uscita.
    n: 0 strada e banca · 1 + cassette · 2 + condotto · 3 + passaggio · 4 + assedio · 5 + fuga · 6 irruzione · 7 completo con numeri"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    S = W_ / 1400.
    P = lambda x, y: (x * S, y * S)
    lw = max(2, int(3 * S))
    fo = font(OSW, int(28 * S), 700); fs = font(COURR, int(20 * S))
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    GY = 280  # livello della strada
    d.rectangle([P(0, GY), P(1400, 640)], fill=EARTH)
    d.rectangle([P(0, GY - 14), P(1400, GY)], fill=(70, 70, 76, 255))
    d.text(P(900, GY + 22), "AV. DEL LIBERTADOR · CALLE PERÚ (ANGOLO)", font=fs, fill=PAP, anchor="mm")
    # banca
    d.rectangle([P(120, 90), P(560, GY - 14)], fill=STONE, outline=INK, width=lw)
    d.rectangle([P(120, 70), P(560, 100)], fill=(160, 150, 136, 255), outline=INK, width=lw)
    d.text(P(340, 85), "FILIALE · SCHEMA", font=fo, fill=INK, anchor="mm")
    for x in (170, 260, 420, 510):
        d.rectangle([P(x - 25, 130), P(x + 25, 210)], fill=(120, 150, 170, 255), outline=INK, width=lw)
    d.rectangle([P(315, 200), P(365, GY - 14)], fill=DARK, outline=INK, width=lw)
    # seminterrato
    d.rectangle([P(140, GY + 10), P(560, GY + 130)], fill=(70, 66, 62, 255), outline=INK, width=lw)
    d.text(P(250, GY + 26), "SEMINTERRATO", font=fs, fill=PAP, anchor="mm")
    if n >= 1:
        for r in range(3):
            for c in range(8):
                x0, y0 = 170 + c * 40, GY + 44 + r * 26
                op = (n >= 5) and ((r * 8 + c) % 4 != 3)
                d.rectangle([P(x0, y0), P(x0 + 34, y0 + 22)], fill=((30, 30, 34, 255) if op else (180, 180, 186, 255)), outline=INK)
        d.text(P(500, GY + 26), "CASSETTE", font=fs, fill=PAP, anchor="mm")
    # condotto pluviale sotto la strada
    if n >= 2:
        y0 = GY + 200
        d.rectangle([P(0, y0), P(1400, y0 + 80)], fill=(50, 56, 64, 255), outline=INK, width=lw)
        d.rectangle([P(0, y0 + 50), P(1400, y0 + 80)], fill=WATER)
        d.text(P(1000, y0 + 28), "CONDOTTO PLUVIALE SOTTO LA STRADA", font=fs, fill=PAP, anchor="mm")
        # tombino d'uscita a destra
        d.rectangle([P(1300, GY - 14), P(1340, y0)], fill=(60, 60, 66, 255), outline=INK, width=lw)
        d.text(P(1320, GY - 70), "USCITA", font=fo, fill=GD, anchor="mm")
        d.text(P(1320, GY - 40), "≈ 14 isolati", font=fs, fill=GD, anchor="mm")
    if n >= 3:
        d.polygon([P(520, GY + 128), P(556, GY + 128), P(600, GY + 202), P(564, GY + 202)], fill=(20, 18, 16, 255), outline=RD)
        d.text(P(720, GY + 150), "PASSAGGIO SCAVATO", font=fo, fill=(240, 90, 70, 255), anchor="mm")
        d.text(P(720, GY + 180), "(15-18 m secondo le fonti)", font=fs, fill=(240, 90, 70, 255), anchor="mm")
    if n >= 4:
        for j, x in enumerate((640, 700, 760, 820, 880)):
            d.rectangle([P(x - 10, GY - 80), P(x + 10, GY - 30)], fill=(30, 40, 70, 255)); d.ellipse([P(x - 10, GY - 104), P(x + 10, GY - 82)], fill=SKIN)
        d.rectangle([P(930, GY - 70), P(1040, GY - 20)], fill=(230, 230, 236, 255), outline=INK, width=lw)
        d.rectangle([P(950, GY - 82), P(980, GY - 70)], fill=(40, 80, 200, 255)); d.rectangle([P(990, GY - 82), P(1020, GY - 70)], fill=RD)
        d.text(P(760, GY - 130), "POLIZIA FUORI · OSTAGGI DENTRO", font=fo, fill=WHT, anchor="mm")
    if n >= 5:
        y0 = GY + 200
        for x in (760, 980):
            d.rounded_rectangle([P(x - 50, y0 + 40), P(x + 50, y0 + 62)], radius=int(10 * S), fill=(60, 60, 64, 255), outline=INK)
        d.line([P(620, y0 + 40), P(1280, y0 + 40)], fill=GD, width=lw * 2)
        d.polygon([P(1280, y0 + 30), P(1300, y0 + 40), P(1280, y0 + 50)], fill=GD)
        d.text(P(290, y0 + 24), "FUGA IN GOMMONE · VERSO LE 16", font=fo, fill=GD, anchor="mm")
        d.rectangle([P(1160, GY - 60), P(1220, GY - 18)], fill=(240, 240, 236, 255), outline=INK, width=lw)
        d.text(P(1190, GY - 39), "VAN", font=fs, fill=INK, anchor="mm")
    if n >= 6:
        d.text(P(350, 250), "19:00 · IRRUZIONE", font=fo, fill=RD, anchor="mm")
        d.text(P(350, 40), "NESSUNO DENTRO · 23 OSTAGGI ILLESI", font=fo, fill=GD, anchor="mm")
    if n >= 7:
        d.text(P(330, GY + 160), "≈ 145 CASSETTE · ≈ 19 MLN $", font=fo, fill=GD, anchor="mm")
    d.text(P(1380, 625), "sezione semplificata · non in scala · posizioni indicative · ricostruzione", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    d.text(P(20, 16), "SCHEMA", font=font(OSW, int(30 * S), 700), fill=GD, anchor="la")
    return im


_prev_icon_97 = fx.icon
def _icon_97(name, size, color=None):
    if isinstance(name, str):
        m = spic97(name, size)
        if m is not None: return m
    return _prev_icon_97(name, size, color)
fx.icon = _icon_97
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_97
        except Exception: pass
