# Elementi grafici del caso 085 (Ferdinand Waldo Demara, «il grande impostore», 1921-1982).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessuna locandina o copertina reale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("084-christie", "083-gand", "082-madoff", "081-corona", "080-diari", "079-hatton", "042-cupido"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g84 import *
import g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx, fi

WPL.update({"Lawrence": (-71.16, 42.71), "Rhode Island": (-71.40, 41.90), "Boston": (-71.06, 42.36), "Kentucky": (-85.53, 37.66),
            "Iowa": (-90.66, 42.50), "Erie": (-80.09, 42.13), "Alfred": (-70.72, 43.48), "Grand Falls": (-67.74, 47.05),
            "Saint John": (-66.06, 45.27), "Halifax": (-63.57, 44.65), "Esquimalt": (-123.42, 48.43), "Blaine": (-122.75, 49.0),
            "Huntsville": (-95.55, 30.72), "North Haven": (-68.87, 44.13), "Anaheim": (-117.91, 33.84), "Augusta": (-69.78, 44.31),
            "Erie PA": (-80.09, 42.13), "Corea": (128.2, 36.2), "Yalu": (124.3, 39.8), "Giappone": (139.7, 35.7), "Seul": (126.98, 37.57),
            "Chicago": (-87.63, 41.88), "Milwaukee": (-87.91, 43.04), "Olympia": (-122.9, 47.04), "Los Angeles": (-118.24, 34.05),
            "Arkansas": (-93.7, 35.3), "Maine": (-69.4, 45.0), "Victoria": (-123.37, 48.43), "Houston": (-95.37, 29.76)})

_c85 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255)
SKIN = (210, 170, 140, 255); SUIT = (52, 56, 68, 255); NAVY = (40, 50, 80, 255); STEEL = (120, 130, 140, 255)
SEA = (40, 70, 110, 255); WHT = (240, 240, 236, 255); BRN = (110, 80, 50, 255); MONK = (200, 190, 170, 255); BLK = (40, 36, 34, 255)

def _big(d, P, lw, cx, base, h, body=SUIT, cap=None, collar=False, robe=None, q=False, coat=None):
    r = h * .11
    if robe:
        d.polygon([P(cx - h * .3, base), P(cx - h * .16, base - h + 2.2 * r), P(cx + h * .16, base - h + 2.2 * r), P(cx + h * .3, base)], fill=robe, outline=INK)
        d.ellipse([P(cx - r * 1.5, base - h - r * .3), P(cx + r * 1.5, base - h + 2.6 * r)], fill=robe, outline=INK, width=lw)
    else:
        d.rounded_rectangle([P(cx - h * .27, base - h + 2.2 * r), P(cx + h * .27, base)], radius=int(P(0, h * .06)[1]) + 1, fill=(coat or body), outline=INK, width=lw)
    d.ellipse([P(cx - r, base - h), P(cx + r, base - h + 2 * r)], fill=SKIN, outline=INK, width=lw)
    if coat:
        d.polygon([P(cx - h * .06, base - h + 2.2 * r), P(cx, base - h + 3.4 * r), P(cx + h * .06, base - h + 2.2 * r)], fill=body)
    if collar:
        d.rectangle([P(cx - r * .35, base - h + 2.05 * r), P(cx + r * .35, base - h + 2.5 * r)], fill=WHT)
    if cap:
        d.rectangle([P(cx - r * 1.15, base - h - r * .15), P(cx + r * 1.15, base - h + r * .5)], fill=cap, outline=INK)
        d.rectangle([P(cx - r * .3, base - h + r * .05), P(cx + r * .3, base - h + r * .35)], fill=GD)
    if q:
        d.text(P(cx, base - h * 1.12), "?", font=font(OSW, max(8, int(P(0, h * .3)[1])), 700), fill=RD, anchor="mm")

