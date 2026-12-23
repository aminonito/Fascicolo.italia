# Elementi grafici del caso 083 (il polittico di Gand e il pannello dei Giusti Giudici, rubato nel 1934 e mai ritrovato).
# Tutto disegnato da codice: opere, luoghi e persone sono SCHEMI e SAGOME stilizzate. Nessuna riproduzione del dipinto, nessuna foto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "082-madoff"))
sys.path.insert(0, os.path.join(HERE, "..", "081-corona"))
sys.path.insert(0, os.path.join(HERE, "..", "080-diari"))
sys.path.insert(0, os.path.join(HERE, "..", "079-hatton"))
from g82 import *
import g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Gand": (3.72, 51.05), "Bruxelles": (4.35, 50.85), "Anversa": (4.40, 51.22), "Wetteren": (3.88, 51.0), "Dendermonde": (4.10, 51.03),
            "Parigi": (2.35, 48.86), "Berlino": (13.40, 52.52), "Pau": (-0.37, 43.30), "Roma": (12.5, 41.9), "Neuschwanstein": (10.75, 47.56),
            "Altaussee": (13.77, 47.64), "Aquisgrana": (6.08, 50.78), "Waterloo": (4.40, 50.71), "Lede": (3.98, 50.97)})

_c83 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
OAK = (150, 110, 64, 255); DOAK = (96, 66, 38, 255); GRN = (70, 120, 70, 255); SKY = (90, 120, 170, 255); STONE = (170, 164, 150, 255)
DARK = (30, 34, 40, 255); GREYP = (150, 150, 146, 255); SKIN = (210, 170, 140, 255); SUIT = (52, 56, 68, 255)

