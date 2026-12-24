# Elementi grafici del caso 084 (la scomparsa di Agatha Christie, 3-14 dicembre 1926).
# Tutto disegnato da codice: persone, luoghi e oggetti sono SAGOME e SCHEMI stilizzati. Nessuna foto, nessuna copertina reale, nessun personaggio dei romanzi disegnato.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("083-gand", "082-madoff", "081-corona", "080-diari", "079-hatton", "042-cupido"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g83 import *
import g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Sunningdale": (-0.63, 51.39), "Newlands Corner": (-0.50, 51.23), "Guildford": (-0.57, 51.24), "Londra": (-0.13, 51.51),
            "Harrogate": (-1.54, 53.99), "Torquay": (-3.53, 50.46), "Edimburgo": (-3.19, 55.95), "Godalming": (-0.61, 51.19),
            "York": (-1.08, 53.96), "Leeds": (-1.55, 53.80), "Cholsey": (-1.16, 51.57)})

_c84 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
SKIN = (210, 170, 140, 255); SUIT = (52, 56, 68, 255); GRN = (70, 120, 70, 255); DGR = (40, 80, 50, 255)
CHALK = (226, 222, 206, 255); CAR = (40, 60, 90, 255); FUR = (120, 90, 64, 255); SKY = (90, 120, 170, 255); BRICK = (150, 80, 60, 255)

def _woman(d, P, lw, cx, base, h, coat=(110, 60, 70, 255), hat=(60, 40, 50, 255), q=False):
    r = h * .12
    d.polygon([P(cx - h * .26, base), P(cx - h * .14, base - h + 2.3 * r), P(cx + h * .14, base - h + 2.3 * r), P(cx + h * .26, base)], fill=coat, outline=INK)
    d.ellipse([P(cx - r, base - h + .2 * r), P(cx + r, base - h + 2.2 * r)], fill=SKIN, outline=INK, width=lw)
    d.chord([P(cx - r * 1.25, base - h - r * .2), P(cx + r * 1.25, base - h + r * 1.6)], 180, 360, fill=hat, outline=INK)
    d.line([P(cx - r * 1.35, base - h + r * .7), P(cx + r * 1.35, base - h + r * .7)], fill=hat, width=lw * 2)
    if q:
        d.text(P(cx, base - h * 1.12), "?", font=font(OSW, max(8, int(P(0, h * .3)[1])), 700), fill=RD, anchor="mm")

def _man(d, P, lw, cx, base, h, body=SUIT, cap=None):
    r = h * .12
    d.rounded_rectangle([P(cx - h * .22, base - h + 2.2 * r), P(cx + h * .22, base)], radius=int(P(0, h * .05)[1]) + 1, fill=body, outline=INK, width=lw)
    d.ellipse([P(cx - r, base - h), P(cx + r, base - h + 2 * r)], fill=SKIN, outline=INK, width=lw)
    d.line([P(cx - r * .45, base - h + 1.45 * r), P(cx + r * .45, base - h + 1.45 * r)], fill=(70, 50, 40, 255), width=lw)
    if cap:
        d.rectangle([P(cx - r * 1.1, base - h - r * .1), P(cx + r * 1.1, base - h + r * .5)], fill=cap, outline=INK)

def _car(d, P, lw, x0, y0, w, lights=True, tilt=0):
    # auto anni '20 stilizzata (sagoma generica, non un modello riprodotto)
    h = w * .42
    d.rectangle([P(x0 + w * .05, y0 + h * .35), P(x0 + w * .95, y0 + h * .75)], fill=CAR, outline=INK, width=lw)
    d.polygon([P(x0 + w * .3, y0 + h * .35), P(x0 + w * .38, y0), P(x0 + w * .7, y0), P(x0 + w * .74, y0 + h * .35)], fill=CAR, outline=INK)
    d.rectangle([P(x0 + w * .42, y0 + h * .07), P(x0 + w * .68, y0 + h * .32)], fill=SKY)
    for xx in (.22, .78):
        d.ellipse([P(x0 + w * (xx - .1), y0 + h * .58), P(x0 + w * (xx + .1), y0 + h * 1.05)], fill=(30, 30, 30, 255), outline=(150, 150, 150, 255), width=lw)
    d.ellipse([P(x0 + w * .9, y0 + h * .38), P(x0 + w * .98, y0 + h * .52)], fill=(250, 230, 150, 255))
    if lights:
        d.polygon([P(x0 + w * .98, y0 + h * .45), P(x0 + w * 1.35, y0 + h * .2), P(x0 + w * 1.35, y0 + h * .75)], fill=(250, 230, 150, 110))