def _ship(d, P, lw, x0, y0, w, col=STEEL):
    h = w * .22
    d.polygon([P(x0, y0), P(x0 + w, y0), P(x0 + w * .9, y0 + h), P(x0 + w * .06, y0 + h)], fill=col, outline=INK)
    d.rectangle([P(x0 + w * .35, y0 - h * .7), P(x0 + w * .6, y0)], fill=col, outline=INK, width=lw)
    d.rectangle([P(x0 + w * .42, y0 - h * 1.3), P(x0 + w * .5, y0 - h * .7)], fill=(70, 74, 80, 255), outline=INK, width=lw)
    d.line([P(x0 + w * .55, y0 - h * 1.8), P(x0 + w * .55, y0 - h * .7)], fill=INK, width=lw)
    d.rectangle([P(x0 + w * .15, y0 - h * .35), P(x0 + w * .25, y0)], fill=col, outline=INK, width=lw)
    d.line([P(x0 + w * .2, y0 - h * .2), P(x0 + w * .05, y0 - h * .3)], fill=INK, width=lw * 2)
    d.rectangle([P(x0 + w * .7, y0 - h * .35), P(x0 + w * .8, y0)], fill=col, outline=INK, width=lw)
    d.line([P(x0 + w * .75, y0 - h * .2), P(x0 + w * .95, y0 - h * .3)], fill=INK, width=lw * 2)
    for q in range(5): d.ellipse([P(x0 + w * (.38 + q * .045), y0 - h * .45), P(x0 + w * (.4 + q * .045), y0 - h * .3)], fill=(250, 230, 150, 255))