def _poly(d, P, lw, x0, y0, x1, y1, missing=False, hl=None, open_=True):
    """polittico schematico: 12 pannelli (8 interni + ante), quello in basso a sinistra = Giusti Giudici"""
    w = x1 - x0; h = y1 - y0
    d.rectangle([P(x0, y0), P(x1, y1)], fill=DOAK, outline=INK, width=lw)
    # registro superiore: 7 pannelli, inferiore: 5 pannelli (schema)
    top = [(0, .1), (.1, .2), (.2, .38), (.38, .62), (.62, .8), (.8, .9), (.9, 1)]
    bot = [(0, .2), (.2, .38), (.38, .62), (.62, .8), (.8, 1)]
    ym = y0 + h * .52
    for j, (a, b) in enumerate(top):
        col = (120, 40, 40, 255) if j == 3 else ((70, 80, 120, 255) if j in (2, 4) else (SKIN if j in (0, 6) else (110, 90, 60, 255)))
        d.rectangle([P(x0 + w * a + w * .01, y0 + h * .03), P(x0 + w * b - w * .01, ym - h * .02)], fill=col, outline=INK, width=max(1, lw // 2))
    for j, (a, b) in enumerate(bot):
        xa, xb = x0 + w * a + w * .01, x0 + w * b - w * .01
        if j == 0 and missing:
            d.rectangle([P(xa, ym + h * .02), P(xb, y1 - h * .04)], fill=(30, 28, 26, 255), outline=RD, width=lw * 2)
            d.text(P((xa + xb) / 2, (ym + y1) / 2), "?", font=font(OSW, max(8, int(P(0, h * .3)[1] - P(0, 0)[1])), 700), fill=RD, anchor="mm")
            continue
        col = GRN if j == 2 else (96, 130, 80, 255)
        d.rectangle([P(xa, ym + h * .02), P(xb, y1 - h * .04)], fill=col, outline=(RD if hl == j else INK), width=(lw * 2 if hl == j else max(1, lw // 2)))
        if j == 2:
            cx = (xa + xb) / 2; cy = (ym + y1) / 2
            d.ellipse([P(cx - w * .03, cy - h * .06), P(cx + w * .03, cy + h * .02)], fill=PAP)
            for r_ in range(6):
                a_ = math.radians(r_ * 60)
                d.line([P(cx, cy - h * .02), P(cx + w * .07 * math.cos(a_), cy - h * .02 + h * .12 * math.sin(a_))], fill=GD, width=max(1, lw // 2))

def _rider(d, P, lw, x, y, s, col):
    d.ellipse([P(x - s * .5, y - s * .2), P(x + s * .5, y + s * .2)], fill=col, outline=INK, width=lw)
    for dx in (-.35, -.15, .2, .38): d.line([P(x + s * dx, y + s * .15), P(x + s * dx, y + s * .5)], fill=INK, width=lw)
    d.polygon([P(x + s * .45, y - s * .1), P(x + s * .7, y - s * .45), P(x + s * .78, y - s * .3), P(x + s * .55, y + s * .05)], fill=col, outline=INK)
    d.rectangle([P(x - s * .12, y - s * .62), P(x + s * .12, y - s * .15)], fill=(150, 40, 40, 255), outline=INK, width=lw)
    d.ellipse([P(x - s * .1, y - s * .82), P(x + s * .1, y - s * .62)], fill=SKIN, outline=INK, width=lw)
    d.rectangle([P(x - s * .12, y - s * .9), P(x + s * .12, y - s * .8)], fill=(40, 40, 60, 255))

def _cath(d, P, lw, x, base, s):
    d.rectangle([P(x - s * .42, base - s * .45), P(x + s * .42, base)], fill=STONE, outline=INK, width=lw)
    d.rectangle([P(x - s * .14, base - s * .95), P(x + s * .14, base - s * .45)], fill=STONE, outline=INK, width=lw)
    d.polygon([P(x - s * .14, base - s * .95), P(x, base - s * 1.1), P(x + s * .14, base - s * .95)], fill=(120, 116, 106, 255), outline=INK)
    for k in (-.3, -.15, .15, .3): d.chord([P(x + s * k - s * .05, base - s * .38), P(x + s * k + s * .05, base - s * .2)], 180, 360, fill=SKY)
    d.rectangle([P(x + s * k - s * .05, base - s * .29), P(x + s * k + s * .05, base - s * .12)], fill=SKY) if False else None
    d.chord([P(x - s * .07, base - s * .22), P(x + s * .07, base)], 180, 360, fill=DOAK)
    d.rectangle([P(x - s * .07, base - s * .11), P(x + s * .07, base)], fill=DOAK)
    d.ellipse([P(x - s * .06, base - s * .82), P(x + s * .06, base - s * .7)], fill=PAP, outline=INK, width=lw)

def _man(d, P, lw, cx, base, h, body=SUIT, hair=(80, 70, 60, 255)):
    r = h * .13
    d.ellipse([P(cx - r, base - h), P(cx + r, base - h + 2 * r)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(cx - r, base - h - r * .1), P(cx + r, base - h + r * 1.1)], 180, 360, fill=hair)
    d.rounded_rectangle([P(cx - h * .24, base - h + 2.2 * r), P(cx + h * .24, base)], radius=int(h * 40), fill=body, outline=INK, width=lw)

def spic83(name, size):
    k = (name, size)
    if k in _c83: return _c83[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    fm = lambda r: font(COURR, max(8, int(S * r)))
    lab = None
    if name == "poly83":
        _poly(d, P, lw, .06, .18, .94, .78); lab = "IL POLITTICO · SCHEMA"
    elif name == "versions83":
        for j, x in enumerate([.3, .5, .7]):
            d.rectangle([P(x - .14, .2 + j * .04), P(x + .14, .7 + j * .04)], fill=PAP, outline=INK, width=lw)
            for q in range(4): d.line([P(x - .1, .3 + j * .04 + q * .08), P(x + .1, .3 + j * .04 + q * .08)], fill=(120, 110, 90, 255), width=lw)
        d.text(P(.5, .84), "?", font=f(.14), fill=RD, anchor="mm")
        lab = "VERSIONI DISCORDANTI"
    elif name == "door83b":
        d.rectangle([P(.28, .12), P(.72, .86)], fill=DOAK, outline=INK, width=lw * 2)
        d.line([P(.5, .12), P(.5, .86)], fill=INK, width=lw)
        d.rectangle([P(.54, .46), P(.64, .58)], fill=GD, outline=INK, width=lw)
        lab = "PORTA DELLA CAPPELLA"
    elif name == "de83":
        d.rectangle([P(.16, .26), P(.84, .7)], fill=(60, 64, 72, 255), outline=PAP, width=lw * 2)
        d.text(P(.5, .48), "GERMANIA", font=f(.1), fill=PAP, anchor="mm")
        lab = "SCHEMA"
    elif name == "poly83_x":
        _poly(d, P, lw, .06, .18, .94, .78, missing=True); lab = "UN PANNELLO MANCA"
    elif name == "poly83_hl":
        _poly(d, P, lw, .06, .18, .94, .78, hl=0); lab = "IN BASSO A SINISTRA"
    elif name == "poly83_closed":
        d.rectangle([P(.28, .14), P(.72, .8)], fill=GREYP, outline=INK, width=lw * 2)
        d.line([P(.5, .14), P(.5, .8)], fill=INK, width=lw * 2)
        for (a, b) in [(.18, .42), (.44, .78)]:
            d.line([P(.28, b), P(.72, b)], fill=INK, width=lw)
        for x in (.39, .61):
            d.ellipse([P(x - .04, .5), P(x + .04, .58)], fill=(200, 200, 196, 255), outline=INK, width=lw)
            d.rectangle([P(x - .05, .58), P(x + .05, .76)], fill=(200, 200, 196, 255), outline=INK, width=lw)
        lab = "ANTE CHIUSE · SCHEMA"
    elif name == "judges83":
        d.rectangle([P(.18, .1), P(.82, .86)], fill=(96, 130, 80, 255), outline=GD, width=lw * 3)
        d.rectangle([P(.2, .12), P(.8, .36)], fill=SKY)
        for j, (x, y, c) in enumerate([(.34, .62, (210, 200, 190, 255)), (.52, .66, (120, 80, 50, 255)), (.66, .6, (80, 70, 60, 255))]):
            _rider(d, P, lw, x, y, .2, c)
        lab = "I GIUSTI GIUDICI · SCHEMA"
    elif name == "baptist83":
        d.rectangle([P(.24, .1), P(.76, .86)], fill=GREYP, outline=INK, width=lw * 2)
        d.rectangle([P(.32, .2), P(.68, .8)], fill=(176, 176, 172, 255))
        d.ellipse([P(.44, .24), P(.56, .36)], fill=(206, 206, 202, 255), outline=INK, width=lw)
        d.polygon([P(.4, .36), P(.6, .36), P(.64, .78), P(.36, .78)], fill=(196, 196, 192, 255), outline=INK)
        d.ellipse([P(.46, .44), P(.56, .52)], fill=PAP, outline=INK, width=lw)
        lab = "SAN GIOVANNI · GRISAGLIA"
    elif name == "split83":
        d.polygon([P(.16, .2), P(.48, .14), P(.48, .84), P(.16, .9)], fill=(96, 130, 80, 255), outline=INK, width=lw)
        d.polygon([P(.52, .14), P(.84, .2), P(.84, .9), P(.52, .84)], fill=GREYP, outline=INK, width=lw)
        for y in (.3, .5, .7):
            d.line([P(.46, y), P(.54, y)], fill=RD, width=lw * 2)
        d.text(P(.32, .52), "FRONTE", font=f(.05), fill=PAP, anchor="mm"); d.text(P(.68, .52), "RETRO", font=f(.05), fill=INK, anchor="mm")
        lab = "UN PANNELLO, DUE FACCE"
    elif name == "cath83":
        _cath(d, P, lw, .5, .86, .72); lab = "CATTEDRALE DI SAN BAVONE"
    elif name == "chapel83":
        d.rectangle([P(.1, .12), P(.9, .86)], fill=(60, 56, 52, 255), outline=INK, width=lw)
        d.chord([P(.2, .14), P(.8, .6)], 180, 360, fill=(80, 74, 66, 255))
        _poly(d, P, max(1, lw // 2), .26, .36, .74, .68)
        d.rectangle([P(.36, .7), P(.64, .78)], fill=STONE, outline=INK, width=lw)
        lab = "LA CAPPELLA VIJD · SCHEMA"
    elif name == "door83":
        d.rectangle([P(.28, .12), P(.72, .86)], fill=DOAK, outline=INK, width=lw * 2)
        d.line([P(.5, .12), P(.5, .86)], fill=INK, width=lw)
        d.rectangle([P(.54, .46), P(.64, .58)], fill=GD, outline=INK, width=lw)
        d.line([P(.52, .4), P(.68, .66)], fill=RD, width=lw * 3); d.line([P(.68, .4), P(.52, .66)], fill=RD, width=lw * 3)
        lab = "SERRATURA FORZATA"
    elif name == "hinge83":
        d.rectangle([P(.16, .2), P(.6, .82)], fill=OAK, outline=INK, width=lw * 2)
        for y in (.3, .7):
            d.rectangle([P(.56, y - .04), P(.74, y + .04)], fill=(110, 110, 116, 255), outline=INK, width=lw)
            d.ellipse([P(.76, y - .03), P(.84, y + .05)], fill=(110, 110, 116, 255), outline=INK, width=lw)
        lab = "CERNIERE SMONTATE"
    elif name == "note83":
        d.rectangle([P(.18, .2), P(.82, .74)], fill=PAP, outline=INK, width=lw)
        for j, t in enumerate(["PRESO ALLA", "GERMANIA DAL", "TRATTATO DI", "VERSAILLES"]):
            d.text(P(.5, .3 + j * .11), t, font=fm(.055), fill=INK, anchor="mm")
        lab = "IL BIGLIETTO · RICOSTRUZIONE"
    elif name == "cheese83":
        d.polygon([P(.2, .6), P(.8, .42), P(.8, .7), P(.2, .84)], fill=GD, outline=INK, width=lw)
        d.polygon([P(.2, .6), P(.8, .42), P(.66, .36)], fill=(240, 210, 100, 255), outline=INK)
        for (x, y) in [(.36, .7), (.56, .64), (.7, .58), (.46, .76)]: d.ellipse([P(x - .03, y - .03), P(x + .03, y + .03)], fill=(190, 140, 40, 255))
        lab = "IL TESTIMONE DEL FORMAGGIO"
    elif name == "sheet83":
        d.polygon([P(.3, .3), P(.7, .26), P(.74, .7), P(.32, .74)], fill=(20, 20, 22, 255), outline=(90, 90, 96, 255), width=lw)
        for x in (.26, .78):
            d.ellipse([P(x - .05, .3), P(x + .05, .4)], fill=SKIN, outline=INK, width=lw)
            d.rectangle([P(x - .06, .4), P(x + .06, .8)], fill=SUIT, outline=INK, width=lw)
        lab = "2 UOMINI E UN TELO NERO"
    elif name == "dua83":
        d.rectangle([P(.2, .12), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        for j in range(7): d.line([P(.26, .22 + j * .07), P(.74, .22 + j * .07)], fill=(120, 110, 90, 255), width=lw)
        d.text(P(.5, .74), "D.U.A.", font=f(.1), fill=RD, anchor="mm")
        lab = "LETTERA DI RISCATTO · RICOSTR."
    elif name == "million83":
        for j in range(4):
            d.rectangle([P(.2 + j * .03, .5 - j * .08), P(.74 + j * .03, .7 - j * .08)], fill=(150, 170, 140, 255), outline=INK, width=lw)
        d.text(P(.5, .82), "1.000.000 FRANCHI", font=f(.065), fill=GD, anchor="mm")
        lab = None
    elif name == "bishop83":
        _man(d, P, lw, .5, .86, .62, body=(120, 40, 60, 255), hair=(200, 200, 205, 255))
        d.polygon([P(.42, .26), P(.5, .1), P(.58, .26)], fill=PAP, outline=INK)
        lab = "IL VESCOVO DI GAND · SAGOMA"
    elif name == "priest83":
        _man(d, P, lw, .5, .86, .64, body=(28, 28, 30, 255), hair=(110, 100, 90, 255))
        d.rectangle([P(.47, .38), P(.53, .42)], fill=PAP)
        lab = "IL PARROCO · SAGOMA"
    elif name == "lugg83":
        d.rectangle([P(.1, .2), P(.9, .78)], fill=(90, 70, 52, 255), outline=INK, width=lw)
        for r_ in range(2):
            for c_ in range(4): d.rectangle([P(.14 + c_ * .19, .26 + r_ * .25), P(.3 + c_ * .19, .46 + r_ * .25)], fill=(120, 96, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .6), P(.62, .82)], fill=(196, 170, 120, 255), outline=INK, width=lw)
        d.text(P(.5, .14), "DEPOSITO BAGAGLI", font=f(.05), fill=PAP, anchor="mm")
        lab = "STAZIONE · SCHEMA"
    elif name == "torn83":
        d.polygon([P(.2, .2), P(.5, .2), P(.46, .32), P(.52, .44), P(.45, .56), P(.51, .7), P(.48, .82), P(.2, .82)], fill=PAP, outline=INK)
        d.polygon([P(.56, .2), P(.84, .2), P(.84, .82), P(.54, .82), P(.57, .7), P(.51, .56), P(.58, .44), P(.52, .32)], fill=(222, 212, 186, 255), outline=INK)
        for j in range(6):
            d.line([P(.24, .3 + j * .08), P(.42, .3 + j * .08)], fill=(120, 110, 90, 255), width=lw)
            d.line([P(.6, .3 + j * .08), P(.8, .3 + j * .08)], fill=(120, 110, 90, 255), width=lw)
        lab = "LE DUE META DEL GIORNALE"
    elif name == "parcel83":
        d.rectangle([P(.24, .34), P(.76, .74)], fill=(196, 160, 104, 255), outline=INK, width=lw * 2)
        d.line([P(.5, .34), P(.5, .74)], fill=RD, width=lw * 2); d.line([P(.24, .54), P(.76, .54)], fill=RD, width=lw * 2)
        d.text(P(.5, .86), "25.000 FRANCHI", font=f(.06), fill=GD, anchor="mm")
        lab = None
    elif name == "speech83":
        d.rectangle([P(.34, .5), P(.66, .84)], fill=DOAK, outline=INK, width=lw)
        _man(d, P, lw, .5, .56, .4)
        for j in range(5): d.ellipse([P(.1 + j * .18, .8), P(.18 + j * .18, .88)], fill=(90, 90, 96, 255))
        lab = "UN COMIZIO · NOVEMBRE 1934"
    elif name == "goed83":
        _man(d, P, lw, .5, .86, .74, body=(60, 64, 76, 255), hair=(150, 150, 150, 255))
        d.ellipse([P(.42, .24), P(.48, .28)], outline=INK, width=lw); d.ellipse([P(.52, .24), P(.58, .28)], outline=INK, width=lw)
        lab = "ARSENE GOEDERTIER · SAGOMA"
    elif name == "lawyer83":
        _man(d, P, lw, .5, .86, .7, body=(30, 30, 40, 255), hair=(60, 50, 40, 255))
        d.rectangle([P(.62, .56), P(.86, .74)], fill=(120, 80, 50, 255), outline=INK, width=lw)
        lab = "L'AVVOCATO · SAGOMA"
    elif name == "drawer83":
        d.rectangle([P(.14, .3), P(.86, .82)], fill=OAK, outline=INK, width=lw * 2)
        d.rectangle([P(.14, .22), P(.86, .3)], fill=DOAK, outline=INK, width=lw)
        for j in range(2):
            d.rectangle([P(.5, .36 + j * .22), P(.82, .54 + j * .22)], fill=(170, 126, 76, 255), outline=INK, width=lw)
            d.ellipse([P(.64, .43 + j * .22), P(.68, .47 + j * .22)], fill=GD)
        d.rectangle([P(.56, .62), P(.92, .7)], fill=PAP, outline=INK, width=lw)
        lab = "IL CASSETTO A DESTRA"
    elif name == "carbon83":
        for j in range(4):
            d.rectangle([P(.2 + j * .05, .16 + j * .05), P(.66 + j * .05, .74 + j * .05)], fill=((60, 60, 90, 255) if j % 2 else PAP), outline=INK, width=lw)
        d.text(P(.58, .62), "COPIE", font=f(.07), fill=RD, anchor="mm")
        lab = "COPIE DELLE LETTERE"
    elif name == "lastletter83":
        d.rectangle([P(.22, .12), P(.78, .82)], fill=PAP, outline=INK, width=lw)
        for j in range(6): d.line([P(.28, .22 + j * .08), P(.72, .22 + j * .08)], fill=(120, 110, 90, 255), width=lw)
        d.text(P(.5, .74), "MAI SPEDITA", font=f(.07), fill=RD, anchor="mm")
        lab = "L'ULTIMA LETTERA · RICOSTR."
    elif name == "eye83":
        d.ellipse([P(.18, .34), P(.82, .66)], fill=PAP, outline=INK, width=lw * 2)
        d.ellipse([P(.4, .38), P(.6, .62)], fill=SKY, outline=INK, width=lw)
        d.ellipse([P(.46, .45), P(.54, .55)], fill=INK)
        d.line([P(.2, .7), P(.8, .3)], fill=RD, width=lw * 3)
        lab = "VISTA DEBOLE?"
    elif name == "copy83":
        d.rectangle([P(.22, .12), P(.78, .74)], fill=(96, 130, 80, 255), outline=GD, width=lw * 3)
        for j, (x, y, c) in enumerate([(.38, .5, (210, 200, 190, 255)), (.6, .52, (120, 80, 50, 255))]):
            _rider(d, P, lw, x, y, .16, c)
        d.text(P(.5, .84), "COPIA", font=f(.09), fill=GD, anchor="mm")
        lab = None
    elif name == "xray83":
        d.rectangle([P(.1, .16), P(.9, .82)], fill=(20, 30, 50, 255), outline=(120, 170, 220, 255), width=lw)
        for j in range(8): d.line([P(.1, .24 + j * .07), P(.9, .24 + j * .07)], fill=(40, 70, 110, 255), width=lw)
        d.arc([P(.3, .3), P(.7, .7)], 0, 360, fill=(140, 200, 240, 255), width=lw * 2)
        d.line([P(.5, .2), P(.5, .8)], fill=(140, 200, 240, 255), width=lw)
        lab = "PAVIMENTO AI RAGGI X"
    elif name == "square83":
        for r_ in range(6):
            for c_ in range(7):
                x = .12 + c_ * .11 + (.055 if r_ % 2 else 0); y = .2 + r_ * .1
                d.rounded_rectangle([P(x, y), P(x + .1, y + .09)], radius=int(S * .02), fill=STONE, outline=INK, width=max(1, lw // 2))
        d.ellipse([P(.38, .44), P(.62, .66)], fill=(110, 80, 50, 255), outline=INK, width=lw)
        lab = "SCAVO IN PIAZZA · 2019"
    elif name == "joseph83":
        _man(d, P, lw, .5, .86, .7, body=(240, 236, 226, 255), hair=(230, 230, 230, 255))
        d.polygon([P(.4, .18), P(.44, .1), P(.5, .16), P(.56, .1), P(.6, .18)], fill=GD, outline=INK)
        lab = "GIUSEPPE II · SAGOMA"
    elif name == "adameve83":
        for x in (.34, .66):
            d.rectangle([P(x - .12, .14), P(x + .12, .84)], fill=(60, 56, 52, 255), outline=INK, width=lw)
            d.ellipse([P(x - .04, .22), P(x + .04, .3)], fill=SKIN)
            d.rectangle([P(x - .05, .3), P(x + .05, .7)], fill=SKIN)
            d.ellipse([P(x - .05, .44), P(x + .05, .54)], fill=GRN)
        lab = "ADAMO ED EVA · SCHEMA"
    elif name == "iconoclast83":
        _cath(d, P, lw, .5, .86, .6)
        for j in range(3): d.line([P(.48, .22 - j * .0), P(.48, .5)], fill=INK, width=lw)
        d.rectangle([P(.44, .12), P(.54, .2)], fill=OAK, outline=INK, width=lw)
        lab = "1566 · NASCOSTO NELLA TORRE"
    elif name == "fire83":
        for j, (x, h) in enumerate([(.3, .4), (.5, .55), (.7, .38)]):
            d.polygon([P(x - .12, .84), P(x, .84 - h), P(x + .12, .84)], fill=((230, 120, 40, 255) if j % 2 else (220, 70, 40, 255)))
        lab = "1822 · L'INCENDIO"
    elif name == "pawn83":
        d.rectangle([P(.2, .2), P(.8, .78)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .3), "PEGNO", font=f(.08), fill=RD, anchor="mm")
        for j in range(4): d.line([P(.26, .42 + j * .08), P(.74, .42 + j * .08)], fill=(120, 110, 90, 255), width=lw)
        lab = "LE ANTE DATE IN PEGNO"
    elif name == "berlin83":
        for x in [.2, .34, .48, .62, .76]: d.rectangle([P(x, .38), P(x + .05, .74)], fill=PAP, outline=INK, width=lw)
        d.polygon([P(.14, .38), P(.5, .18), P(.86, .38)], fill=STONE, outline=INK)
        d.rectangle([P(.12, .74), P(.88, .8)], fill=STONE, outline=INK, width=lw)
        lab = "MUSEO DI BERLINO · SCHEMA"
    elif name == "versailles83":
        d.rectangle([P(.2, .12), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .22), "TRATTATO", font=f(.07), fill=INK, anchor="mm"); d.text(P(.5, .32), "DI VERSAILLES · 1919", font=f(.05), fill=INK, anchor="mm")
        for j in range(4): d.line([P(.26, .44 + j * .07), P(.74, .44 + j * .07)], fill=(120, 110, 90, 255), width=lw)
        d.ellipse([P(.56, .66), P(.72, .8)], fill=RD)
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "wall83":
        for r_ in range(7):
            for c_ in range(5):
                x = .1 + c_ * .17 + (.085 if r_ % 2 else 0); y = .14 + r_ * .1
                d.rectangle([P(x, y), P(x + .16, y + .09)], fill=(150, 70, 56, 255), outline=(90, 40, 30, 255), width=max(1, lw // 2))
        d.rectangle([P(.34, .36), P(.66, .64)], fill=OAK, outline=GD, width=lw * 2)
        lab = "NASCOSTO DAI TEDESCHI"
    elif name == "vatican83":
        d.chord([P(.28, .18), P(.72, .62)], 180, 360, fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.24, .4), P(.76, .8)], fill=STONE, outline=INK, width=lw)
        for x in [.3, .42, .54, .66]: d.rectangle([P(x, .46), P(x + .04, .78)], fill=PAP)
        d.line([P(.5, .06), P(.5, .18)], fill=GD, width=lw * 2); d.line([P(.46, .1), P(.54, .1)], fill=GD, width=lw * 2)
        lab = "META: IL VATICANO"
    elif name == "pau83":
        d.polygon([P(.06, .8), P(.3, .3), P(.5, .6), P(.68, .22), P(.94, .8)], fill=(120, 130, 140, 255), outline=INK)
        d.polygon([P(.24, .42), P(.3, .3), P(.36, .42)], fill=PAP); d.polygon([P(.62, .34), P(.68, .22), P(.74, .34)], fill=PAP)
        d.rectangle([P(.36, .62), P(.64, .84)], fill=STONE, outline=INK, width=lw)
        lab = "PAU · PIRENEI · SCHEMA"
    elif name == "castle83":
        for (x, h) in [(.3, .5), (.5, .66), (.7, .46)]:
            d.rectangle([P(x - .07, .84 - h), P(x + .07, .84)], fill=(220, 216, 206, 255), outline=INK, width=lw)
            d.polygon([P(x - .09, .84 - h), P(x, .84 - h - .14), P(x + .09, .84 - h)], fill=(70, 90, 130, 255), outline=INK)
        lab = "NEUSCHWANSTEIN · SCHEMA"
    elif name == "mine83":
        d.rectangle([P(.06, .1), P(.94, .86)], fill=(70, 60, 52, 255))
        d.chord([P(.2, .26), P(.8, .96)], 180, 360, fill=(30, 26, 24, 255))
        d.rectangle([P(.2, .61), P(.8, .86)], fill=(30, 26, 24, 255))
        for j in range(3): d.rectangle([P(.28 + j * .16, .64), P(.4 + j * .16, .82)], fill=(170, 130, 80, 255), outline=INK, width=lw)
        lab = "MINIERA DI SALE · ALTAUSSEE"
    elif name == "bomb83":
        d.rectangle([P(.3, .4), P(.7, .76)], fill=(170, 130, 80, 255), outline=INK, width=lw)
        d.line([P(.5, .4), P(.62, .2)], fill=INK, width=lw * 2)
        d.ellipse([P(.6, .14), P(.7, .24)], fill=(240, 180, 40, 255))
        d.text(P(.5, .58), "!", font=f(.2), fill=RD, anchor="mm")
        lab = "MINACCIA DI FAR SALTARE TUTTO"
    elif name == "mmen83":
        for x in (.32, .68):
            _man(d, P, lw, x, .86, .6, body=(110, 110, 70, 255), hair=(90, 100, 60, 255))
        d.rectangle([P(.42, .62), P(.58, .82)], fill=(170, 130, 80, 255), outline=INK, width=lw)
        lab = "I «MONUMENTS MEN» · SAGOME"
    elif name == "lab83":
        d.rectangle([P(.14, .2), P(.62, .74)], fill=(96, 130, 80, 255), outline=GD, width=lw * 2)
        d.line([P(.7, .2), P(.7, .78)], fill=INK, width=lw * 2); d.ellipse([P(.64, .14), P(.78, .26)], fill=PAP, outline=INK, width=lw)
        d.line([P(.7, .26), P(.56, .46)], fill=INK, width=lw * 2)
        d.ellipse([P(.5, .42), P(.6, .52)], fill=(200, 230, 255, 255), outline=INK, width=lw)
        lab = "IL RESTAURO · SCHEMA"
    elif name == "lamb83":
        d.ellipse([P(.26, .36), P(.7, .7)], fill=PAP, outline=INK, width=lw * 2)
        d.ellipse([P(.6, .26), P(.82, .5)], fill=PAP, outline=INK, width=lw * 2)
        for x in (.34, .44, .56, .64): d.line([P(x, .66), P(x, .84)], fill=INK, width=lw * 2)
        for r_ in range(8):
            a_ = math.radians(r_ * 45); d.line([P(.71 + .09 * math.cos(a_), .38 + .09 * math.sin(a_)), P(.71 + .16 * math.cos(a_), .38 + .16 * math.sin(a_))], fill=GD, width=lw)
        lab = "L'AGNELLO · SCHEMA"
    elif name == "glass83":
        d.rectangle([P(.12, .16), P(.88, .8)], fill=(150, 190, 220, 90), outline=(180, 220, 240, 255), width=lw * 2)
        _poly(d, P, max(1, lw // 2), .2, .3, .8, .7)
        d.line([P(.2, .2), P(.4, .3)], fill=(240, 250, 255, 200), width=lw)
        lab = "DIETRO IL VETRO · OGGI"
    elif name == "detective83":
        _man(d, P, lw, .44, .86, .7, body=(80, 70, 56, 255), hair=(40, 40, 40, 255))
        d.ellipse([P(.6, .4), P(.78, .58)], outline=INK, width=lw * 2); d.line([P(.62, .56), P(.54, .66)], fill=INK, width=lw * 2)
        lab = "UN INVESTIGATORE · SAGOMA"
    elif name == "folder83":
        d.rectangle([P(.16, .24), P(.84, .8)], fill=(196, 160, 104, 255), outline=INK, width=lw)
        d.rectangle([P(.16, .18), P(.4, .26)], fill=(196, 160, 104, 255), outline=INK, width=lw)
        d.text(P(.5, .5), "MUTUALITÀ", font=f(.07), fill=INK, anchor="mm")
        lab = "LA CARTELLA · RICOSTRUZIONE"
    elif name == "letters13":
        for j in range(13):
            x = .12 + (j % 5) * .16; y = .14 + (j // 5) * .24
            d.rectangle([P(x, y), P(x + .12, y + .18)], fill=(PAP if j < 12 else (240, 200, 190, 255)), outline=(RD if j == 12 else INK), width=lw)
        lab = "12 + 1 LETTERE"
    elif name == "cops83":
        d.rectangle([P(.2, .3), P(.8, .8)], fill=(120, 120, 120, 255), outline=INK, width=lw)
        d.text(P(.5, .5), "?", font=f(.3), fill=GD, anchor="mm")
        lab = "TEORIE · SCHEMA"
    elif name == "carab83":
        d.ellipse([P(.24, .16), P(.76, .68)], fill=(30, 40, 70, 255), outline=GD, width=lw * 2)
        d.ellipse([P(.4, .32), P(.6, .52)], fill=GD)
        d.text(P(.5, .8), "TUTELA DEL PATRIMONIO", font=f(.05), fill=GD, anchor="mm")
        lab = None
    elif name == "database83":
        for j in range(3):
            d.ellipse([P(.26, .2 + j * .18), P(.74, .32 + j * .18)], fill=(70, 90, 130, 255), outline=INK, width=lw)
            d.rectangle([P(.26, .26 + j * .18), P(.74, .32 + j * .18)], fill=(70, 90, 130, 255))
        d.text(P(.5, .86), "OPERE RUBATE", font=f(.06), fill=PAP, anchor="mm")
        lab = None
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c83[k] = out
    return out

_prev_icon_83 = fx.icon
def _icon_83(name, size, color=None):
    if isinstance(name, str):
        m = spic83(name, size)
        if m is not None: return m
    return _prev_icon_83(name, size, color)
fx.icon = _icon_83
for _m in (g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_83
    except Exception: pass

def cover_folder83(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 83, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 083", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "I GIUSTI\nGIUDICI", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "GAND · 1934", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

# ---------------- SCENOGRAFIA PRINCIPALE: la cappella Vijd nella notte del furto (pianta semplificata), che si riempie scena dopo scena
PSTEPS = [
    ("LA CAPPELLA VIJD · 1934 · PIANTA SEMPLIFICATA", "schema non in scala · disposizione indicativa"),
    ("NOTTE TRA IL 10 E L'11 APRILE 1934", "la cattedrale è chiusa e vuota"),
    ("QUALCUNO ENTRA NELLA CAPPELLA", "percorso ipotetico · ricostruzione"),
    ("MATTINA DELL'11 APRILE: LA SCOPERTA", "il sagrestano trova la serratura forzata"),
    ("DI FRONTE: UN ALTRO FURTO", "una bottega di formaggi · secondo più fonti"),
    ("2 UOMINI CON UN PACCO E UN TELO NERO", "secondo il testimone · non verificato"),
]
_plan = {}
def plan83_img(n):
    if n in _plan: return _plan[n]
    tit, note = PSTEPS[n]
    W_, H_ = 1500, 820
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fs = font(COURR, 22); fl = font(OSW, 28, 700); fb = font(OSW, 36, 700)
    d.text((50, 46), tit, font=fb, fill=GD, anchor="lm")
    d.text((50, 92), note, font=fs, fill=(200, 190, 170, 255), anchor="lm")
    # navata e cappella
    d.rectangle([80, 150, 1000, 700], fill=(58, 60, 66, 255), outline=(170, 164, 150, 255), width=4)
    d.text((300, 680), "NAVATA · CATTEDRALE DI SAN BAVONE", font=fl, fill=(170, 164, 150, 255), anchor="ms")
    if n >= 1:
        ov = Image.new("RGBA", (920, 550), (0, 0, 40, 90)); im.alpha_composite(ov, (80, 150))
        d.ellipse([920, 560, 970, 610], fill=(230, 230, 200, 255)); d.ellipse([935, 552, 985, 602], fill=(46, 48, 62, 255))
    d.rectangle([560, 190, 960, 470], fill=(74, 70, 64, 255), outline=(200, 190, 170, 255), width=4)
    d.text((760, 220), "CAPPELLA VIJD", font=fl, fill=PAP, anchor="mm")
    # polittico
    pw = Image.new("RGBA", (300, 150), (0, 0, 0, 0)); pd = ImageDraw.Draw(pw)
    _poly(pd, lambda a, b: (a * 300, b * 150 * 2), 2, .02, .02, .98, .48, missing=(n >= 3))
    im.alpha_composite(pw, (610, 250))
    # porta con serratura
    d.rectangle([700, 462, 820, 478], fill=(150, 110, 64, 255), outline=INK)
    d.ellipse([750, 458, 770, 482], fill=(GD if n < 3 else RD))
    if n >= 3:
        d.line([738, 448, 782, 492], fill=RD, width=6); d.line([782, 448, 738, 492], fill=RD, width=6)
        d.text((880, 500), "FORZATA", font=fl, fill=RD, anchor="lm")
    # uscita e strada
    d.rectangle([80, 720, 1420, 790], fill=(70, 70, 74, 255))
    d.text((1180, 755), "STRADA", font=fl, fill=PAP, anchor="mm")
    d.rectangle([40, 560, 90, 640], fill=(150, 110, 64, 255), outline=INK)
    if n >= 2:
        pts = [(110, 600), (400, 600), (760, 520), (760, 400)]
        for p, q in zip(pts, pts[1:]):
            for t in range(0, 100, 12):
                x0 = p[0] + (q[0] - p[0]) * t / 100; y0 = p[1] + (q[1] - p[1]) * t / 100
                x1 = p[0] + (q[0] - p[0]) * (t + 6) / 100; y1 = p[1] + (q[1] - p[1]) * (t + 6) / 100
                d.line([x0, y0, x1, y1], fill=RD, width=6)
    if n >= 3:
        d.ellipse([400, 470, 440, 510], fill=SKIN, outline=INK, width=2); d.rectangle([396, 510, 444, 580], fill=(70, 60, 50, 255))
        d.text((420, 600), "SAGRESTANO", font=font(OSW, 22, 700), fill=PAP, anchor="mt")
    if n >= 4:
        d.rectangle([1080, 200, 1420, 440], fill=(90, 70, 52, 255), outline=PAP, width=3)
        d.text((1250, 240), "BOTTEGA", font=fl, fill=PAP, anchor="mm")
        ic = spic83("cheese83", 150).copy(); ic = ic.crop((0, 0, 150, 130)); im.alpha_composite(ic, (1175, 270))
        d.text((1250, 470), "UN ALTRO FURTO", font=fl, fill=GD, anchor="mm")
    if n >= 5:
        for x in (300, 360):
            d.ellipse([x - 16, 736, x + 16, 768], fill=SKIN, outline=INK)
        d.rectangle([270, 700, 390, 730], fill=(10, 10, 12, 255), outline=(120, 120, 120, 255), width=2)
        d.line([1080, 440, 400, 720], fill=GD, width=3)
        d.text((700, 640), "VISTI DAL TESTIMONE?", font=font(OSW, 26, 700), fill=GD, anchor="mm")
    d.text((W_ - 20, H_ - 12), "schema semplificato · non in scala · ricostruzione a scopo divulgativo", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    _plan[n] = im
    return im