def _env(d, P, lw, x, y, s, col=PAP):
    d.rectangle([P(x - s, y - s * .62), P(x + s, y + s * .62)], fill=col, outline=INK, width=lw)
    d.line([P(x - s, y - s * .62), P(x, y + s * .1), P(x + s, y - s * .62)], fill=INK, width=lw)

def _book(d, P, lw, x0, y0, x1, y1, title, col=(120, 40, 40, 255)):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=col, outline=INK, width=lw)
    d.rectangle([P(x0, y0), P(x0 + (x1 - x0) * .08, y1)], fill=(70, 20, 20, 255))
    d.rectangle([P(x0 + (x1 - x0) * .18, y0 + (y1 - y0) * .2), P(x1 - (x1 - x0) * .08, y0 + (y1 - y0) * .5)], outline=GD, width=lw)
    d.text(P((x0 + x1) / 2 + (x1 - x0) * .05, y0 + (y1 - y0) * .35), title, font=font(SERIF, max(8, int(P(0, (y1 - y0) * .09)[1])), 700), fill=GD, anchor="mm", align="center")

def _note(d, P, lw, x, y, s):
    d.ellipse([P(x - s * .5, y + s * .4), P(x + s * .1, y + s * .9)], fill=GD)
    d.line([P(x + s * .08, y + s * .65), P(x + s * .08, y - s * .6)], fill=GD, width=lw * 2)
    d.line([P(x + s * .08, y - s * .6), P(x + s * .5, y - s * .3)], fill=GD, width=lw * 2)