def _card(d, P, lw, x0, y0, x1, y1, title, lines, col=PAP, ph=True, stamp=None):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=col, outline=INK, width=lw)
    d.text(P((x0 + x1) / 2, y0 + .06), title, font=font(OSW, max(8, int(P(0, .055)[1])), 700), fill=INK, anchor="mm")
    if ph:
        d.rectangle([P(x0 + .04, y0 + .12), P(x0 + .2, y0 + .32)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.ellipse([P(x0 + .08, y0 + .14), P(x0 + .16, y0 + .22)], fill=(150, 140, 120, 255))
    for j, l in enumerate(lines):
        d.text(P(x0 + (.24 if ph else .05), y0 + .15 + j * .065), l, font=font(COURR, max(8, int(P(0, .04)[1]))), fill=INK, anchor="lm")
    if stamp:
        d.text(P(x1 - .12, y1 - .07), stamp, font=font(OSW, max(8, int(P(0, .05)[1])), 700), fill=RD, anchor="mm")

def spic85(name, size):
    k = (name, size)
    if k in _c85: return _c85[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    fm = lambda r: font(COURR, max(8, int(S * r)))
    lab = None
    if name == "fred85":
        _big(d, P, lw, .5, .86, .74); lab = "FRED DEMARA · SAGOMA"
    elif name == "fred85_q":
        _big(d, P, lw, .5, .9, .62, q=True); lab = "CHI È DAVVERO?"
    elif name == "surgeon85":
        _big(d, P, lw, .5, .86, .72, body=NAVY, coat=WHT, cap=NAVY); lab = "IL «DOTTOR CYR» · SAGOMA"
    elif name == "cyr85":
        _big(d, P, lw, .4, .86, .68, body=SUIT, coat=WHT)
        d.rectangle([P(.62, .3), P(.9, .5)], fill=PAP, outline=INK, width=lw); d.text(P(.76, .36), "MD", font=f(.06), fill=INK, anchor="mm")
        d.line([P(.66, .44), P(.86, .44)], fill=INK, width=lw); lab = "IL VERO MEDICO · SAGOMA"
    elif name == "monk85":
        _big(d, P, lw, .5, .88, .7, robe=MONK); d.rectangle([P(.3, .62), P(.7, .66)], fill=BLK); lab = "IL NOVIZIO · SAGOMA"
    elif name == "brother85":
        _big(d, P, lw, .5, .88, .7, robe=BLK, collar=True); lab = "«FRATELLO JOHN» · SAGOMA"
    elif name == "chaplain85":
        _big(d, P, lw, .5, .88, .7, body=BLK, collar=True)
        d.line([P(.5, .52), P(.5, .7)], fill=GD, width=lw * 2); d.line([P(.44, .58), P(.56, .58)], fill=GD, width=lw * 2); lab = "IL CAPPELLANO · SAGOMA"
    elif name == "guard85":
        _big(d, P, lw, .5, .86, .72, body=(110, 100, 70, 255), cap=(90, 80, 50, 255)); lab = "«BEN JONES» · SAGOMA"
    elif name == "teacher85":
        d.rectangle([P(.08, .12), P(.62, .46)], fill=(40, 70, 50, 255), outline=BRN, width=lw * 3)
        d.text(P(.35, .22), "AMO, AMAS", font=f(.06, 500), fill=PAP, anchor="mm"); d.text(P(.35, .34), "AMAT", font=f(.06, 500), fill=PAP, anchor="mm")
        _big(d, P, lw, .76, .9, .62); lab = "«MARTIN GODGART» · SAGOMA"
    elif name == "prof85":
        _big(d, P, lw, .62, .9, .64, body=(90, 60, 50, 255))
        d.rectangle([P(.08, .5), P(.4, .9)], fill=BRN, outline=INK, width=lw)
        d.rectangle([P(.12, .36), P(.36, .5)], fill=PAP, outline=INK, width=lw); lab = "«DOTT. FRENCH» · SAGOMA"
    elif name == "masks85":
        cols = [(200, 190, 170, 255), WHT, (110, 100, 70, 255), BLK, (150, 60, 50, 255)]
        for j in range(5):
            x = .14 + j * .18; y = .46 + (.08 if j % 2 else 0)
            d.ellipse([P(x - .09, y - .13), P(x + .09, y + .13)], fill=cols[j], outline=INK, width=lw)
            d.ellipse([P(x - .05, y - .04), P(x - .015, y)], fill=INK); d.ellipse([P(x + .015, y - .04), P(x + .05, y)], fill=INK)
            d.arc([P(x - .04, y + .02), P(x + .04, y + .08)], 0, 180, fill=INK, width=lw)
        lab = "UNA VITA, TANTI NOMI"
    elif name == "names85":
        for j, n_ in enumerate(["ANTHONY IGNOLIA", "ROBERT L. FRENCH", "CECIL HAMANN", "JOSEPH CYR", "BEN JONES", "MARTIN GODGART"]):
            y = .14 + j * .12
            d.rectangle([P(.12, y), P(.88, y + .095)], fill=PAP, outline=INK, width=lw)
            d.text(P(.5, y + .048), n_, font=f(.05), fill=INK, anchor="mm")
            d.line([P(.14, y + .048), P(.86, y + .048)], fill=RD, width=lw)
        lab = "NOMI PRESI IN PRESTITO"
    elif name == "destroyer85":
        d.rectangle([P(0, .62), P(1, .82)], fill=SEA)
        for q in range(8): d.arc([P(q * .13, .6), P(q * .13 + .13, .66)], 0, 180, fill=(150, 180, 210, 255), width=lw)
        _ship(d, P, lw, .06, .5, .88); lab = "IL CACCIATORPEDINIERE · SCHEMA"
    elif name == "cabin85":
        d.rectangle([P(.1, .12), P(.9, .88)], fill=(70, 74, 80, 255), outline=INK, width=lw)
        d.ellipse([P(.6, .2), P(.8, .4)], fill=(120, 160, 200, 255), outline=STEEL, width=lw * 2)
        d.rectangle([P(.14, .56), P(.56, .66)], fill=BRN, outline=INK, width=lw)
        d.rectangle([P(.2, .44), P(.42, .56)], fill=(130, 40, 40, 255), outline=INK, width=lw)
        d.text(P(.31, .5), "CHIRURGIA", font=f(.025), fill=PAP, anchor="mm")
        d.ellipse([P(.46, .46), P(.52, .54)], fill=(250, 230, 150, 255)); lab = "LA CABINA · DI NOTTE"
    elif name == "textbook85":
        d.polygon([P(.06, .3), P(.5, .38), P(.94, .3), P(.94, .78), P(.5, .86), P(.06, .78)], fill=PAP, outline=INK)
        d.line([P(.5, .38), P(.5, .86)], fill=INK, width=lw)
        for q in range(6):
            d.line([P(.12, .4 + q * .06), P(.44, .46 + q * .06)], fill=(100, 90, 80, 255), width=lw)
        d.ellipse([P(.6, .44), P(.84, .64)], outline=RD, width=lw * 2); d.line([P(.62, .54), P(.82, .54)], fill=RD, width=lw)
        lab = "MANUALE DI CHIRURGIA · SCHEMA"
    elif name == "scalpelbig85":
        d.polygon([P(.14, .8), P(.56, .38), P(.62, .44), P(.2, .86)], fill=(60, 60, 64, 255), outline=INK)
        d.polygon([P(.56, .38), P(.86, .12), P(.78, .3), P(.62, .44)], fill=(210, 214, 220, 255), outline=INK)
    elif name == "scalpel85":
        d.polygon([P(.14, .8), P(.56, .38), P(.62, .44), P(.2, .86)], fill=(60, 60, 64, 255), outline=INK)
        d.polygon([P(.56, .38), P(.86, .12), P(.78, .3), P(.62, .44)], fill=(210, 214, 220, 255), outline=INK)
        lab = "IL BISTURI"
    elif name == "tooth85":
        d.polygon([P(.28, .2), P(.72, .2), P(.76, .44), P(.66, .84), P(.56, .84), P(.5, .54), P(.44, .84), P(.34, .84), P(.24, .44)], fill=WHT, outline=INK)
        d.line([P(.78, .16), P(.92, .3)], fill=RD, width=lw * 3); d.line([P(.92, .16), P(.78, .3)], fill=RD, width=lw * 3)
        lab = "IL DENTE DEL COMANDANTE"
    elif name == "stretcher85":
        d.rectangle([P(.08, .52), P(.92, .6)], fill=(150, 140, 100, 255), outline=INK, width=lw)
        d.line([P(.04, .56), P(.96, .56)], fill=BRN, width=lw * 2)
        d.ellipse([P(.12, .4), P(.24, .52)], fill=SKIN, outline=INK, width=lw)
        d.rectangle([P(.24, .44), P(.86, .52)], fill=(200, 200, 190, 255), outline=INK, width=lw)
        d.rectangle([P(.44, .2), P(.56, .36)], fill=WHT, outline=INK, width=lw)
        d.rectangle([P(.48, .22), P(.52, .34)], fill=RD); d.rectangle([P(.45, .26), P(.55, .3)], fill=RD)
        lab = "I FERITI · SCHEMA"
    elif name == "bullet85":
        d.ellipse([P(.18, .2), P(.62, .74)], fill=(200, 80, 80, 255), outline=INK, width=lw)
        d.polygon([P(.4, .6), P(.3, .48), P(.3, .4), P(.35, .36), P(.4, .4), P(.45, .36), P(.5, .4), P(.5, .48)], fill=PAP)
        d.ellipse([P(.7, .34), P(.86, .46)], fill=(150, 130, 70, 255), outline=INK, width=lw)
        d.line([P(.62, .42), P(.7, .4)], fill=INK, width=lw)
        d.text(P(.5, .86), "VICINO AL CUORE", font=f(.06), fill=PAP, anchor="mm"); lab = "SCHEMA · NON IN SCALA"
    elif name == "signal85":
        d.rectangle([P(.12, .16), P(.88, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .24), "MESSAGGIO", font=f(.06), fill=INK, anchor="mm")
        d.text(P(.5, .34), "SOLO PER IL COMANDANTE", font=fm(.04), fill=RD, anchor="mm")
        for q in range(5): d.line([P(.18, .46 + q * .07), P(.82 - (q % 2) * .14, .46 + q * .07)], fill=(90, 80, 70, 255), width=lw)
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "paper85":
        d.rectangle([P(.12, .1), P(.88, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .18), "QUOTIDIANO", font=f(.07), fill=INK, anchor="mm"); d.line([P(.16, .25), P(.84, .25)], fill=INK, width=lw)
        d.text(P(.5, .33), "IL MEDICO EROE", font=f(.06), fill=INK, anchor="mm"); d.text(P(.5, .41), "DELLA NAVE", font=f(.06), fill=INK, anchor="mm")
        d.rectangle([P(.18, .48), P(.46, .72)], fill=(190, 180, 160, 255), outline=INK, width=lw)
        for q in range(6): d.line([P(.52, .5 + q * .04), P(.82, .5 + q * .04)], fill=(90, 80, 70, 255), width=lw)
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "mother85":
        d.rectangle([P(.5, .34), P(.9, .7)], fill=PAP, outline=INK, width=lw)
        d.text(P(.7, .42), "IL DOTTOR CYR", font=f(.04), fill=INK, anchor="mm")
        for q in range(4): d.line([P(.54, .5 + q * .045), P(.86, .5 + q * .045)], fill=(90, 80, 70, 255), width=lw)
        _big(d, P, lw, .3, .9, .58, body=(110, 70, 90, 255), q=True); lab = "QUALCUNO LEGGE IL GIORNALE"
    elif name == "border85":
        d.rectangle([P(.08, .78), P(.92, .84)], fill=(90, 90, 90, 255))
        d.rectangle([P(.1, .3), P(.16, .8)], fill=STEEL, outline=INK, width=lw)
        d.rectangle([P(.16, .34), P(.86, .4)], fill=WHT, outline=INK, width=lw)
        for q in range(4): d.rectangle([P(.2 + q * .17, .34), P(.28 + q * .17, .4)], fill=RD)
        d.text(P(.5, .55), "CANADA  |  USA", font=f(.07), fill=PAP, anchor="mm"); lab = "IL CONFINE · SCHEMA"
    elif name == "beer85":
        d.polygon([P(.3, .2), P(.7, .2), P(.66, .86), P(.34, .86)], fill=(220, 170, 60, 200), outline=INK)
        d.rectangle([P(.3, .16), P(.7, .26)], fill=WHT)
        for (x, y) in ((.45, .5), (.56, .62)):
            for r_ in range(1, 6): d.ellipse([P(x - .015 * r_, y - .02 * r_), P(x + .015 * r_, y + .02 * r_)], outline=INK, width=1)
        lab = "IMPRONTE SU UN BICCHIERE"
    elif name == "island85":
        d.rectangle([P(0, .3), P(1, .9)], fill=SEA)
        d.polygon([P(.2, .62), P(.32, .46), P(.52, .42), P(.74, .5), P(.82, .64), P(.5, .7)], fill=(90, 130, 80, 255), outline=INK)
        d.rectangle([P(.46, .48), P(.56, .56)], fill=WHT, outline=INK, width=lw); d.polygon([P(.44, .48), P(.51, .43), P(.58, .48)], fill=RD)
        d.text(P(.5, .2), "PENOBSCOT BAY", font=f(.06), fill=PAP, anchor="mm"); lab = "L'ISOLA · SCHEMA"
    elif name == "cutter85":
        d.rectangle([P(0, .62), P(1, .84)], fill=SEA)
        _ship(d, P, lw, .18, .54, .64, col=WHT)
        d.line([P(.44, .4), P(.62, .4)], fill=RD, width=lw * 3); lab = "LA MOTOVEDETTA · SCHEMA"
    elif name == "magazine85":
        d.rectangle([P(.2, .08), P(.8, .9)], fill=(200, 50, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.26, .2), P(.74, .7)], fill=(220, 210, 190, 255), outline=INK, width=lw)
        _big(d, P, lw, .5, .7, .4)
        d.text(P(.5, .14), "SETTIMANALE", font=f(.05), fill=WHT, anchor="mm")
        d.text(P(.5, .78), "L'IMPOSTORE", font=f(.06), fill=WHT, anchor="mm"); d.text(P(.5, .85), "GENNAIO 1952", font=fm(.035), fill=WHT, anchor="mm")
        lab = "RIVISTA · RICOSTRUZIONE"
    elif name == "prison85":
        d.rectangle([P(.06, .5), P(.94, .86)], fill=(150, 130, 110, 255), outline=INK, width=lw)
        d.rectangle([P(.42, .2), P(.58, .5)], fill=(130, 110, 90, 255), outline=INK, width=lw)
        d.polygon([P(.38, .2), P(.5, .1), P(.62, .2)], fill=BRN, outline=INK)
        for q in range(6): d.line([P(.12 + q * .14, .58), P(.12 + q * .14, .78)], fill=INK, width=lw * 2)
        d.text(P(.5, .94), "TEXAS", font=f(.06), fill=PAP, anchor="mm"); lab = None
    elif name == "dossier85":
        _card(d, P, lw, .1, .14, .9, .86, "SCHEDA PERSONALE", ["NOME: ______", "TITOLI: ? ? ?", "DIPLOMI: ?", "REFERENZE: ?", "NOTE: ......"], stamp="FALSO")
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "commission85":
        _card(d, P, lw, .1, .14, .9, .86, "MARINA · ARRUOLAMENTO", ["GRADO: TENENTE", "MEDICO", "NOME: J. C. CYR", "IN POCHI GIORNI", ""], stamp="APPROVATO")
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "cert85":
        d.rectangle([P(.08, .2), P(.92, .8)], fill=PAP, outline=GD, width=lw * 3)
        d.text(P(.5, .32), "DIPLOMA DI LAUREA", font=f(.06), fill=INK, anchor="mm")
        d.text(P(.5, .44), "IN MEDICINA", font=f(.05), fill=INK, anchor="mm")
        d.text(P(.5, .56), "J. C. CYR", font=font(SERIF, int(S * .07)), fill=INK, anchor="mm")
        d.ellipse([P(.7, .6), P(.84, .76)], fill=RD, outline=INK, width=lw); lab = "DOCUMENTI DI UN ALTRO · SCHEMA"
    elif name == "college85":
        d.rectangle([P(.12, .36), P(.88, .86)], fill=(170, 120, 90, 255), outline=INK, width=lw)
        d.polygon([P(.08, .36), P(.5, .14), P(.92, .36)], fill=(120, 80, 60, 255), outline=INK)
        for q in range(5): d.rectangle([P(.18 + q * .14, .46), P(.26 + q * .14, .62)], fill=(240, 220, 160, 255), outline=INK, width=lw)
        d.rectangle([P(.44, .68), P(.56, .86)], fill=BRN, outline=INK, width=lw); lab = "IL COLLEGE · SCHEMA"
    elif name == "abbey85":
        d.rectangle([P(.16, .44), P(.84, .86)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.rectangle([P(.42, .16), P(.58, .44)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.line([P(.5, .04), P(.5, .16)], fill=INK, width=lw * 2); d.line([P(.45, .08), P(.55, .08)], fill=INK, width=lw * 2)
        d.ellipse([P(.46, .22), P(.54, .3)], outline=INK, width=lw)
        for q in range(4): d.arc([P(.2 + q * .16, .56), P(.3 + q * .16, .72)], 180, 360, fill=INK, width=lw)
        lab = "IL MONASTERO · SCHEMA"
    elif name == "film85":
        d.rectangle([P(.1, .26), P(.9, .74)], fill=BLK, outline=INK, width=lw)
        for q in range(8):
            d.rectangle([P(.14 + q * .1, .29), P(.2 + q * .1, .34)], fill=PAP); d.rectangle([P(.14 + q * .1, .66), P(.2 + q * .1, .71)], fill=PAP)
        d.rectangle([P(.2, .38), P(.8, .62)], fill=(80, 90, 110, 255))
        d.text(P(.5, .5), "1961", font=f(.1), fill=GD, anchor="mm"); lab = "IL FILM · SCHEMA"
    elif name == "bookc85":
        d.rectangle([P(.28, .12), P(.72, .86)], fill=(40, 60, 100, 255), outline=INK, width=lw)
        d.rectangle([P(.28, .12), P(.32, .86)], fill=(20, 30, 60, 255))
        d.text(P(.52, .4), "1959", font=f(.08), fill=GD, anchor="mm"); d.text(P(.52, .55), "LA BIOGRAFIA", font=f(.04), fill=PAP, anchor="mm")
        lab = "SCHEMA · NON LA COPERTINA"
    elif name == "vacuum85":
        d.rectangle([P(.1, .14), P(.9, .86)], outline=PAP, width=lw * 2)
        for (x, y) in ((.25, .3), (.75, .3), (.25, .7), (.75, .7)):
            d.rectangle([P(x - .1, y - .08), P(x + .1, y + .08)], fill=STEEL, outline=INK, width=lw)
        d.rectangle([P(.38, .4), P(.62, .6)], outline=RD, width=lw * 2); d.text(P(.5, .5), "?", font=f(.12), fill=RD, anchor="mm")
        lab = "IL POSTO VUOTO"
    elif name == "rules85":
        d.rectangle([P(.1, .12), P(.9, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .22), "LE SUE REGOLE", font=f(.06), fill=INK, anchor="mm")
        for j, l in enumerate(["1. LA PROVA SPETTA", "   A CHI ACCUSA", "2. NEL PERICOLO,", "   ATTACCA", "3. OCCUPA IL", "   POSTO VUOTO"]):
            d.text(P(.16, .34 + j * .085), l, font=fm(.045), fill=INK, anchor="lm")
        lab = "SECONDO LA BIOGRAFIA"
    elif name == "albo85":
        d.rectangle([P(.08, .14), P(.92, .86)], fill=(30, 34, 40, 255), outline=STEEL, width=lw * 2)
        d.rectangle([P(.14, .22), P(.86, .34)], fill=WHT); d.text(P(.2, .28), "CERCA NELL'ALBO", font=fm(.04), fill=(120, 120, 120, 255), anchor="lm")
        for j in range(3):
            d.rectangle([P(.14, .42 + j * .13), P(.86, .52 + j * .13)], fill=(50, 56, 64, 255))
            d.ellipse([P(.18, .45 + j * .13), P(.22, .49 + j * .13)], fill=((90, 200, 120, 255) if j == 0 else (120, 120, 120, 255)))
            d.line([P(.3, .47 + j * .13), P(.78, .47 + j * .13)], fill=(150, 150, 150, 255), width=lw)
        lab = "VERIFICA ONLINE · SCHEMA"
    elif name == "weekly85":
        d.rectangle([P(.22, .08), P(.78, .9)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.22, .08), P(.78, .22)], fill=(40, 60, 100, 255))
        d.text(P(.5, .15), "SETTIMANALE", font=f(.05), fill=WHT, anchor="mm")
        d.rectangle([P(.28, .28), P(.72, .56)], fill=(190, 180, 160, 255), outline=INK, width=lw)
        for q in range(5): d.line([P(.28, .62 + q * .05), P(.72 - (q % 2) * .1, .62 + q * .05)], fill=(90, 80, 70, 255), width=lw)
        lab = "RIVISTA · RICOSTRUZIONE"
    elif name == "tv85":
        d.rectangle([P(.14, .2), P(.86, .74)], fill=(80, 60, 40, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.2, .26), P(.68, .68)], radius=int(S * .04), fill=(150, 170, 160, 255), outline=INK, width=lw)
        _big(d, P, lw, .44, .68, .34)
        d.ellipse([P(.73, .32), P(.8, .39)], fill=GD); d.ellipse([P(.73, .46), P(.8, .53)], fill=GD)
        d.line([P(.4, .2), P(.3, .06)], fill=INK, width=lw); d.line([P(.6, .2), P(.7, .06)], fill=INK, width=lw)
        lab = "IN TV · 1959"
    else:
        return None
    if lab: d.text(P(.5, .96), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c85[k] = out
    return out

_prev_icon_85 = fx.icon
def _icon_85(name, size, color=None):
    if isinstance(name, str):
        m = spic85(name, size)
        if m is not None: return m
    return _prev_icon_85(name, size, color)
fx.icon = _icon_85
for _m in (g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_85
    except Exception: pass
try:
    import fx as _fxm; _fxm.icon = _icon_85
except Exception: pass

NEW85 = ["fred85", "fred85_q", "surgeon85", "cyr85", "monk85", "brother85", "chaplain85", "guard85", "teacher85", "prof85", "masks85", "names85",
         "destroyer85", "cabin85", "textbook85", "scalpel85", "tooth85", "stretcher85", "bullet85", "signal85", "paper85", "mother85", "border85",
         "beer85", "island85", "cutter85", "magazine85", "prison85", "dossier85", "commission85", "cert85", "college85", "abbey85", "film85",
         "bookc85", "vacuum85", "rules85", "albo85", "weekly85", "tv85"]
