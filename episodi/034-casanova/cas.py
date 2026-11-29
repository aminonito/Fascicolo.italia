# Elementi grafici del caso 034 (Giacomo Casanova e l'evasione dai Piombi, 1755-1756): sbarra appuntita, Bibbia col piatto di pasta,
# tetto di piombo, abbaino, gondola, cella bassa, corda di lenzuola, ruota della lotteria, manoscritto, violino, sezione del Palazzo Ducale.
# Tutto disegnato da codice: nessuna foto, nessun ritratto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "033-pontecorvo"))
from pnt import *
import pnt, fx

WPL.update({"Venezia": (12.34, 45.44), "Mestre": (12.24, 45.49), "Treviso": (12.24, 45.67), "Padova": (11.88, 45.41), "Bolzano": (11.35, 46.50),
            "Monaco": (11.58, 48.14), "Augusta": (10.90, 48.37), "Strasburgo": (7.75, 48.58), "Parigi": (2.35, 48.86), "Dux": (13.75, 50.60),
            "Lione": (4.84, 45.76), "Amsterdam": (4.90, 52.37), "Praga": (14.42, 50.08), "Dresda": (13.74, 51.05), "Vienna": (16.37, 48.21),
            "Berlino": (13.40, 52.52), "San Pietroburgo": (30.32, 59.94), "Lipsia": (12.37, 51.34), "Wiesbaden": (8.24, 50.08),
            "Feltre": (11.91, 46.02), "Trento": (11.12, 46.07), "Londra": (-0.13, 51.51), "Madrid": (-3.70, 40.42), "Varsavia": (21.01, 52.23)})