def spic84(name, size):
    k = (name, size)
    if k in _c84: return _c84[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    fm = lambda r: font(COURR, max(8, int(S * r)))
    lab = None
    if name == "agatha84":
        _woman(d, P, lw, .5, .86, .72); lab = "LA SCRITTRICE · SAGOMA"
    elif name == "agatha84_q":
        _woman(d, P, lw, .5, .88, .6, q=True); lab = "DOVE È FINITA?"
    elif name == "archie84":
        _man(d, P, lw, .5, .86, .72, body=(90, 96, 70, 255), cap=(70, 76, 50, 255)); lab = "IL MARITO · SAGOMA"
    elif name == "nancy84":
        _woman(d, P, lw, .5, .86, .68, coat=(70, 90, 130, 255), hat=(40, 50, 80, 255)); lab = "L'ALTRA DONNA · SAGOMA"
    elif name == "couple84":
        _man(d, P, lw, .36, .84, .62, body=(90, 96, 70, 255)); _woman(d, P, lw, .64, .84, .58, coat=PAP, hat=PAP)
        for (x, y) in ((.5, .2), (.44, .14), (.56, .14)):
            d.ellipse([P(x - .03, y - .03), P(x + .03, y + .03)], fill=RD)
        lab = "24 DICEMBRE 1914"
    elif name == "holly84":
        for a_ in (-30, 30, 90):
            r_ = math.radians(a_)
            cx, cy = .5 + .18 * math.cos(r_), .5 - .12 * math.sin(r_)
            d.ellipse([P(cx - .16, cy - .07), P(cx + .16, cy + .07)], fill=DGR, outline=INK, width=lw)
        for (x, y) in ((.46, .56), (.54, .56), (.5, .5)):
            d.ellipse([P(x - .05, y - .05), P(x + .05, y + .05)], fill=RD, outline=INK, width=lw)
        lab = "LA VIGILIA DI NATALE"
    elif name == "pharm84":
        d.rectangle([P(.12, .2), P(.88, .26)], fill=(110, 80, 50, 255)); d.rectangle([P(.12, .5), P(.88, .56)], fill=(110, 80, 50, 255))
        for j, x in enumerate((.2, .36, .52, .68, .82)):
            col = [(60, 120, 90, 255), (140, 60, 50, 255), (70, 90, 150, 255), (150, 120, 50, 255), (90, 60, 120, 255)][j]
            d.rectangle([P(x - .05, .3), P(x + .05, .5)], fill=col, outline=INK, width=lw); d.rectangle([P(x - .025, .26), P(x + .025, .3)], fill=INK)
            d.ellipse([P(x - .06, .6), P(x + .06, .8)], fill=col, outline=INK, width=lw)
        lab = "IL DISPENSARIO · SCHEMA"
    elif name == "manuscript84":
        d.rectangle([P(.24, .12), P(.76, .84)], fill=PAP, outline=INK, width=lw)
        for q in range(10): d.line([P(.3, .2 + q * .06), P(.7 - (q % 3) * .05, .2 + q * .06)], fill=(90, 80, 70, 255), width=lw)
        d.line([P(.6, .7), P(.86, .44)], fill=(40, 40, 40, 255), width=lw * 3)
        lab = "IL PRIMO ROMANZO"
    elif name == "book84_styles":
        _book(d, P, lw, .26, .12, .74, .84, "1920\nPRIMO\nROMANZO"); lab = "SCHEMA · NON LA COPERTINA"
    elif name == "book84_ack":
        _book(d, P, lw, .26, .12, .74, .84, "1926\nSESTO\nROMANZO", col=(40, 60, 100, 255)); lab = "SCHEMA · NON LA COPERTINA"
    elif name == "book84_train":
        _book(d, P, lw, .26, .12, .74, .84, "IN\nCORSO", col=(50, 90, 70, 255)); d.text(P(.5, .7), "?", font=f(.12), fill=PAP, anchor="mm"); lab = "IL ROMANZO BLOCCATO"
    elif name == "books84":
        for j, (x, col) in enumerate(((.25, (120, 40, 40, 255)), (.42, (40, 60, 100, 255)), (.59, (50, 90, 70, 255)), (.76, (130, 100, 40, 255)))):
            d.rectangle([P(x - .07, .2 + (j % 2) * .04), P(x + .07, .82)], fill=col, outline=INK, width=lw)
            d.line([P(x - .05, .3 + (j % 2) * .04), P(x + .05, .3 + (j % 2) * .04)], fill=GD, width=lw)
        d.line([P(.1, .82), P(.9, .82)], fill=(110, 80, 50, 255), width=lw * 3)
        lab = "OLTRE 60 ROMANZI"
    elif name == "styles84":
        d.rectangle([P(.16, .42), P(.84, .82)], fill=(220, 210, 190, 255), outline=INK, width=lw)
        d.polygon([P(.1, .44), P(.5, .16), P(.9, .44)], fill=(90, 60, 50, 255), outline=INK)
        for x in (.26, .42, .58, .74):
            d.rectangle([P(x - .045, .5), P(x + .045, .6)], fill=(250, 220, 140, 255), outline=INK, width=lw)
        d.rectangle([P(.45, .66), P(.55, .82)], fill=(90, 60, 40, 255), outline=INK, width=lw)
        for x in (.06, .94): d.ellipse([P(x - .06, .55), P(x + .06, .82)], fill=DGR)
        lab = "LA CASA «STYLES» · SAGOMA"
    elif name == "styles84_night":
        d.rectangle([P(.05, .05), P(.95, .9)], fill=(20, 26, 46, 255))
        d.ellipse([P(.72, .1), P(.84, .22)], fill=(230, 230, 200, 255))
        d.rectangle([P(.16, .46), P(.84, .82)], fill=(120, 116, 110, 255), outline=INK, width=lw)
        d.polygon([P(.1, .48), P(.5, .22), P(.9, .48)], fill=(60, 44, 40, 255), outline=INK)
        d.rectangle([P(.26, .54), P(.36, .64)], fill=(250, 220, 140, 255))
        d.text(P(.5, .3), "21:45", font=f(.08), fill=GD, anchor="mm") if False else None
        lab = "VENERDÌ 3 DICEMBRE · SERA"
    elif name == "car84":
        _car(d, P, lw, .1, .38, .62); lab = "L'AUTO · SAGOMA"
    elif name == "car84_bush":
        d.polygon([P(.04, .82), P(.96, .52), P(.96, .9), P(.04, .9)], fill=(110, 140, 80, 255))
        _car(d, P, lw, .14, .4, .55)
        for (x, y, r) in ((.72, .56, .13), (.84, .62, .12), (.62, .66, .1)):
            d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=DGR, outline=INK, width=lw)
        lab = "FARI ACCESI, TRA I CESPUGLI"
    elif name == "items84":
        d.rounded_rectangle([P(.08, .4), P(.42, .78)], radius=int(S * .03), fill=FUR, outline=INK, width=lw)
        for q in range(6): d.line([P(.12 + q * .05, .44), P(.12 + q * .05, .74)], fill=(90, 66, 46, 255), width=lw)
        d.rectangle([P(.46, .46), P(.76, .74)], fill=(130, 90, 50, 255), outline=INK, width=lw); d.rectangle([P(.56, .4), P(.66, .46)], outline=INK, width=lw)
        d.rectangle([P(.78, .52), P(.96, .66)], fill=PAP, outline=INK, width=lw); d.text(P(.87, .59), "PATENTE", font=f(.026), fill=INK, anchor="mm")
        lab = "PELLICCIA · VALIGIA · PATENTE"
    elif name == "pit84":
        d.polygon([P(.05, .3), P(.55, .3), P(.95, .86), P(.05, .86)], fill=(110, 140, 80, 255), outline=INK)
        d.polygon([P(.55, .3), P(.95, .3), P(.95, .86)], fill=CHALK, outline=INK)
        _car(d, P, lw, .4, .38, .28, lights=True)
        d.text(P(.78, .4), "CAVA", font=f(.05), fill=INK, anchor="mm")
        lab = "NEWLANDS CORNER · SCHEMA"
    elif name == "pool84":
        d.ellipse([P(.1, .38), P(.9, .82)], fill=(50, 90, 110, 255), outline=INK, width=lw)
        for (x, r) in ((.1, .1), (.9, .1), (.5, .07)): d.ellipse([P(x - r, .28), P(x + r, .48)], fill=DGR)
        d.polygon([P(.38, .58), P(.62, .58), P(.58, .66), P(.42, .66)], fill=(110, 80, 50, 255), outline=INK)
        d.line([P(.5, .58), P(.66, .74)], fill=INK, width=lw)
        lab = "IL «SILENT POOL» DRAGATO"
    elif name == "letters84":
        for j, (x, y) in enumerate(((.3, .4), (.62, .36), (.46, .64))):
            _env(d, P, lw, x, y, .17)
        d.text(P(.5, .9), "3", font=f(.06), fill=GD, anchor="mm") if False else None
        lab = "3 LETTERE"
    elif name == "search84":
        for j in range(7):
            x = .1 + j * .13; _man(d, P, lw, x, .86, .34 + (j % 2) * .04, body=[(70, 70, 90, 255), (90, 70, 60, 255)][j % 2])
        d.line([P(.0, .87), P(1, .87)], fill=(110, 140, 80, 255), width=lw * 3)
        lab = "VOLONTARI NEI BOSCHI"
    elif name == "glove84":
        d.ellipse([P(.52, .44), P(.88, .8)], fill=(150, 120, 200, 120), outline=(180, 160, 230, 255), width=lw * 2)
        d.polygon([P(.14, .76), P(.14, .44), P(.2, .26), P(.25, .44), P(.28, .22), P(.33, .44), P(.37, .24), P(.41, .46), P(.45, .32), P(.48, .5), P(.44, .76)], fill=(200, 190, 170, 255), outline=INK)
        lab = "UN GUANTO E UNA MEDIUM"
    elif name == "reward84":
        d.rectangle([P(.18, .1), P(.82, .86)], fill=PAP, outline=INK, width=lw * 2)
        d.text(P(.5, .2), "RICOMPENSA", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .44), "£100", font=f(.2), fill=RD, anchor="mm")
        d.text(P(.5, .68), "DAILY NEWS · 1926", font=fm(.04), fill=INK, anchor="mm")
        d.text(P(.5, .78), "ricostruzione grafica", font=fm(.03), fill=(110, 100, 90, 255), anchor="mm")
    elif name == "hotel84":
        d.rectangle([P(.08, .3), P(.92, .84)], fill=(196, 180, 150, 255), outline=INK, width=lw)
        d.rectangle([P(.38, .16), P(.62, .3)], fill=(196, 180, 150, 255), outline=INK, width=lw)
        for r_ in range(3):
            for c_ in range(7):
                x = .14 + c_ * .115; y = .36 + r_ * .14
                d.rectangle([P(x, y), P(x + .06, y + .08)], fill=(250, 220, 140, 255) if (r_ + c_) % 3 else (60, 70, 90, 255), outline=INK, width=max(1, lw // 2))
        d.rectangle([P(.44, .74), P(.56, .84)], fill=(90, 60, 40, 255))
        d.text(P(.5, .23), "HYDRO", font=f(.05), fill=INK, anchor="mm")
        lab = "L'ALBERGO TERMALE · SAGOMA"
    elif name == "register84":
        d.rectangle([P(.1, .16), P(.9, .82)], fill=PAP, outline=INK, width=lw * 2)
        d.line([P(.5, .16), P(.5, .82)], fill=(150, 140, 120, 255), width=lw)
        d.text(P(.3, .24), "REGISTRO", font=f(.045), fill=INK, anchor="mm"); d.text(P(.7, .24), "DIC. 1926", font=f(.045), fill=INK, anchor="mm")
        for q in range(5): d.line([P(.14, .34 + q * .08), P(.46, .34 + q * .08)], fill=(170, 160, 140, 255), width=lw)
        d.text(P(.7, .42), "Mrs Teresa\nNeele", font=font(SERIF, int(S * .06), 700), fill=(30, 40, 110, 255), anchor="mm", align="center")
        d.text(P(.7, .62), "Città del Capo", font=font(SERIF, int(S * .045)), fill=(30, 40, 110, 255), anchor="mm")
        d.text(P(.5, .76), "ricostruzione grafica", font=fm(.03), fill=(110, 100, 90, 255), anchor="mm")
    elif name == "banjo84":
        d.ellipse([P(.18, .44), P(.52, .78)], fill=PAP, outline=INK, width=lw * 2)
        d.line([P(.44, .52), P(.86, .14)], fill=(110, 80, 50, 255), width=lw * 4)
        for q in range(3): d.line([P(.28 + q * .04, .7), P(.8 + q * .015, .16)], fill=(200, 200, 200, 255), width=max(1, lw // 2))
        _note(d, P, lw, .74, .62, .1)
        lab = "L'ORCHESTRINA DELL'ALBERGO"
    elif name == "dance84":
        _woman(d, P, lw, .38, .84, .56, coat=(150, 60, 60, 255)); _man(d, P, lw, .64, .84, .6)
        _note(d, P, lw, .44, .2, .08); _note(d, P, lw, .58, .16, .08)
        lab = "BALLI E SERATE · SCHEMA"
    elif name == "reading84":
        _woman(d, P, lw, .32, .86, .56)
        d.rectangle([P(.5, .4), P(.9, .7)], fill=PAP, outline=INK, width=lw)
        d.text(P(.7, .47), "SCOMPARSA", font=f(.045), fill=INK, anchor="mm")
        for q in range(4): d.line([P(.54, .55 + q * .035), P(.86, .55 + q * .035)], fill=(120, 110, 90, 255), width=max(1, lw // 2))
        lab = "LEGGE DI SÉ SUL GIORNALE"
    elif name == "doctors84":
        for x in (.32, .68):
            _man(d, P, lw, x, .86, .66, body=(230, 230, 226, 255))
            d.arc([P(x - .08, .5), P(x + .08, .66)], 0, 180, fill=INK, width=lw)
        lab = "DUE MEDICI"
    elif name == "fog84":
        d.ellipse([P(.3, .18), P(.7, .62)], fill=SKIN, outline=INK, width=lw)
        for q in range(4):
            d.arc([P(.1 + q * .05, .3 + q * .06), P(.9 - q * .05, .7 + q * .03)], 200, 340, fill=(200, 200, 210, 200), width=lw * 3)
        d.text(P(.5, .38), "?", font=f(.18), fill=RD, anchor="mm")
        lab = "VUOTO DI MEMORIA"
    elif name == "split84":
        for x, col in ((.32, (90, 96, 70, 255)), (.68, (110, 60, 70, 255))):
            if x < .5: _man(d, P, lw, x, .84, .6, body=col)
            else: _woman(d, P, lw, x, .84, .56, coat=col)
        d.line([P(.5, .1), P(.46, .4), P(.54, .55), P(.5, .9)], fill=RD, width=lw * 3)
        lab = "IL DIVORZIO · 1928"
    elif name == "news84":
        d.rectangle([P(.12, .12), P(.88, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "IL GIORNALE", font=f(.05), fill=INK, anchor="mm"); d.line([P(.16, .26), P(.84, .26)], fill=INK, width=lw)
        d.text(P(.5, .36), "SCRITTRICE\nSCOMPARSA", font=f(.065), fill=INK, anchor="mm", align="center")
        _woman(d, P, max(1, lw // 2), .3, .78, .26, q=False)
        for q in range(5): d.line([P(.46, .52 + q * .05), P(.84, .52 + q * .05)], fill=(120, 110, 90, 255), width=max(1, lw // 2))
        d.text(P(.5, .83), "ricostruzione grafica", font=fm(.028), fill=(110, 100, 90, 255), anchor="mm")
    elif name == "cars84":
        for j, x in enumerate((.2, .52)):
            _car(d, P, lw, x - .16, .42 + j * .1, .36, lights=False)
        d.text(P(.86, .3), "!", font=f(.2), fill=RD, anchor="mm")
        lab = "GIORNALISTI E CURIOSI"
    elif name == "plane84":
        d.line([P(.1, .5), P(.86, .5)], fill=(170, 170, 176, 255), width=lw * 6)
        d.line([P(.42, .22), P(.42, .78)], fill=(150, 150, 156, 255), width=lw * 5)
        d.line([P(.14, .38), P(.14, .62)], fill=(150, 150, 156, 255), width=lw * 4)
        d.ellipse([P(.84, .42), P(.92, .58)], fill=INK)
        lab = "AEREI SUI BOSCHI"
    elif name == "hound84":
        d.ellipse([P(.2, .44), P(.7, .68)], fill=(140, 100, 60, 255), outline=INK, width=lw)
        d.ellipse([P(.62, .32), P(.84, .5)], fill=(140, 100, 60, 255), outline=INK, width=lw)
        d.polygon([P(.64, .36), P(.6, .6), P(.68, .44)], fill=(100, 70, 40, 255))
        for x in (.28, .38, .54, .64): d.line([P(x, .64), P(x, .82)], fill=INK, width=lw * 2)
        d.line([P(.2, .5), P(.08, .38)], fill=INK, width=lw * 2)
        lab = "CANI DA FIUTO · 12 DIC."
    elif name == "parliament84":
        d.rectangle([P(.14, .44), P(.86, .82)], fill=(196, 180, 140, 255), outline=INK, width=lw)
        d.rectangle([P(.66, .12), P(.78, .44)], fill=(196, 180, 140, 255), outline=INK, width=lw)
        d.ellipse([P(.68, .18), P(.76, .26)], fill=PAP, outline=INK)
        for x in range(8): d.line([P(.18 + x * .09, .5), P(.18 + x * .09, .78)], fill=INK, width=lw)
        lab = "LA DOMANDA IN PARLAMENTO"
    elif name == "coin84":
        d.ellipse([P(.22, .22), P(.78, .78)], fill=GD, outline=INK, width=lw * 2)
        d.text(P(.5, .5), "£", font=f(.3), fill=INK, anchor="mm")
        lab = "QUANTO È COSTATO?"
    elif name == "ring84_x":
        d.ellipse([P(.25, .25), P(.75, .75)], outline=GD, width=lw * 6)
        d.line([P(.48, .2), P(.54, .5), P(.46, .8)], fill=(20, 22, 26, 255), width=lw * 5)
        lab = "IL MATRIMONIO FINISCE"
    elif name == "dig84":
        d.rectangle([P(.1, .6), P(.9, .82)], fill=(190, 160, 110, 255), outline=INK, width=lw)
        d.polygon([P(.3, .6), P(.5, .3), P(.7, .6)], fill=(200, 170, 120, 255), outline=INK)
        d.line([P(.74, .3), P(.6, .64)], fill=INK, width=lw * 3); d.polygon([P(.56, .62), P(.66, .62), P(.6, .72)], fill=(150, 150, 156, 255))
        lab = "SCAVI IN IRAQ · SCHEMA"
    elif name == "theater84":
        d.rectangle([P(.1, .2), P(.9, .84)], fill=(110, 30, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.22, .32), P(.78, .74)], fill=(250, 220, 140, 255))
        d.text(P(.5, .53), "DAL 1952", font=f(.08), fill=INK, anchor="mm")
        lab = "A TEATRO · SCHEMA"
    elif name == "film84":
        d.rectangle([P(.14, .3), P(.86, .76)], fill=(30, 30, 34, 255), outline=PAP, width=lw)
        for q in range(7):
            d.rectangle([P(.17 + q * .1, .33), P(.22 + q * .1, .38)], fill=PAP); d.rectangle([P(.17 + q * .1, .68), P(.22 + q * .1, .73)], fill=PAP)
        d.text(P(.5, .53), "1979", font=f(.12), fill=GD, anchor="mm")
        lab = "IL FILM · SCHEMA"
    elif name == "autobio84":
        _book(d, P, lw, .26, .12, .74, .84, "LA MIA\nVITA", col=(90, 70, 50, 255))
        d.rectangle([P(.34, .58), P(.7, .7)], fill=(20, 20, 20, 255)); d.text(P(.52, .64), "1926: ?", font=f(.05), fill=RD, anchor="mm")
        lab = "L'AUTOBIOGRAFIA · SCHEMA"
    elif name == "theories84":
        for j, (x, y, t) in enumerate(((.28, .3, "1"), (.72, .3, "2"), (.28, .66, "3"), (.72, .66, "4"))):
            d.rounded_rectangle([P(x - .18, y - .14), P(x + .18, y + .14)], radius=int(S * .02), fill=PAP, outline=INK, width=lw)
            d.text(P(x, y), t, font=f(.12), fill=RD if j == 3 else INK, anchor="mm")
        lab = "LE IPOTESI"
    elif name == "train84":
        d.rectangle([P(.06, .4), P(.62, .7)], fill=(60, 70, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.62, .48), P(.94, .7)], fill=(80, 40, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .3), P(.24, .4)], fill=INK)
        for x in (.16, .32, .48, .72, .86): d.ellipse([P(x - .05, .66), P(x + .05, .76)], fill=INK)
        for x in (.68, .8): d.rectangle([P(x, .52), P(x + .07, .6)], fill=(250, 220, 140, 255))
        d.line([P(.02, .78), P(.98, .78)], fill=(120, 120, 120, 255), width=lw * 2)
        lab = "IN TRENO VERSO NORD"
    elif name == "shop84":
        d.rectangle([P(.1, .26), P(.9, .82)], fill=(120, 90, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.16, .4), P(.84, .74)], fill=(250, 230, 170, 255), outline=INK, width=lw)
        for (x, y) in ((.3, .58), (.5, .52), (.7, .6)): d.polygon([P(x, y - .1), P(x - .07, y + .08), P(x + .07, y + .08)], fill=DGR)
        d.text(P(.5, .33), "VETRINE DI NATALE", font=f(.045), fill=PAP, anchor="mm")
        lab = "LONDRA · SCHEMA"
    elif name == "lessons84":
        d.rounded_rectangle([P(.18, .2), P(.82, .8)], radius=int(S * .04), fill=(40, 46, 56, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .5), "?", font=f(.3), fill=GD, anchor="mm")
        lab = "COSA RESTA"
    elif name == "book84_bio":
        _book(d, P, lw, .26, .12, .74, .84, "UNA\nBIOGRAFIA", col=(70, 60, 90, 255)); lab = "SCHEMA · NON LA COPERTINA"
    elif name == "war84":
        d.line([P(.04, .74), P(.96, .74)], fill=(110, 90, 60, 255), width=lw * 6)
        for x in (.2, .5, .8): d.line([P(x, .52), P(x, .76)], fill=(90, 70, 50, 255), width=lw * 2)
        for q in range(12):
            x = .06 + q * .075; d.arc([P(x, .5), P(x + .08, .62)], 0, 360, fill=(170, 170, 176, 255), width=lw)
        d.chord([P(.34, .2), P(.66, .5)], 180, 360, fill=(90, 100, 70, 255), outline=INK)
        d.line([P(.28, .35), P(.72, .35)], fill=(90, 100, 70, 255), width=lw * 3)
        lab = "LA GRANDE GUERRA · SCHEMA"
    elif name == "police84":
        for x in (.34, .66):
            _man(d, P, lw, x, .86, .66, body=(40, 50, 80, 255), cap=(30, 36, 60, 255))
        lab = "LA POLIZIA · SAGOME"
    elif name == "globe84":
        d.ellipse([P(.2, .16), P(.8, .76)], fill=(50, 90, 140, 255), outline=INK, width=lw)
        d.ellipse([P(.38, .16), P(.62, .76)], outline=(150, 180, 220, 255), width=lw)
        d.line([P(.2, .46), P(.8, .46)], fill=(150, 180, 220, 255), width=lw)
        d.ellipse([P(.5, .6), P(.56, .66)], fill=RD)
        lab = "CITTÀ DEL CAPO, DICE LEI"
    elif name == "school84":
        d.rectangle([P(.16, .36), P(.84, .82)], fill=(200, 180, 150, 255), outline=INK, width=lw)
        d.polygon([P(.1, .38), P(.5, .14), P(.9, .38)], fill=(110, 60, 50, 255), outline=INK)
        for x in (.28, .5, .72): d.rectangle([P(x - .06, .46), P(x + .06, .6)], fill=(250, 230, 170, 255), outline=INK, width=lw)
        d.rectangle([P(.45, .66), P(.55, .82)], fill=(90, 60, 40, 255))
        lab = "SCUOLE · SCHEMA"
    elif name == "torn84":
        d.polygon([P(.14, .18), P(.48, .18), P(.44, .4), P(.5, .56), P(.42, .84), P(.14, .84)], fill=PAP, outline=INK)
        d.polygon([P(.56, .2), P(.88, .2), P(.88, .86), P(.52, .86), P(.6, .58), P(.54, .42)], fill=PAP, outline=INK)
        for q in range(5):
            d.line([P(.2, .3 + q * .1), P(.4, .3 + q * .1)], fill=(120, 110, 90, 255), width=lw)
            d.line([P(.64, .32 + q * .1), P(.82, .32 + q * .1)], fill=(120, 110, 90, 255), width=lw)
        lab = "UNA LETTERA DISTRUTTA?"
    elif name == "phone84":
        d.rounded_rectangle([P(.34, .1), P(.66, .86)], radius=int(S * .04), fill=(30, 30, 34, 255), outline=(170, 170, 176, 255), width=lw * 2)
        for q, w_ in enumerate((.22, .16, .2)):
            d.rounded_rectangle([P(.39, .2 + q * .18), P(.39 + w_, .32 + q * .18)], radius=int(S * .02), fill=(90, 120, 170, 255))
        d.text(P(.78, .3), "?", font=f(.14), fill=RD, anchor="mm"); d.text(P(.22, .5), "!", font=f(.14), fill=GD, anchor="mm")
        lab = "VOCI SUI SOCIAL"
    elif name == "copy84":
        d.rectangle([P(.24, .14), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.18, .2), P(.74, .9)], fill=(246, 238, 216, 255), outline=INK, width=lw)
        d.text(P(.46, .3), "DENUNCIA", font=f(.06), fill=INK, anchor="mm")
        for q in range(5): d.line([P(.24, .42 + q * .08), P(.68, .42 + q * .08)], fill=(150, 140, 120, 255), width=lw)
        lab = "COPIA A CHI DENUNCIA"
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c84[k] = out
    return out

_prev_icon_84 = fx.icon
def _icon_84(name, size, color=None):
    if isinstance(name, str):
        m = spic84(name, size)
        if m is not None: return m
    return _prev_icon_84(name, size, color)
fx.icon = _icon_84
for _m in (g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_84
    except Exception: pass
try:
    import fx as _fxm; _fxm.icon = _icon_84
except Exception: pass

def cover_folder84(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 84, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 084", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "11 GIORNI\nSENZA TRACCE", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "INGHILTERRA · DICEMBRE 1926", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im

# ---------------- SCENOGRAFIA PRINCIPALE: la mappa degli 11 giorni, che si riempie scena dopo scena
RSTEPS = [
    ("GLI 11 GIORNI · MAPPA SCHEMATICA", ["Sunningdale"], []),
    ("VENERDÌ 3 DICEMBRE, 21:45 CIRCA · PARTENZA", ["Sunningdale"], []),
    ("SABATO 4 DICEMBRE, MATTINA · L'AUTO", ["Sunningdale", "Newlands Corner", "Guildford"], ["Sunningdale", "Newlands Corner"]),
    ("4-13 DICEMBRE · LE RICERCHE NEL SURREY", ["Sunningdale", "Newlands Corner", "Guildford", "Godalming"], ["Sunningdale", "Newlands Corner"]),
    ("IL PERCORSO RICOSTRUITO DOPO", ["Sunningdale", "Newlands Corner", "Londra", "Harrogate"], ["Sunningdale", "Newlands Corner", "Londra", "Harrogate"]),
    ("14 DICEMBRE · RITROVATA A HARROGATE", ["Harrogate", "Londra", "Newlands Corner", "Sunningdale"], ["Sunningdale", "Newlands Corner", "Londra", "Harrogate"]),
]
_r84 = {}
def route84_img(n, W_=1400, H_=680):
    k = (n, W_, H_)
    if k in _r84: return _r84[k]
    tit, pins, route = RSTEPS[n]
    im = atl_img(pins, route, W_, H_, bbox=(-5.6, 3.6, 50.2, 55.0), title="SCHEMA").copy(); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_, 70], fill=(20, 18, 16, 230))
    d.text((30, 36), tit, font=font(OSW, 34, 700), fill=GD, anchor="lm")
    d.rectangle([W_ - 960, H_ - 34, W_, H_], fill=(20, 18, 16, 200))
    d.text((W_ - 16, H_ - 10), "mappa: Natural Earth · percorso ricostruito, non certo · non in scala", font=font(COURR, 20), fill=(200, 190, 170, 255), anchor="rs")
    _r84[k] = im
    return im
