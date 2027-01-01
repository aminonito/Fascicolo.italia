# Elementi grafici del caso 101 (Giancarlo Parretti e la MGM, 1990-1999).
# Tutto disegnato da codice: persone come SAGOME, studi, banche e tribunali come SCHEMI generici.
# Nessuna foto, nessun logo reale (niente leone o marchio MGM, niente marchi di banche o giornali).
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "100-horizon"))
for _d in ("099-breitwieser", "098-piltdown", "097-bancorio", "096-whitney"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g100 import *
import g100, fx, fi

WPL.update({"Orvieto": (12.11, 42.72), "Siracusa": (15.29, 37.08), "Roma": (12.50, 41.90), "Napoli": (14.27, 40.85), "Londra": (-0.13, 51.51),
            "Parigi": (2.35, 48.86), "Los Angeles": (-118.24, 34.05), "Culver City": (-118.40, 34.02), "Paesi Bassi": (5.30, 52.10), "Rotterdam": (4.48, 51.92), "Ginevra": (6.14, 46.20),
            "New York": (-74.0, 40.71), "Madrid": (-3.70, 40.42), "Città del Messico": (-99.13, 19.43), "Beverly Hills": (-118.40, 34.07), "Las Vegas": (-115.14, 36.17)})

_c101 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
DARK = (34, 36, 42, 255); WOOD = (150, 104, 62, 255); WHT = (240, 238, 232, 255); GRN = (70, 130, 80, 255); BLU = (60, 110, 190, 255)
TUF = (190, 150, 100, 255); SKY = (60, 90, 130, 255)


def spic101(name, size):
    k = (name, size)
    if k in _c101: return _c101[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    fc = lambda r: font(COURR, int(S * r))
    if name == "tray101":  # vassoio da cameriere con bicchieri
        d.ellipse([P(.12, .56), P(.88, .72)], fill=(190, 190, 196, 255), outline=INK, width=lw)
        for x in (.3, .5, .7):
            d.polygon([P(x - .07, .3), P(x + .07, .3), P(x + .04, .6), P(x - .04, .6)], fill=(200, 225, 235, 200), outline=INK)
            d.rectangle([P(x - .05, .4), P(x + .05, .58)], fill=(170, 40, 50, 220))
        d.rectangle([P(.44, .72), P(.56, .8)], fill=(235, 235, 235, 255), outline=INK, width=lw)
        d.text(P(.5, .9), "IL VASSOIO · SCHEMA", font=f(.06), fill=PAP, anchor="mm")
    elif name == "hilltown101":  # città sulla rupe di tufo, generica
        d.rectangle([P(0, .8), P(1, .82)], fill=(80, 110, 70, 255))
        d.polygon([P(.08, .8), P(.16, .46), P(.84, .46), P(.92, .8)], fill=TUF, outline=INK)
        for j in range(7):
            x = .2 + j * .09; d.rectangle([P(x, .32), P(x + .07, .46)], fill=(210, 190, 160, 255), outline=INK, width=lw)
        d.polygon([P(.42, .32), P(.5, .14), P(.58, .32)], fill=(150, 140, 130, 255), outline=INK)
        d.rectangle([P(.44, .2), P(.56, .32)], fill=(200, 180, 150, 255), outline=INK, width=lw)
        d.text(P(.5, .92), "UNA CITTÀ SULLA RUPE · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "hotel101":
        d.rectangle([P(.2, .18), P(.8, .84)], fill=(220, 205, 175, 255), outline=INK, width=lw)
        d.rectangle([P(.26, .1), P(.74, .2)], fill=RD, outline=INK, width=lw); d.text(P(.5, .15), "HOTEL", font=f(.07), fill=WHT, anchor="mm")
        for r in range(4):
            for c in range(4): d.rectangle([P(.27 + c * .13, .26 + r * .12), P(.34 + c * .13, .34 + r * .12)], fill=(120, 170, 210, 255), outline=INK)
        d.rectangle([P(.44, .72), P(.56, .84)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.1, .84), P(.9, .88)], fill=(90, 150, 200, 255))
        d.text(P(.5, .95), "ALBERGO SUL MARE · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "paper101":
        d.rectangle([P(.16, .12), P(.84, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "IL QUOTIDIANO", font=f(.08), fill=INK, anchor="mm"); d.line([P(.2, .27), P(.8, .27)], fill=INK, width=lw)
        d.rectangle([P(.2, .32), P(.5, .56)], fill=(150, 150, 150, 255))
        for j in range(8): d.line([P(.54, .34 + j * .03), P(.8, .34 + j * .03)], fill=GRY, width=lw)
        for j in range(8): d.line([P(.2, .62 + j * .03), P(.8, .62 + j * .03)], fill=GRY, width=lw)
        d.text(P(.5, .94), "UN GIORNALE · TESTATA GENERICA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "studio101":  # lo studio cinematografico: cancello e teatri di posa (schema generico)
        d.rectangle([P(0, .78), P(1, .8)], fill=(90, 90, 90, 255))
        for j, x in enumerate((.06, .36, .66)):
            d.rectangle([P(x, .36), P(x + .28, .78)], fill=(215, 205, 185, 255), outline=INK, width=lw)
            d.arc([P(x, .22), P(x + .28, .5)], 180, 360, fill=INK, width=lw)
            d.chord([P(x, .22), P(x + .28, .5)], 180, 360, fill=(200, 188, 166, 255), outline=INK)
            d.text(P(x + .14, .58), f"TEATRO {j + 1}", font=f(.045), fill=INK, anchor="mm")
        d.rectangle([P(.3, .66), P(.7, .72)], fill=GD, outline=INK, width=lw); d.text(P(.5, .69), "STUDIO", font=f(.045), fill=INK, anchor="mm")
        d.text(P(.5, .9), "UNO STUDIO DI HOLLYWOOD · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "reel101":
        d.ellipse([P(.18, .12), P(.82, .76)], fill=(60, 62, 70, 255), outline=INK, width=lw * 2)
        for j in range(6):
            a_ = j * math.pi / 3; x, y = .5 + .2 * math.cos(a_), .44 + .2 * math.sin(a_)
            d.ellipse([P(x - .07, y - .07), P(x + .07, y + .07)], fill=(30, 30, 34, 255))
        d.ellipse([P(.46, .4), P(.54, .48)], fill=GD)
        d.line([P(.8, .5), P(.95, .84)], fill=(40, 40, 40, 255), width=lw * 5)
        d.text(P(.5, .92), "PELLICOLA · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "library101":  # l'archivio dei film: scaffali di pizze
        d.rectangle([P(.1, .12), P(.9, .82)], fill=(70, 60, 50, 255), outline=INK, width=lw)
        for r in range(4):
            y = .16 + r * .16; d.line([P(.1, y + .14), P(.9, y + .14)], fill=INK, width=lw)
            for c in range(9): d.rectangle([P(.13 + c * .085, y), P(.19 + c * .085, y + .13)], fill=(150 + 10 * (c % 3), 150, 160, 255), outline=INK)
        d.text(P(.5, .92), "L'ARCHIVIO DEI FILM · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "cinema101":
        d.rectangle([P(.1, .1), P(.9, .48)], fill=(230, 230, 220, 255), outline=INK, width=lw)
        d.text(P(.5, .29), "SCHERMO", font=f(.07), fill=GRY, anchor="mm")
        for r in range(3):
            for c in range(8): d.rounded_rectangle([P(.12 + c * .1, .56 + r * .09), P(.19 + c * .1, .63 + r * .09)], radius=int(S * .01), fill=RD, outline=INK)
        d.text(P(.5, .92), "UNA SALA CINEMATOGRAFICA · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "bank101":  # una grande banca pubblica, generica
        d.rectangle([P(.14, .3), P(.86, .82)], fill=(210, 205, 195, 255), outline=INK, width=lw)
        d.polygon([P(.08, .3), P(.5, .1), P(.92, .3)], fill=(180, 175, 165, 255), outline=INK)
        for j in range(5): d.rectangle([P(.2 + j * .13, .36), P(.26 + j * .13, .76)], fill=(235, 230, 220, 255), outline=INK)
        d.rectangle([P(.1, .82), P(.9, .87)], fill=(160, 155, 145, 255), outline=INK)
        d.text(P(.5, .24), "BANCA", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .94), "BANCA · SCHEMA GENERICO", font=f(.055), fill=PAP, anchor="mm")
    elif name == "loan101":
        for j in range(4): d.rounded_rectangle([P(.14 + j * .02, .5 - j * .08), P(.6 + j * .02, .7 - j * .08)], radius=int(S * .02), fill=(110, 150, 100, 255), outline=INK, width=lw)
        d.text(P(.4, .38), "$", font=f(.12), fill=INK, anchor="mm")
        d.line([P(.64, .4), P(.88, .4)], fill=RD, width=lw * 4); d.polygon([P(.88, .33), P(.96, .4), P(.88, .47)], fill=RD)
        d.text(P(.5, .86), "PRESTITO", font=f(.09), fill=GD, anchor="mm")
    elif name == "cheque101":
        d.rectangle([P(.08, .3), P(.92, .66)], fill=(215, 230, 215, 255), outline=INK, width=lw)
        d.text(P(.14, .38), "ASSEGNO", font=f(.05), fill=INK, anchor="lm"); d.text(P(.86, .46), "$ .........", font=fc(.05), fill=INK, anchor="rm")
        d.line([P(.14, .58), P(.6, .58)], fill=INK, width=lw)
        st = stamp_img("RESPINTO", size=int(S * .09), rot=-12); im.alpha_composite(st, (int(S * .5 - st.width / 2), int(S * .48 - st.height / 2)))
        d.text(P(.5, .82), "SCHEMA · CIFRA NON INDICATA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "bills101":  # fatture non pagate
        for j in range(5):
            x = .16 + j * .1; y = .2 + j * .05
            d.rectangle([P(x, y), P(x + .44, y + .5)], fill=PAP, outline=INK, width=lw)
            d.text(P(x + .22, y + .06), "FATTURA", font=f(.04), fill=INK, anchor="mm")
            for q in range(4): d.line([P(x + .04, y + .14 + q * .06), P(x + .4, y + .14 + q * .06)], fill=GRY, width=lw)
        d.text(P(.62, .78), "NON PAGATA", font=f(.07), fill=RD, anchor="mm")
        d.text(P(.5, .92), "CONTI APERTI · SCHEMA", font=f(.05), fill=PAP, anchor="mm")
    elif name in ("contract101", "deal101"):
        d.rectangle([P(.2, .08), P(.8, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .16), ("CONTRATTO DI VENDITA" if name == "deal101" else "CONTRATTO"), font=f(.05), fill=INK, anchor="mm")
        for q in range(7): d.line([P(.26, .26 + q * .06), P(.74, .26 + q * .06)], fill=GRY, width=lw)
        if name == "deal101": d.text(P(.5, .7), "$ 1,2 MILIARDI", font=f(.075), fill=RD, anchor="mm")
        else: d.text(P(.5, .7), "FIRMA", font=f(.06), fill=GRY, anchor="mm")
        d.line([P(.3, .8), P(.7, .8)], fill=INK, width=lw)
        d.text(P(.5, .94), "RICOSTRUZIONE GRAFICA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "clap101":
        d.rectangle([P(.14, .36), P(.86, .8)], fill=(40, 40, 44, 255), outline=INK, width=lw)
        d.polygon([P(.14, .36), P(.86, .2), P(.86, .3), P(.14, .46)], fill=WHT, outline=INK)
        for j in range(5): d.polygon([P(.2 + j * .14, .35 - j * .032), P(.27 + j * .14, .33 - j * .032), P(.24 + j * .14, .43 - j * .032), P(.17 + j * .14, .45 - j * .032)], fill=INK)
        d.text(P(.5, .58), "FILM", font=f(.08), fill=WHT, anchor="mm"); d.text(P(.5, .7), "RINVIATO", font=f(.07), fill=RD, anchor="mm")
        d.text(P(.5, .9), "CIAK · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "uscourt101":
        d.polygon([P(.1, .3), P(.5, .12), P(.9, .3)], fill=(220, 215, 205, 255), outline=INK)
        d.rectangle([P(.12, .3), P(.88, .34)], fill=(200, 195, 185, 255), outline=INK)
        for j in range(6): d.rectangle([P(.16 + j * .125, .36), P(.22 + j * .125, .76)], fill=(235, 230, 220, 255), outline=INK)
        d.rectangle([P(.08, .76), P(.92, .82)], fill=(180, 175, 165, 255), outline=INK)
        d.text(P(.5, .24), "TRIBUNALE", font=f(.05), fill=INK, anchor="mm")
        d.text(P(.5, .92), "TRIBUNALE · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "plane101":
        d.polygon([P(.1, .5), P(.8, .44), P(.92, .5), P(.8, .56)], fill=(220, 222, 228, 255), outline=INK)
        d.polygon([P(.42, .47), P(.3, .2), P(.38, .2), P(.58, .47)], fill=(200, 202, 210, 255), outline=INK)
        d.polygon([P(.42, .53), P(.3, .8), P(.38, .8), P(.58, .53)], fill=(200, 202, 210, 255), outline=INK)
        d.polygon([P(.12, .5), P(.06, .34), P(.14, .34), P(.22, .48)], fill=(200, 202, 210, 255), outline=INK)
        d.text(P(.5, .92), "IN VOLO · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "villa101":
        d.rectangle([P(.14, .36), P(.86, .72)], fill=(240, 235, 225, 255), outline=INK, width=lw)
        d.polygon([P(.1, .36), P(.5, .2), P(.9, .36)], fill=(190, 110, 80, 255), outline=INK)
        for c in range(5): d.rectangle([P(.2 + c * .13, .44), P(.28 + c * .13, .56)], fill=(120, 170, 210, 255), outline=INK)
        d.rectangle([P(.2, .76), P(.8, .84)], fill=(90, 170, 220, 255), outline=INK, width=lw)
        d.line([P(.9, .72), P(.9, .4)], fill=(60, 110, 60, 255), width=lw * 2); d.ellipse([P(.84, .3), P(.96, .42)], fill=(70, 140, 70, 255))
        d.text(P(.5, .93), "UNA VILLA · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name == "handshake101":
        d.polygon([P(.06, .44), P(.42, .42), P(.56, .52), P(.42, .62), P(.06, .6)], fill=(60, 70, 110, 255), outline=INK)
        d.polygon([P(.94, .44), P(.58, .42), P(.44, .52), P(.58, .62), P(.94, .6)], fill=(90, 90, 96, 255), outline=INK)
        d.ellipse([P(.4, .42), P(.6, .62)], fill=(215, 175, 140, 255), outline=INK, width=lw)
        d.text(P(.5, .84), "L'ACCORDO", font=f(.09), fill=GD, anchor="mm")
    elif name == "dollar101":
        d.ellipse([P(.16, .1), P(.84, .78)], fill=GD, outline=INK, width=lw * 2)
        d.text(P(.5, .44), "$", font=f(.38), fill=INK, anchor="mm")
        d.text(P(.5, .9), "DOLLARI", font=f(.07), fill=PAP, anchor="mm")
    elif name == "debtstack101":
        for j in range(7):
            d.rounded_rectangle([P(.24, .76 - j * .09), P(.76, .84 - j * .09)], radius=int(S * .02), fill=((160, 60, 50, 255) if j % 2 else (190, 80, 60, 255)), outline=INK, width=lw)
        d.text(P(.5, .12), "DEBITI", font=f(.1), fill=RD, anchor="mm")
        d.text(P(.5, .94), "SCHEMA · PROPORZIONI INDICATIVE", font=f(.05), fill=PAP, anchor="mm")
    elif name == "lawyer101":
        d.rectangle([P(.24, .3), P(.76, .8)], fill=(70, 50, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.4, .2), P(.6, .3)], outline=INK, width=lw * 2)
        d.line([P(.24, .5), P(.76, .5)], fill=GD, width=lw * 2)
        d.text(P(.5, .9), "UNA CAUSA IN TRIBUNALE", font=f(.06), fill=PAP, anchor="mm")
    elif name == "warrant101":
        d.rectangle([P(.18, .1), P(.82, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "MANDATO D'ARRESTO", font=f(.055), fill=INK, anchor="mm")
        d.text(P(.5, .28), "INTERNAZIONALE", font=f(.05), fill=INK, anchor="mm")
        for q in range(6): d.line([P(.24, .38 + q * .06), P(.76, .38 + q * .06)], fill=GRY, width=lw)
        st = stamp_img("2 MAGGIO 1995", size=int(S * .06), rot=-8); im.alpha_composite(st, (int(S * .5 - st.width / 2), int(S * .74 - st.height / 2)))
        d.text(P(.5, .93), "RICOSTRUZIONE GRAFICA", font=f(.05), fill=PAP, anchor="mm")
    elif name in ("tv101", "doc101"):
        d.rounded_rectangle([P(.12, .16), P(.88, .7)], radius=int(S * .03), fill=(50, 50, 56, 255), outline=INK, width=lw)
        d.rectangle([P(.18, .22), P(.82, .64)], fill=(70, 110, 140, 255))
        d.text(P(.5, .43), ("DOCUMENTARIO" if name == "doc101" else "TV E VIDEO"), font=f(.07), fill=WHT, anchor="mm")
        d.line([P(.4, .7), P(.34, .82)], fill=INK, width=lw * 2); d.line([P(.6, .7), P(.66, .82)], fill=INK, width=lw * 2)
        d.text(P(.5, .92), "TV · SCHEMA", font=f(.055), fill=PAP, anchor="mm")
    elif name in ("magazine101", "fortune101"):
        d.rectangle([P(.22, .08), P(.78, .86)], fill=(180, 40, 40, 255), outline=INK, width=lw)
        d.text(P(.5, .18), "RIVISTA", font=f(.08), fill=WHT, anchor="mm")
        if name == "fortune101":
            d.text(P(.5, .5), "«IL\nPREDATORE»", font=f(.08), fill=WHT, anchor="mm", align="center")
            d.text(P(.5, .8), "1996", font=f(.06), fill=GD, anchor="mm")
        else:
            for q in range(5): d.line([P(.3, .4 + q * .07), P(.7, .4 + q * .07)], fill=(240, 200, 200, 255), width=lw)
        d.text(P(.5, .94), "COPERTINA RICOSTRUITA", font=f(.05), fill=PAP, anchor="mm")
    elif name == "globe101":
        d.ellipse([P(.14, .1), P(.86, .82)], fill=(50, 90, 140, 255), outline=INK, width=lw * 2)
        d.polygon([P(.3, .3), P(.42, .24), P(.46, .4), P(.36, .5), P(.28, .42)], fill=(90, 130, 80, 255))
        d.polygon([P(.52, .26), P(.7, .3), P(.74, .5), P(.6, .62), P(.54, .44)], fill=(90, 130, 80, 255))
        d.arc([P(.14, .3), P(.86, .62)], 0, 360, fill=(120, 150, 190, 255), width=lw)
        d.text(P(.5, .92), "TRA DUE CONTINENTI", font=f(.06), fill=PAP, anchor="mm")
    elif name == "question101":
        d.ellipse([P(.2, .1), P(.8, .7)], fill=(40, 44, 52, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .42), "?", font=f(.4), fill=GD, anchor="mm")
        d.text(P(.5, .86), "VERSIONI DIVERSE", font=f(.07), fill=PAP, anchor="mm")
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c101[k] = im
    return im


STEPS101 = {1: "1 · ACQUISTO · NOV. 1990", 2: "2 · PRESTITI DI UNA BANCA", 3: "3 · CONTABILI LICENZIATI", 4: "4 · CONTI NON PAGATI",
            5: "5 · FILM RINVIATI", 6: "6 · CAUSA · MARZO 1991", 7: "7 · LA BANCA PRENDE TUTTO"}

def studio101_img(n, W_=1400, H_=640):
    """SCENOGRAFIA PRINCIPALE: lo studio in pianta + la colonna dei debiti, che cresce capitolo dopo capitolo (schema generico)."""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fo = font(OSW, 30, 700); fs = font(COURR, 22); fb = font(OSW, 40, 700)
    d.rectangle([50, 80, 860, 580], fill=(64, 60, 56, 255), outline=INK, width=4)
    for j, (x, y) in enumerate(((90, 120), (360, 120), (630, 120))):
        d.rectangle([x, y, x + 200, y + 150], fill=(200, 188, 166, 255), outline=INK, width=3)
        d.text((x + 100, y + 75), f"TEATRO {j + 1}", font=fo, fill=INK, anchor="mm")
    d.rectangle([90, 320, 430, 450], fill=(120, 110, 100, 255), outline=INK, width=3); d.text((260, 385), "UFFICI E CONTABILITÀ", font=font(OSW, 26, 700), fill=PAP, anchor="mm")
    d.rectangle([490, 320, 830, 450], fill=(80, 76, 90, 255), outline=INK, width=3); d.text((660, 385), "ARCHIVIO DEI FILM", font=font(OSW, 26, 700), fill=PAP, anchor="mm")
    d.rectangle([400, 560, 520, 580], fill=GD); d.text((540, 540), "CANCELLO", font=fo, fill=PAP, anchor="lm")
    col = lambda k: RD if k == n else GD
    if n >= 3:
        d.rectangle([96, 420, 424, 446], fill=col(3)); d.text((260, 433), "MOLTI LICENZIATI", font=font(OSW, 20, 700), fill=INK, anchor="mm")
    if n >= 5:
        for x in (90, 360, 630):
            d.rectangle([x + 6, 236, x + 194, 264], fill=col(5)); d.text((x + 100, 250), "FERMO", font=font(OSW, 22, 700), fill=INK, anchor="mm")
    # colonna dei debiti
    d.rectangle([900, 80, 1360, 580], fill=(20, 18, 16, 255), outline=GD, width=3)
    d.text((1130, 110), "LA COLONNA DEI DEBITI", font=font(OSW, 30, 700), fill=GD, anchor="mm")
    hgt = min(1.0, 0.12 + 0.13 * n)
    d.rectangle([940, 560 - int(300 * hgt), 1020, 560], fill=(140, 40, 34, 255), outline=INK, width=2)
    for k_, t in STEPS101.items():
        if n >= k_: d.text((1040, 150 + 56 * k_ - 30), t, font=font(OSW, 24, 700), fill=col(k_), anchor="lm")
    if n >= 7:
        st = stamp_img("GIUGNO 1991", size=44, rot=-6); im.alpha_composite(st, (120, 470))
    d.text((20, 20), "LO STUDIO · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "pianta generica · non in scala · proporzioni indicative · fatti secondo le fonti citate", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


def route101_img(n, W_=1400, H_=640):
    """scenografia del percorso: da Orvieto a Hollywood e ritorno, tappe che si accendono"""
    stops = [("ORVIETO", "cameriere"), ("LONDRA", "cameriere"), ("SIRACUSA", "alberghi, calcio"), ("ITALIA", "giornali"),
             ("GINEVRA", "assicurazioni, soci"), ("LOS ANGELES", "la Cannon, poi la MGM"), ("PARIGI", "il tribunale"), ("ORVIETO", "il ritorno")]
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    xs = [110 + j * 168 for j in range(8)]
    d.line([(xs[0], 320), (xs[-1], 320)], fill=(80, 80, 86, 255), width=6)
    for j, (c, s) in enumerate(stops):
        on = j < n; hl = (j == n - 1)
        if on and j: d.line([(xs[j - 1], 320), (xs[j], 320)], fill=RD, width=8)
        d.ellipse([xs[j] - 22, 298, xs[j] + 22, 342], fill=(RD if hl else (GD if on else (90, 90, 96, 255))), outline=INK, width=3)
        y = 240 if j % 2 == 0 else 400
        d.text((xs[j], y), c, font=font(OSW, 30, 700), fill=(WHT if on else (110, 110, 116, 255)), anchor="mm")
        if on: d.text((xs[j], y + 40), s, font=font(COURR, 22), fill=PAP, anchor="mm")
    d.text((20, 20), "IL PERCORSO · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "tappe semplificate · non in scala · secondo le fonti citate", font=font(COURR, 22), fill=(170, 160, 140, 255), anchor="rs")
    return im


_prev_icon_101 = fx.icon
def _icon_101(name, size, color=None):
    if isinstance(name, str):
        m = spic101(name, size)
        if m is not None: return m
    return _prev_icon_101(name, size, color)
fx.icon = _icon_101
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_101
        except Exception: pass
