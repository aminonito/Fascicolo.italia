# Elementi grafici del caso 072 (il «Tichborne Claimant»: Arthur Orton, macellaio di Wagga Wagga, 1866-1898).
# Tutto disegnato da codice: oggetti, luoghi e persone sono SCHEMI stilizzati. Nessuna foto, nessun ritratto reale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "071-db-cooper"))
sys.path.insert(0, os.path.join(HERE, "..", "065-mary-celeste"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g71 import *
import g71, g70, g69, g68, fx, fi
from g65 import atl_img

WPL.update({"Londra": (-0.13, 51.51), "Parigi": (2.35, 48.86), "Alresford": (-1.16, 51.09), "Wapping": (-0.06, 51.50),
            "Valparaíso": (-71.62, -33.05), "Santiago": (-70.65, -33.45), "Melipilla": (-71.21, -33.69), "Buenos Aires": (-58.38, -34.60),
            "Rio de Janeiro": (-43.20, -22.90), "Giamaica": (-77.3, 18.1), "Sydney": (151.21, -33.87), "Wagga Wagga": (147.37, -35.12),
            "Hobart": (147.33, -42.88), "Melbourne": (144.96, -37.81), "Gippsland": (147.0, -37.8), "Tilbury": (0.36, 51.46),
            "New York": (-74.0, 40.71), "Dublino": (-6.26, 53.35), "Stonyhurst": (-2.47, 53.85), "Stoke": (-2.18, 53.00)})

_c72 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
BRN = (120, 86, 56, 255); BRND = (80, 56, 36, 255); SKIN = (214, 176, 140, 255); GRN = (70, 120, 70, 255); SEA = (50, 90, 140, 255)
BRICK = (150, 80, 60, 255); STONE = (190, 180, 160, 255); DRESS = (60, 50, 80, 255)

def spic72(name, size):
    k = (name, size)
    if k in _c72: return _c72[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    ft = lambda r: font(TYPE, int(S * r))
    if name == "pipe72":                                   # pipa di radica con le iniziali
        d.ellipse([P(.12, .3), P(.42, .72)], fill=BRN, outline=INK, width=lw)
        d.ellipse([P(.15, .3), P(.39, .42)], fill=BRND)
        d.polygon([P(.38, .5), P(.9, .36), P(.92, .44), P(.4, .62)], fill=BRND, outline=INK)
        d.rectangle([P(.86, .35), P(.94, .45)], fill=INK)
        d.text(P(.27, .58), "R.C.T.", font=f(.07), fill=GD, anchor="mm")
        d.text(P(.5, .88), "LE INIZIALI SULLA PIPA · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "packet72":                               # il pacchetto sigillato del 1853
        d.rectangle([P(.12, .22), P(.88, .76)], fill=PAP, outline=INK, width=lw)
        d.line([P(.12, .22), P(.5, .52), P(.88, .22)], fill=INK, width=lw)
        d.line([P(.5, .22), P(.5, .76)], fill=(160, 120, 70, 255), width=lw * 2)
        d.line([P(.12, .5), P(.88, .5)], fill=(160, 120, 70, 255), width=lw * 2)
        d.ellipse([P(.42, .42), P(.58, .58)], fill=RD, outline=(120, 20, 20, 255), width=lw)
        d.text(P(.5, .5), "?", font=f(.1), fill=PAP, anchor="mm")
        d.text(P(.5, .88), "PACCHETTO SIGILLATO · 1853", font=f(.06), fill=PAP, anchor="mm")
    elif name in ("arm_tattoo", "arm_plain"):              # avambraccio: con segno / senza segni
        d.rounded_rectangle([P(.08, .36), P(.86, .58)], int(S * .1), fill=SKIN, outline=INK, width=lw)
        d.ellipse([P(.78, .3), P(.98, .64)], fill=SKIN, outline=INK, width=lw)
        if name == "arm_tattoo":
            d.rectangle([P(.38, .41), P(.52, .53)], outline=(40, 60, 120, 255), width=lw * 2)
            d.text(P(.45, .47), "?", font=f(.08), fill=(40, 60, 120, 255), anchor="mm")
            d.text(P(.5, .82), "IL TATUAGGIO DI ROGER · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
        else:
            d.text(P(.5, .82), "IL PRETENDENTE: NESSUN SEGNO", font=f(.055), fill=PAP, anchor="mm")
    elif name in ("butcher72", "butcher72_nl"):                              # bottega di macellaio, Wagga Wagga
        d.rectangle([P(.1, .3), P(.9, .86)], fill=(170, 140, 100, 255), outline=INK, width=lw)
        d.polygon([P(.06, .3), P(.5, .12), P(.94, .3)], fill=BRND, outline=INK)
        d.rectangle([P(.16, .34), P(.84, .44)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .39), "MACELLERIA", font=f(.07), fill=INK, anchor="mm")
        d.rectangle([P(.2, .5), P(.46, .86)], fill=BRND, outline=INK, width=lw)
        d.rectangle([P(.54, .5), P(.82, .72)], fill=(200, 220, 230, 255), outline=INK, width=lw)
        for j in range(6): d.line([P(.1 + j * .16, .3), P(.1 + j * .16 + .08, .26)], fill=(200, 60, 50, 255), width=lw * 2)
        if name == "butcher72": d.text(P(.5, .94), "WAGGA WAGGA · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name in ("ad72", "ad72_au"):                      # annuncio con ricompensa (ricostruzione)
        d.rectangle([P(.2, .06), P(.8, .94)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .14), "RICOMPENSA", font=f(.08), fill=INK, anchor="mm")
        d.line([P(.24, .2), P(.76, .2)], fill=INK, width=lw)
        lines = ["CERCASI NOTIZIE DI", "ROGER C. TICHBORNE", "NATO NEL 1829", "PARTITO DA RIO", "SULLA «BELLA»", "APRILE 1854"] if name == "ad72" else ["MISSING FRIENDS", "AGENZIA DI SYDNEY", "CAPELLI CASTANO", "MOLTO CHIARO", "OCCHI AZZURRI", "«GENEROSA RICOMPENSA»"]
        for j, s_ in enumerate(lines):
            d.text(P(.5, .3 + j * .09), s_, font=ft(.045), fill=INK, anchor="mm")
        d.text(P(.5, .87), "RICOSTRUZIONE GRAFICA", font=f(.04), fill=RD, anchor="mm")
    elif name == "hotel72":                                # albergo a Parigi
        d.rectangle([P(.14, .16), P(.86, .9)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.1, .12), P(.9, .18)], fill=(90, 90, 100, 255))
        d.text(P(.5, .25), "HÔTEL", font=f(.08), fill=INK, anchor="mm")
        for r in range(3):
            for c in range(4):
                x = .2 + c * .16; y = .34 + r * .16
                d.rectangle([P(x, y), P(x + .09, y + .1)], fill=(240, 210, 120, 255) if (r + c) % 3 == 0 else (60, 70, 90, 255), outline=INK)
        d.rectangle([P(.42, .78), P(.58, .9)], fill=BRND)
        d.text(P(.5, .97), "PARIGI · GENNAIO 1867 · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "manor72":                                # la tenuta di famiglia nell'Hampshire
        d.rectangle([P(0, .78), P(1, .86)], fill=GRN)
        d.rectangle([P(.18, .36), P(.82, .8)], fill=STONE, outline=INK, width=lw)
        d.polygon([P(.14, .36), P(.5, .16), P(.86, .36)], fill=(110, 100, 96, 255), outline=INK)
        for c in range(5):
            x = .23 + c * .12
            d.rectangle([P(x, .44), P(x + .06, .54)], fill=(60, 70, 90, 255)); d.rectangle([P(x, .62), P(x + .06, .72)], fill=(60, 70, 90, 255))
        for x in (.06, .92):
            d.ellipse([P(x - .07, .5), P(x + .07, .74)], fill=(50, 100, 60, 255)); d.rectangle([P(x - .01, .72), P(x + .01, .8)], fill=BRND)
        d.text(P(.5, .94), "HAMPSHIRE · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "weigh72":                                # il confronto di peso
        def man(cx, w, col):
            d.ellipse([P(cx - .05, .2), P(cx + .05, .32)], fill=SKIN, outline=INK, width=lw)
            d.rounded_rectangle([P(cx - w, .33), P(cx + w, .66)], int(S * .04), fill=col, outline=INK, width=lw)
            d.rectangle([P(cx - w * .7, .66), P(cx - w * .1, .82)], fill=(50, 50, 60, 255)); d.rectangle([P(cx + w * .1, .66), P(cx + w * .7, .82)], fill=(50, 50, 60, 255))
        man(.27, .07, (90, 110, 160, 255)); man(.72, .2, (150, 90, 70, 255))
        d.text(P(.27, .9), "ROGER ~57 KG", font=f(.06), fill=GD, anchor="mm")
        d.text(P(.72, .9), "1870: OLTRE 170 KG", font=f(.06), fill=GD, anchor="mm")
        d.text(P(.5, .08), "SAGOME · NON RITRATTI", font=f(.045), fill=PAP, anchor="mm")
    elif name == "lady72":                                 # sagoma di una signora dell'Ottocento
        d.ellipse([P(.42, .1), P(.58, .28)], fill=SKIN, outline=INK, width=lw)
        d.ellipse([P(.4, .06), P(.6, .16)], fill=(60, 40, 30, 255))
        d.polygon([P(.44, .3), P(.56, .3), P(.62, .5), P(.8, .9), P(.2, .9), P(.38, .5)], fill=DRESS, outline=INK)
        d.text(P(.5, .97), "SAGOMA · NON UN RITRATTO", font=f(.05), fill=PAP, anchor="mm")
    elif name == "card72":                                 # il cartoncino sulla bara (ricostruzione)
        d.rectangle([P(.1, .26), P(.9, .7)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.13, .29), P(.87, .67)], outline=INK, width=lw)
        d.text(P(.5, .4), "SIR ROGER CHARLES", font=font(SERIF, int(S * .06), 700), fill=INK, anchor="mm")
        d.text(P(.5, .52), "DOUGHTY TICHBORNE", font=font(SERIF, int(S * .06), 700), fill=INK, anchor="mm")
        d.text(P(.5, .62), "1898", font=ft(.045), fill=INK, anchor="mm")
        d.text(P(.5, .8), "RICOSTRUZIONE GRAFICA", font=f(.05), fill=RD, anchor="mm")
    elif name == "will72":                                 # il testamento con il nome sbagliato
        d.rectangle([P(.18, .06), P(.82, .94)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .14), "TESTAMENTO", font=font(SERIF, int(S * .07), 700), fill=INK, anchor="mm")
        for j in range(7): d.line([P(.24, .26 + j * .07), P(.76 - (j % 3) * .06, .26 + j * .07)], fill=GRY, width=lw)
        d.text(P(.5, .78), "«HANNAH FRANCES»", font=ft(.05), fill=INK, anchor="mm")
        d.ellipse([P(.22, .72), P(.78, .84)], outline=RD, width=lw * 2)
        d.text(P(.5, .9), "RICOSTRUZIONE GRAFICA", font=f(.04), fill=RD, anchor="mm")
    elif name == "docks72":                                # i moli di Wapping
        d.rectangle([P(0, .7), P(1, .9)], fill=SEA)
        for j in range(3):
            x = .06 + j * .3
            d.rectangle([P(x, .3), P(x + .24, .7)], fill=BRICK, outline=INK, width=lw)
            for r in range(3): d.rectangle([P(x + .04, .36 + r * .1), P(x + .2, .42 + r * .1)], fill=(60, 50, 50, 255))
        for x in (.2, .7):
            d.line([P(x, .1), P(x, .74)], fill=BRND, width=lw * 2); d.line([P(x - .08, .2), P(x + .08, .2)], fill=BRND, width=lw)
        d.text(P(.5, .96), "WAPPING · LONDRA · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "hand72":                                 # due grafie a confronto
        for j, x in enumerate((.06, .52)):
            d.rectangle([P(x, .18), P(x + .42, .74)], fill=PAP, outline=INK, width=lw)
            for r in range(6):
                y = .26 + r * .075
                pts = [P(x + .04 + u * .034, y + .02 * math.sin(u * 1.7 + r)) for u in range(10)]
                d.line(pts, fill=(40, 50, 90, 255), width=lw)
            d.text(P(x + .21, .12), ["LETTERE DEL PRETENDENTE", "LETTERE DI ORTON"][j], font=f(.04), fill=PAP, anchor="mm")
        d.text(P(.5, .46), "=", font=f(.12), fill=RD, anchor="mm")
        d.text(P(.5, .86), "PERIZIA CALLIGRAFICA · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "tobacco72":                              # negozietto di tabacchi
        d.rectangle([P(.14, .3), P(.86, .88)], fill=(110, 70, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.18, .34), P(.82, .44)], fill=PAP)
        d.text(P(.5, .39), "TABACCHI", font=f(.07), fill=INK, anchor="mm")
        d.rectangle([P(.22, .5), P(.5, .76)], fill=(200, 220, 230, 255), outline=INK, width=lw)
        d.rectangle([P(.58, .5), P(.76, .88)], fill=BRND)
        d.text(P(.5, .95), "LONDRA · ANNI '90 · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "osprey72":                               # il registro di bordo senza il salvataggio
        d.rectangle([P(.16, .08), P(.84, .92)], fill=(150, 110, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.22, .14), P(.78, .86)], fill=PAP)
        d.text(P(.5, .21), "«OSPREY» · 1854", font=f(.06), fill=INK, anchor="mm")
        for j in range(6): d.line([P(.27, .32 + j * .07), P(.73, .32 + j * .07)], fill=GRY, width=lw)
        d.text(P(.5, .78), "NESSUN NAUFRAGO", font=f(.06), fill=RD, anchor="mm")
    elif name == "bogle72":                                # il vecchio servitore
        d.ellipse([P(.42, .14), P(.58, .32)], fill=(110, 80, 60, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.34, .34), P(.66, .7)], int(S * .04), fill=(40, 40, 50, 255), outline=INK, width=lw)
        d.line([P(.66, .5), P(.76, .86)], fill=BRND, width=lw * 3)
        d.rectangle([P(.38, .7), P(.48, .88)], fill=(30, 30, 36, 255)); d.rectangle([P(.52, .7), P(.62, .88)], fill=(30, 30, 36, 255))
        d.text(P(.5, .96), "SAGOMA · NON UN RITRATTO", font=f(.05), fill=PAP, anchor="mm")
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS)
    _c72[k] = out
    return out

_prev_icon_72 = fx.icon
def _icon_72(name, size, color=None):
    if isinstance(name, str):
        m = spic72(name, size)
        if m is not None: return m
    return _prev_icon_72(name, size, color)
fx.icon = _icon_72
for _m in (g71, g70, g69, g68):
    try: _m.fx.icon = _icon_72
    except Exception: pass
try:
    import pon; pon.icon = _icon_72
except Exception: pass

def cover_folder72(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 72, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 072", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL PRETENDENTE\nTICHBORNE", font=font(SERIF, int(w * 0.07), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "RIO · WAGGA WAGGA · PARIGI · LONDRA", font=font(TYPE, int(w * 0.036)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