IRON = (150, 156, 166, 255); IRD = (90, 96, 106, 255); LEAD = (128, 138, 150, 255); LEADD = (92, 100, 112, 255)
WD = (126, 88, 52, 255); WDD = (88, 60, 36, 255); CRM = (236, 226, 200, 255); BUT = (240, 200, 80, 255)
_c34 = {}
def spic34(name, size):
    k = (name, size)
    if k in _c34: return _c34[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 50)
    if name == "spike":
        d.polygon([P(.14, .80), P(.20, .86), P(.80, .26), P(.74, .20)], fill=IRON)
        d.polygon([P(.74, .20), P(.80, .26), P(.92, .08)], fill=(200, 206, 214, 255))
        d.line([P(.17, .83), P(.77, .23)], fill=IRD, width=lw)
        for j in range(4):
            x = .26 + j * .1; d.line([P(x, .77 - j * .1), P(x + .04, .81 - j * .1)], fill=IRD, width=lw // 2)
    elif name == "bible_pasta":
        d.rectangle([P(.10, .56), P(.90, .86)], fill=(70, 40, 30, 255))
        d.rectangle([P(.12, .58), P(.88, .66)], fill=(230, 220, 190, 255))
        d.rectangle([P(.10, .66), P(.90, .86)], fill=(84, 48, 34, 255))
        d.line([P(.50, .70), P(.50, .82)], fill=GD2, width=lw); d.line([P(.45, .74), P(.55, .74)], fill=GD2, width=lw)
        d.ellipse([P(.16, .30), P(.84, .62)], fill=(240, 240, 236, 255), outline=(180, 180, 176, 255), width=lw)
        d.ellipse([P(.24, .34), P(.76, .56)], fill=(236, 190, 90, 255))
        for j in range(9):
            x = .30 + (j % 5) * .1; y = .40 + (j // 5) * .07
            d.arc([P(x - .05, y - .03), P(x + .05, y + .05)], 200, 340, fill=(250, 220, 130, 255), width=lw)
        d.ellipse([P(.44, .38), P(.56, .44)], fill=BUT)
        d.line([P(.18, .84), P(.82, .84)], fill=IRON, width=lw)
    elif name == "leadroof":
        d.polygon([P(.04, .70), P(.50, .22), P(.96, .70)], fill=LEAD)
        for j in range(1, 6):
            x = .04 + j * .46 / 6; d.line([P(x, .70 - (x - .04) * .48 / .46 * 1.0 + .0), P(x, .70)], fill=LEADD, width=lw)
        for j in range(1, 6):
            x = .50 + j * .46 / 6; d.line([P(x, .22 + (x - .50) * 1.04), P(x, .70)], fill=LEADD, width=lw)
        d.rectangle([P(.04, .70), P(.96, .92)], fill=(210, 190, 160, 255))
        for j in range(5): d.rectangle([P(.10 + j * .17, .76), P(.18 + j * .17, .88)], fill=(60, 50, 44, 255))
    elif name == "dormer":
        d.polygon([P(.0, .80), P(.5, .30), P(1.0, .80)], fill=LEAD)
        d.polygon([P(.28, .80), P(.28, .44), P(.50, .26), P(.72, .44), P(.72, .80)], fill=(200, 184, 156, 255))
        d.rectangle([P(.36, .48), P(.64, .78)], fill=(40, 46, 60, 255))
        for x in (.43, .50, .57): d.line([P(x, .48), P(x, .78)], fill=IRON, width=lw)
        d.line([P(.36, .62), P(.64, .62)], fill=IRON, width=lw)
    elif name == "gondola":
        d.polygon([P(.04, .54), P(.14, .66), P(.86, .66), P(.98, .44), P(.92, .44), P(.84, .58), P(.16, .58), P(.08, .48)], fill=(26, 26, 30, 255))
        d.polygon([P(.90, .30), P(.98, .30), P(.98, .46), P(.92, .46)], fill=(200, 200, 206, 255))
        d.line([P(.24, .58), P(.36, .20)], fill=WD, width=lw)
        d.ellipse([P(.30, .10), P(.40, .20)], fill=(230, 200, 160, 255)); d.rectangle([P(.31, .20), P(.39, .44)], fill=(40, 40, 50, 255))
        for j in range(4): d.arc([P(.02 + j * .25, .66), P(.26 + j * .25, .80)], 200, 340, fill=(90, 150, 200, 255), width=lw)
    elif name == "lowcell":
        d.rectangle([P(.06, .20), P(.94, .88)], fill=(70, 60, 54, 255))
        d.polygon([P(.06, .20), P(.94, .20), P(.94, .34), P(.06, .34)], fill=LEAD)
        d.line([P(.02, .34), P(.98, .34)], fill=RD2, width=lw)
        d.ellipse([P(.30, .38), P(.42, .50)], fill=(230, 200, 160, 255))
        d.polygon([P(.30, .50), P(.50, .52), P(.56, .86), P(.28, .86)], fill=(40, 40, 50, 255))
        d.rectangle([P(.66, .60), P(.90, .86)], fill=WD)
    elif name == "sheets":
        pts = [(.50, .06)]
        for j in range(1, 9): pts.append((.50 + (.08 if j % 2 else -.08), .06 + j * .11))
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]): d.line([P(x0, y0), P(x1, y1)], fill=CRM, width=lw * 3)
        for x, y in pts[1:-1]: d.ellipse([P(x - .05, y - .035), P(x + .05, y + .035)], fill=(210, 200, 176, 255))
    elif name == "lottery":
        d.ellipse([P(.18, .10), P(.82, .74)], fill=(200, 170, 90, 255), outline=WDD, width=lw * 2)
        for a in range(0, 360, 45):
            r = math.radians(a); d.line([P(.50, .42), P(.50 + .30 * math.cos(r), .42 + .30 * math.sin(r))], fill=WDD, width=lw)
        d.ellipse([P(.44, .36), P(.56, .48)], fill=WDD)
        d.polygon([P(.30, .92), P(.40, .70), P(.60, .70), P(.70, .92)], fill=WD)
        for j, x in enumerate((.30, .44, .58, .72)):
            d.ellipse([P(x - .05, .80 - (j % 2) * .02), P(x + .05, .90 - (j % 2) * .02)], fill=WH)
    elif name == "manuscript":
        for j in range(5):
            o = j * .025
            d.rectangle([P(.20 + o, .14 + o), P(.80 + o, .88 + o)], fill=(236 - j * 6, 226 - j * 6, 196 - j * 6, 255), outline=(160, 140, 110, 255), width=lw // 2)
        for j in range(10):
            y = .26 + j * .055; d.line([P(.30, y), P(.84 - (j % 3) * .06, y)], fill=(90, 80, 110, 255), width=lw // 2)
    elif name == "violin":
        d.ellipse([P(.30, .50), P(.70, .90)], fill=(170, 90, 40, 255)); d.ellipse([P(.34, .26), P(.66, .56)], fill=(170, 90, 40, 255))
        d.rectangle([P(.46, .06), P(.54, .50)], fill=(50, 30, 20, 255)); d.ellipse([P(.43, .02), P(.57, .10)], fill=(50, 30, 20, 255))
        for x in (.48, .52): d.line([P(x, .08), P(x, .80)], fill=(230, 220, 190, 255), width=max(1, lw // 3))
        d.line([P(.10, .70), P(.90, .30)], fill=(200, 180, 140, 255), width=lw)
    elif name == "vinegar":
        d.rectangle([P(.40, .06), P(.60, .20)], fill=WD)
        d.polygon([P(.42, .20), P(.58, .20), P(.70, .36), P(.70, .90), P(.30, .90), P(.30, .36)], fill=(120, 60, 70, 230))
        d.rectangle([P(.34, .52), P(.66, .72)], fill=CRM)
        d.text(P(.50, .62), "ACETO", font=font(OSW, int(S * .07), 700), fill=INKC, anchor="mm")
    elif name == "saint":
        d.rectangle([P(.20, .08), P(.80, .92)], fill=CRM, outline=WDD, width=lw)
        d.ellipse([P(.38, .18), P(.62, .42)], outline=GD2, width=lw)
        d.ellipse([P(.42, .22), P(.58, .38)], fill=(210, 180, 150, 255))
        d.polygon([P(.36, .44), P(.64, .44), P(.70, .84), P(.30, .84)], fill=(90, 110, 160, 255))
    elif name == "hole":
        for j in range(5):
            d.rectangle([P(.04, .20 + j * .14), P(.96, .32 + j * .14)], fill=WD if j % 2 else (140, 100, 62, 255), outline=WDD, width=lw // 2)
        d.ellipse([P(.32, .40), P(.68, .70)], fill=(14, 12, 12, 255))
    elif name == "carriage":
        d.rounded_rectangle([P(.20, .24), P(.80, .64)], radius=S * .05, fill=(60, 50, 40, 255))
        d.rectangle([P(.30, .32), P(.48, .48)], fill=(160, 190, 210, 255)); d.rectangle([P(.54, .32), P(.72, .48)], fill=(160, 190, 210, 255))
        for cx in (.30, .70):
            d.ellipse([P(cx - .13, .58), P(cx + .13, .84)], outline=WD, width=lw * 2)
            d.ellipse([P(cx - .02, .69), P(cx + .02, .73)], fill=WD)
    elif name == "chairs3":
        for j, x in enumerate((.20, .50, .80)):
            d.rectangle([P(x - .10, .20), P(x + .10, .62)], fill=(110, 30, 34, 255), outline=GD2, width=lw // 2)
            d.rectangle([P(x - .13, .60), P(x + .13, .68)], fill=WDD)
            d.line([P(x - .10, .68), P(x - .10, .90)], fill=WDD, width=lw); d.line([P(x + .10, .68), P(x + .10, .90)], fill=WDD, width=lw)
    elif name == "lion":
        d.rectangle([P(.10, .10), P(.90, .90)], fill=(120, 30, 34, 255))
        d.text(P(.50, .50), "S. M.", font=font(SERIF, int(S * .2)), fill=GD2, anchor="mm")
    elif name == "chocolate":
        d.polygon([P(.24, .30), P(.76, .30), P(.70, .80), P(.30, .80)], fill=CRM)
        d.ellipse([P(.24, .24), P(.76, .36)], fill=(90, 50, 30, 255))
        d.arc([P(.66, .40), P(.90, .64)], 270, 90, fill=CRM, width=lw * 2)
        d.ellipse([P(.14, .78), P(.86, .90)], fill=(220, 210, 190, 255))
    elif name == "mailbox":
        d.rectangle([P(.16, .10), P(.84, .90)], fill=(200, 184, 150, 255), outline=WDD, width=lw)
        d.ellipse([P(.30, .22), P(.70, .62)], fill=(150, 130, 100, 255))
        d.rectangle([P(.34, .70), P(.66, .76)], fill=(20, 20, 20, 255))
    elif name == "dish":
        d.ellipse([P(.08, .40), P(.92, .80)], fill=(240, 240, 236, 255), outline=(180, 180, 176, 255), width=lw)
        d.ellipse([P(.20, .46), P(.80, .72)], fill=(236, 190, 90, 255))
        for j in range(9):
            x = .28 + (j % 5) * .11; y = .52 + (j // 5) * .08
            d.arc([P(x - .05, y - .03), P(x + .05, y + .05)], 200, 340, fill=(250, 220, 130, 255), width=lw)
        d.ellipse([P(.44, .50), P(.56, .56)], fill=BUT)
    elif name == "coat":
        d.polygon([P(.30, .14), P(.70, .14), P(.84, .40), P(.90, .90), P(.10, .90), P(.16, .40)], fill=(110, 30, 40, 255))
        d.polygon([P(.40, .14), P(.60, .14), P(.54, .60), P(.46, .60)], fill=CRM)
        for j in range(5): d.ellipse([P(.60, .30 + j * .1), P(.64, .34 + j * .1)], fill=GD2)
        d.line([P(.16, .40), P(.10, .80)], fill=GD2, width=lw); d.line([P(.84, .40), P(.90, .80)], fill=GD2, width=lw)
    elif name == "bundle34":
        d.ellipse([P(.16, .34), P(.84, .88)], fill=(200, 180, 140, 255), outline=WDD, width=lw)
        d.polygon([P(.40, .36), P(.50, .14), P(.60, .36)], fill=(200, 180, 140, 255), outline=WDD)
        d.line([P(.36, .40), P(.64, .40)], fill=WDD, width=lw * 2)
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c34[k] = im; return im

_prev_icon_34 = fx.icon
def _icon_34(name, size, color=None):
    if isinstance(name, str):
        m = spic34(name, size)
        if m is not None: return m
    return _prev_icon_34(name, size, color)
fx.icon = _icon_34

def cover_folder34(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 43, 0.6); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, w - 30, h - 30], outline=(120, 90, 50, 255), width=3)
    d.text((w / 2, h * .28), "FASCICOLO N. 034", font=font(TYPE, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .50), "L'EVASIONE DAI PIOMBI", font=font(SERIF, int(w * .066)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .66), "VENEZIA · 1755-1756", font=font(TYPE, int(w * .05)), fill=(90, 70, 50, 255), anchor="mm")
    recon_label(d, w, h)
    return im

# ---------- SCENOGRAFIA PRINCIPALE: sezione schematica del Palazzo Ducale ----------
# n: 0 = il palazzo; 1 = la cella dei Piombi; 2 = il buco sotto il letto; 3 = la cella di Balbi e il soffitto;
#    4 = sul tetto; 5 = l'abbaino e le stanze; 6 = la scala e la porta; 7 = la gondola
_pal = {}
def palace_img(n, W_=1500, H_=640):
    if (n, W_, H_) in _pal: return _pal[(n, W_, H_)]
    S = 2; w, h = W_ * S, H_ * S
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    X = lambda a: a * w; Y = lambda b: b * h
    lab = lambda xy, t, c=WH, s=22: d.text((X(xy[0]), Y(xy[1])), t, font=font(OSW, s * S, 600), fill=c, anchor="mm")
    # acqua del rio e cortile
    d.rectangle([X(0), Y(.90), X(.14), Y(1)], fill=(50, 90, 130, 255))
    # corpo del palazzo
    d.rectangle([X(.14), Y(.30), X(.86), Y(.92)], fill=(214, 196, 166, 255), outline=(120, 100, 80, 255), width=3 * S)
    # tetto di piombo
    d.polygon([X(.12), Y(.30), X(.50), Y(.04), X(.88), Y(.30)], fill=LEAD, outline=LEADD)
    for j in range(1, 12):
        x = .12 + j * .76 / 12; yt = .30 - (0.26 * (1 - abs(x - .5) / .38))
        d.line([X(x), Y(yt), X(x), Y(.30)], fill=LEADD, width=2 * S)
    # piani
    for y in (.44, .62, .78):
        d.line([X(.14), Y(y), X(.86), Y(y)], fill=(150, 126, 100, 255), width=3 * S)
    # celle dei Piombi (sotto il tetto)
    for j in range(6):
        x0 = .22 + j * .095
        hl = (n in (1, 2) and j == 2) or (n == 3 and j in (2, 3))
        d.rectangle([X(x0), Y(.31), X(x0 + .08), Y(.43)], fill=(150, 60, 50, 255) if hl else (110, 96, 84, 255), outline=(70, 60, 50, 255), width=2 * S)
    lab((.50, .265), "I PIOMBI · CELLE SOTTO IL TETTO", WH, 20)
    lab((.50, .53), "SALE DEL PALAZZO", (90, 70, 50, 255), 22)
    lab((.50, .70), "ARCHIVI E UFFICI", (90, 70, 50, 255), 22)
    lab((.50, .85), "CORTILE E SCALE", (90, 70, 50, 255), 22)
    d.rectangle([X(.80), Y(.80), X(.84), Y(.92)], fill=(90, 60, 36, 255))   # porta
    for j in range(5):  # scala
        d.rectangle([X(.66 + j * .02), Y(.90 - j * .022), X(.78), Y(.92 - j * .022)], fill=(170, 150, 126, 255))
    route = []
    if n == 2:
        d.ellipse([X(.425), Y(.415), X(.455), Y(.445)], fill=(10, 10, 10, 255))
        d.line([X(.44), Y(.43), X(.44), Y(.52)], fill=RD2, width=4 * S)
        lab((.25, .50), "IL BUCO · 1° PIANO", RD2, 20)
    if n == 3:
        d.line([X(.54), Y(.31), X(.54), Y(.27)], fill=RD2, width=5 * S)
        lab((.76, .50), "LA CELLA DI BALBI", RD2, 20)
    if n >= 4:
        route = [(.54, .36), (.54, .25), (.66, .17), (.74, .22)]
    if n >= 5:
        route += [(.74, .33), (.62, .52), (.38, .70)]
    if n >= 6:
        route += [(.66, .84), (.80, .86), (.86, .90)]
    if n >= 7:
        route += [(.08, .95)]
    if route:
        pts = [(X(a), Y(b)) for a, b in route]
        for p, q in zip(pts, pts[1:]):
            L = math.dist(p, q); k = max(1, int(L / (18 * S)))
            for j in range(0, k, 2):
                a0 = j / k; a1 = min(1, (j + 1) / k)
                d.line([(p[0] + (q[0] - p[0]) * a0, p[1] + (q[1] - p[1]) * a0), (p[0] + (q[0] - p[0]) * a1, p[1] + (q[1] - p[1]) * a1)], fill=RD2, width=5 * S)
        ex, ey = pts[-1]; d.ellipse([ex - 12 * S, ey - 12 * S, ex + 12 * S, ey + 12 * S], fill=RD2)
    if n == 4: lab((.74, .10), "SUL TETTO · NOTTE 31 OTTOBRE 1756", GD2, 22)
    if n == 5: lab((.25, .60), "L'ABBAINO E LE STANZE", GD2, 22)
    if n == 6: lab((.72, .74), "LA SCALA E LA PORTA", GD2, 22)
    if n >= 7: lab((.07, .84), "LA GONDOLA", GD2, 20)
    if n >= 4:
        dm = fx.icon("dormer", 70 * S); im.alpha_composite(dm, (int(X(.74) - 35 * S), int(Y(.22) - 50 * S)))
    lab((.07, .97), "RIO DI PALAZZO", (200, 220, 240, 255), 18)
    im = im.resize((W_, H_), Image.LANCZOS); _pal[(n, W_, H_)] = im
    return im
