# Elementi grafici del caso 092 (il colpo della Lloyds di Baker Street, Londra, settembre 1971).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("091-tiara", "090-edalji", "079-hatton", "049-donazione", "048-rimet", "055-cavalli", "064-tavola-doria", "070-oro-troia"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g91 import *
import g91, fx, fi

WPL.update({"Baker Street": (-0.1575, 51.5228), "Wimpole Street": (-0.1490, 51.5195), "Scotland Yard": (-0.1335, 51.4988),
            "Old Bailey": (-0.1019, 51.5155), "Marylebone Lane": (-0.1495, 51.5160), "Londra": (-0.13, 51.51), "Francia": (2.35, 48.86),
            "Italia": (12.5, 41.9), "Svizzera": (7.45, 46.95)})

_c92 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
STEEL = (150, 156, 166, 255); STEEL2 = (96, 102, 112, 255); CONC = (128, 124, 116, 255); SKIN = (214, 178, 150, 255)
NAVY = (36, 44, 78, 255); BRICK = (150, 78, 60, 255); EARTH = (110, 84, 60, 255); EARTH2 = (84, 62, 44, 255); GRN = (50, 110, 70, 255)
DARK = (34, 36, 42, 255); LGT = (250, 230, 150, 255)


def _walkie(d, P, lw, cx, cy, s, f=None):
    d.rectangle([P(cx - .1 * s, cy - .25 * s), P(cx + .1 * s, cy + .3 * s)], fill=(46, 48, 54, 255), outline=INK, width=lw)
    d.line([P(cx + .06 * s, cy - .25 * s), P(cx + .06 * s, cy - .55 * s)], fill=INK, width=lw * 2)
    d.ellipse([P(cx + .04 * s, cy - .58 * s), P(cx + .08 * s, cy - .54 * s)], fill=RD)
    for k in range(5):
        y = cy - .17 * s + k * .045 * s
        d.line([P(cx - .07 * s, y), P(cx + .07 * s, y)], fill=GRY, width=lw)
    d.rectangle([P(cx - .06 * s, cy + .08 * s), P(cx + .06 * s, cy + .16 * s)], fill=(120, 170, 120, 255), outline=INK)
    d.ellipse([P(cx - .03 * s, cy + .2 * s), P(cx + .03 * s, cy + .26 * s)], fill=RD, outline=INK)


def _waves(d, P, lw, cx, cy, r0, n=3, col=GD, a0=-50, a1=50):
    for k in range(n):
        r = r0 + k * .05
        d.arc([P(cx - r, cy - r), P(cx + r, cy + r)], a0, a1, fill=col, width=lw * 2)


def _person(d, P, lw, x, y, s, coat=NAVY, hat=None):
    d.rectangle([P(x - .09 * s, y + .2 * s), P(x + .09 * s, y + .62 * s)], fill=coat, outline=INK, width=lw)
    d.ellipse([P(x - .065 * s, y + .02 * s), P(x + .065 * s, y + .18 * s)], fill=SKIN, outline=INK, width=lw)
    if hat == "cap":
        d.rectangle([P(x - .075 * s, y - .01 * s), P(x + .075 * s, y + .06 * s)], fill=NAVY, outline=INK)
    elif hat == "helmet":
        d.polygon([P(x - .07 * s, y + .06 * s), P(x, y - .12 * s), P(x + .07 * s, y + .06 * s)], fill=NAVY, outline=INK)
        d.ellipse([P(x - .015 * s, y - .04 * s), P(x + .015 * s, y - .01 * s)], fill=GD)


def _shopfront(d, P, lw, x0, y0, x1, y1, name, f, col, door=True, closed=False):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=col, outline=INK, width=lw)
    d.rectangle([P(x0, y0), P(x1, y0 + .07)], fill=DARK, outline=INK, width=lw)
    d.text(P((x0 + x1) / 2, y0 + .035), name, font=f, fill=PAP, anchor="mm")
    d.rectangle([P(x0 + .02, y0 + .11), P(x1 - .02, y1 - .14)], fill=(170, 200, 210, 255), outline=INK, width=lw)
    if door:
        dx = (x0 + x1) / 2
        d.rectangle([P(dx - .03, y1 - .14), P(dx + .03, y1)], fill=(80, 60, 44, 255), outline=INK, width=lw)
    if closed:
        d.rectangle([P(x0 + .03, y0 + .16), P(x1 - .03, y0 + .25)], fill=PAP, outline=INK)
        d.text(P((x0 + x1) / 2, y0 + .205), "CHIUSO PER LAVORI", font=font(OSW, max(8, int(f.size * .62)), 700), fill=RD, anchor="mm")


def spic92(name, size):
    k = (name, size)
    if k in _c92: return _c92[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    lab = None
    if name == "radio92":          # ricevitore da radioamatore con cuffie
        d.rectangle([P(.12, .34), P(.88, .78)], fill=(70, 60, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.17, .39), P(.6, .56)], fill=LGT, outline=INK, width=lw)
        for k_ in range(9):
            x = .2 + k_ * .045; d.line([P(x, .42), P(x, .45 + (k_ % 2) * .03)], fill=INK, width=lw)
        d.line([P(.38, .4), P(.38, .55)], fill=RD, width=lw * 2)
        for x in (.69, .8):
            d.ellipse([P(x - .045, .42), P(x + .045, .51)], fill=STEEL, outline=INK, width=lw)
        for x in (.22, .32, .42, .52):
            d.ellipse([P(x - .025, .63), P(x + .025, .69)], fill=STEEL2, outline=INK)
        d.arc([P(.6, .08), P(.92, .4)], 180, 360, fill=INK, width=lw * 3)
        d.ellipse([P(.57, .2), P(.65, .32)], fill=DARK); d.ellipse([P(.87, .2), P(.95, .32)], fill=DARK)
        _waves(d, P, lw, .3, .3, .06, 3, GD, 200, 340)
        lab = "IL RICEVITORE · SCHEMA"
    elif name == "walkie92":
        _walkie(d, P, lw, .5, .55, 1.1); _waves(d, P, lw, .58, .0 + .0, .1, 0)
        _waves(d, P, lw, .565, -.05 + .1, .1, 3, GD, -60, 20)
        lab = "WALKIE-TALKIE · SCHEMA"
    elif name == "walkie92_2":        # due walkie-talkie che si parlano
        _walkie(d, P, lw, .25, .6, .9); _walkie(d, P, lw, .75, .6, .9)
        for k_ in range(3):
            d.arc([P(.38 + k_ * .04, .25), P(.62 - k_ * .04, .45)], 200, 340, fill=GD, width=lw * 2)
        lab = "LA VEDETTA E LA BANDA"
    elif name == "tape92":            # registratore a cassette
        d.rectangle([P(.1, .3), P(.9, .76)], fill=(50, 52, 58, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .36), P(.8, .6)], fill=(200, 196, 186, 255), outline=INK, width=lw)
        for x in (.36, .64):
            d.ellipse([P(x - .07, .41), P(x + .07, .55)], fill=DARK, outline=INK, width=lw)
            d.ellipse([P(x - .025, .455), P(x + .025, .505)], fill=PAP)
        for j, x in enumerate((.24, .36, .48, .6, .72)):
            d.rectangle([P(x - .045, .64), P(x + .045, .71)], fill=(RD if j == 0 else STEEL), outline=INK)
        d.ellipse([P(.78, .18), P(.86, .26)], fill=RD); d.text(P(.7, .22), "REC", font=f(.06), fill=RD, anchor="mm")
        lab = "LA REGISTRAZIONE · SCHEMA"
    elif name == "bakerst92":         # facciata: Le Sac, Chicken Inn, Lloyds
        d.rectangle([P(.02, .86), P(.98, .9)], fill=GRY)
        _shopfront(d, P, lw, .03, .3, .3, .86, "LE SAC", f(.04), (120, 80, 60, 255), closed=True)
        _shopfront(d, P, lw, .32, .3, .6, .86, "CHICKEN INN", f(.038), (170, 120, 50, 255))
        d.rectangle([P(.62, .14), P(.97, .86)], fill=STONE, outline=INK, width=lw)
        d.rectangle([P(.62, .14), P(.97, .23)], fill=GRN, outline=INK, width=lw)
        d.text(P(.795, .185), "LLOYDS BANK", font=f(.042), fill=PAP, anchor="mm")
        for x in (.67, .755, .84):
            d.rectangle([P(x, .3), P(x + .06, .48)], fill=(170, 200, 210, 255), outline=INK)
        d.rectangle([P(.76, .62), P(.83, .86)], fill=(80, 60, 44, 255), outline=INK, width=lw)
        d.text(P(.165, .25), "N. 189", font=f(.035), fill=PAP, anchor="mm"); d.text(P(.795, .09), "N. 185", font=f(.035), fill=PAP, anchor="mm")
        lab = "BAKER STREET · SCHEMA NON IN SCALA"
    elif name == "holmes92":          # cappello da cacciatore, pipa e lente: il personaggio letterario
        d.ellipse([P(.22, .3), P(.78, .62)], fill=(150, 120, 80, 255), outline=INK, width=lw)
        d.polygon([P(.2, .5), P(.08, .58), P(.3, .58)], fill=(130, 100, 64, 255), outline=INK)
        d.polygon([P(.8, .5), P(.92, .58), P(.7, .58)], fill=(130, 100, 64, 255), outline=INK)
        for x in (.32, .44, .56, .68):
            d.line([P(x, .34), P(x - .03, .6)], fill=(110, 84, 50, 255), width=lw)
        d.ellipse([P(.47, .26), P(.53, .32)], fill=(110, 84, 50, 255))
        d.line([P(.3, .78), P(.52, .74)], fill=(60, 40, 30, 255), width=lw * 3)
        d.rectangle([P(.5, .68), P(.58, .78)], fill=(60, 40, 30, 255))
        d.ellipse([P(.64, .64), P(.8, .8)], outline=INK, width=lw * 2); d.line([P(.78, .78), P(.88, .88)], fill=INK, width=lw * 3)
        lab = "SHERLOCK HOLMES · PERSONAGGIO LETTERARIO"
    elif name == "book92":            # il racconto del 1891
        d.polygon([P(.18, .2), P(.5, .26), P(.5, .82), P(.18, .76)], fill=PAP, outline=INK)
        d.polygon([P(.82, .2), P(.5, .26), P(.5, .82), P(.82, .76)], fill=(226, 214, 186, 255), outline=INK)
        d.text(P(.34, .38), "LA LEGA", font=f(.045), fill=INK, anchor="mm"); d.text(P(.34, .45), "DEI CAPELLI", font=f(.04), fill=INK, anchor="mm")
        d.text(P(.34, .52), "ROSSI", font=f(.06), fill=RD, anchor="mm"); d.text(P(.34, .64), "1891", font=f(.05), fill=INK, anchor="mm")
        for y in range(34, 74, 5): d.line([P(.55, y / 100), P(.77, y / 100 + .01)], fill=GRY, width=lw)
        d.ellipse([P(.6, .52), P(.74, .6)], fill=RD)
        lab = "UN RACCONTO DI CONAN DOYLE"
    elif name == "umbrella92":        # misure con l'ombrello
        d.arc([P(.2, .2), P(.8, .6)], 180, 360, fill=INK, width=lw * 3)
        d.pieslice([P(.2, .2), P(.8, .6)], 180, 360, fill=(40, 40, 46, 255), outline=INK)
        d.line([P(.5, .4), P(.5, .82)], fill=INK, width=lw * 2); d.arc([P(.5, .76), P(.6, .86)], 0, 180, fill=INK, width=lw * 2)
        d.rectangle([P(.1, .88), P(.9, .93)], fill=GD, outline=INK)
        for k_ in range(17):
            x = .1 + k_ * .05; d.line([P(x, .88), P(x, .9 + (k_ % 2) * .015)], fill=INK, width=lw)
        lab = None
        d.text(P(.5, .12), "MISURARE IL CAVEAU", font=f(.05), fill=PAP, anchor="mm")
    elif name == "account92":         # libretto di conto
        d.rectangle([P(.2, .2), P(.8, .78)], fill=(40, 90, 60, 255), outline=INK, width=lw)
        d.rectangle([P(.26, .3), P(.74, .5)], fill=PAP, outline=INK)
        d.text(P(.5, .36), "CONTO CORRENTE", font=f(.042), fill=INK, anchor="mm"); d.text(P(.5, .44), "DEPOSITO £ 500", font=f(.05), fill=RD, anchor="mm")
        d.text(P(.5, .64), "DICEMBRE 1970", font=f(.05), fill=PAP, anchor="mm")
        lab = "UN CLIENTE QUALUNQUE"
    elif name == "lease92":           # contratto d'affitto
        d.rectangle([P(.2, .1), P(.8, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "CONTRATTO D'AFFITTO", font=f(.05), fill=INK, anchor="mm")
        d.text(P(.5, .29), "LE SAC · BAKER STREET", font=f(.04), fill=INK, anchor="mm")
        for y in range(36, 64, 5): d.line([P(.27, y / 100), P(.73, y / 100)], fill=GRY, width=lw)
        d.text(P(.5, .69), "£ 10.000 · MAGGIO 1971", font=f(.045), fill=RD, anchor="mm")
        d.line([P(.3, .79), P(.42, .76), P(.5, .8), P(.62, .75)], fill=NAVY, width=lw * 2)
        d.text(P(.5, .83), "firma: B. WOLFE", font=font(COURR, int(S * .035)), fill=INK, anchor="mm")
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "closed92":          # cartello in vetrina
        d.line([P(.3, .1), P(.5, .26), P(.7, .1)], fill=INK, width=lw * 2)
        d.rectangle([P(.12, .26), P(.88, .64)], fill=PAP, outline=INK, width=lw * 2)
        d.text(P(.5, .38), "CHIUSO", font=f(.11), fill=RD, anchor="mm"); d.text(P(.5, .53), "PER RINNOVO LOCALI", font=f(.055), fill=INK, anchor="mm")
        lab = "LA VETRINA DI LE SAC"
    elif name == "rubble92":          # sacchi di terra
        for j, (x, y) in enumerate(((.25, .7), (.45, .72), (.65, .7), (.35, .55), (.55, .56), (.45, .42))):
            d.ellipse([P(x - .12, y - .08), P(x + .12, y + .08)], fill=(150, 130, 96, 255), outline=INK, width=lw)
            d.line([P(x - .03, y - .08), P(x + .03, y - .08)], fill=INK, width=lw * 2)
        d.text(P(.5, .2), "8 TONNELLATE", font=f(.09), fill=GD, anchor="mm")
        lab = "TERRA E MACERIE · SCHEMA"
    elif name == "tunnel92":          # sezione del tunnel con l'omino che scava
        d.rectangle([P(.02, .1), P(.98, .9)], fill=EARTH, outline=INK, width=lw)
        d.rectangle([P(.06, .45), P(.94, .7)], fill=(30, 26, 22, 255), outline=INK, width=lw)
        _person(d, P, lw, .7, .45, .45, coat=(90, 90, 96, 255))
        d.line([P(.76, .6), P(.9, .5)], fill=GRY, width=lw * 3)
        d.ellipse([P(.18, .5), P(.26, .58)], fill=LGT)
        d.text(P(.5, .27), "12 METRI CIRCA", font=f(.08), fill=PAP, anchor="mm")
        lab = "IL TUNNEL · SCHEMA"
    elif name == "lookout92":         # vedetta sul tetto
        d.rectangle([P(.05, .55), P(.95, .92)], fill=BRICK, outline=INK, width=lw)
        for y in (.64, .74, .84):
            d.line([P(.05, y), P(.95, y)], fill=(110, 56, 44, 255), width=lw)
        d.rectangle([P(.7, .38), P(.8, .55)], fill=BRICK, outline=INK)
        d.rectangle([P(.3, .28), P(.46, .55)], fill=NAVY, outline=INK, width=lw)
        d.ellipse([P(.32, .14), P(.44, .28)], fill=SKIN, outline=INK, width=lw)
        _walkie(d, P, lw, .51, .3, .3)
        d.ellipse([P(.82, .06), P(.92, .16)], fill=PAP)
        lab = "LA VEDETTA SUL TETTO"
    elif name == "timelock92":        # porta del caveau con orologio
        d.rectangle([P(.1, .08), P(.9, .84)], fill=CONC, outline=INK, width=lw)
        d.rectangle([P(.2, .14), P(.8, .78)], fill=STEEL, outline=INK, width=lw * 2)
        d.ellipse([P(.38, .3), P(.62, .54)], fill=PAP, outline=INK, width=lw * 2)
        d.line([P(.5, .42), P(.5, .33)], fill=INK, width=lw * 2); d.line([P(.5, .42), P(.57, .45)], fill=RD, width=lw * 2)
        d.text(P(.5, .66), "APRE LUNEDÌ", font=f(.05), fill=INK, anchor="mm")
        lab = "SERRATURA A TEMPO · SCHEMA"
    elif name == "banks92":           # 750 banche
        for j in range(5):
            for i in range(7):
                x = .1 + i * .13; y = .12 + j * .15
                d.polygon([P(x - .05, y + .03), P(x, y), P(x + .05, y + .03)], fill=STONE, outline=INK)
                d.rectangle([P(x - .045, y + .03), P(x + .045, y + .1)], fill=STONE, outline=INK)
                if (i + j) % 3 != 2: d.line([P(x - .02, y + .07), P(x - .005, y + .09), P(x + .03, y + .045)], fill=GRN, width=lw * 2)
        d.rectangle([P(.2, .82), P(.8, .9)], fill=(20, 18, 16, 230)); d.text(P(.5, .86), "750 BANCHE DA CONTROLLARE", font=f(.042), fill=GD, anchor="mm")
        lab = None
    elif name == "radius92":          # cerchio di ricerca intorno a Wimpole Street
        d.rectangle([P(.04, .04), P(.96, .9)], fill=(30, 34, 40, 255), outline=(120, 110, 90, 255), width=lw)
        for g in range(1, 10):
            d.line([P(.04 + g * .1, .04), P(.04 + g * .1, .9)], fill=(40, 46, 54, 255)); d.line([P(.04, .04 + g * .09), P(.96, .04 + g * .09)], fill=(40, 46, 54, 255))
        d.ellipse([P(.14, .1), P(.86, .82)], outline=RD, width=lw * 2)
        import random as _r
        rr = _r.Random(92)
        for _ in range(140):
            a = rr.random() * 6.283; r = math.sqrt(rr.random()) * .34
            x = .5 + r * math.cos(a); y = .46 + r * math.sin(a)
            d.ellipse([P(x - .006, y - .006), P(x + .006, y + .006)], fill=GD)
        d.ellipse([P(.485, .445), P(.515, .475)], fill=RD, outline=INK)
        d.text(P(.5, .52), "WIMPOLE ST.", font=f(.035), fill=PAP, anchor="mm")
        lab = "RAGGIO DI RICERCA · SCHEMA NON IN SCALA"
    elif name == "van92":             # furgone di rilevamento radio
        d.rectangle([P(.1, .38), P(.7, .7)], fill=(60, 70, 110, 255), outline=INK, width=lw)
        d.polygon([P(.7, .46), P(.84, .46), P(.9, .58), P(.9, .7), P(.7, .7)], fill=(60, 70, 110, 255), outline=INK)
        d.rectangle([P(.74, .49), P(.84, .57)], fill=(170, 200, 210, 255), outline=INK)
        for x in (.25, .75): d.ellipse([P(x - .07, .64), P(x + .07, .78)], fill=DARK, outline=INK, width=lw)
        d.line([P(.4, .38), P(.4, .2)], fill=INK, width=lw * 2); d.ellipse([P(.33, .14), P(.47, .22)], outline=INK, width=lw * 2)
        d.text(P(.4, .54), "RILEVAMENTO", font=f(.045), fill=PAP, anchor="mm")
        lab = "LE SQUADRE ERANO IN FERIE"
    elif name == "wall92":            # la scritta sul muro del caveau
        d.rectangle([P(.04, .14), P(.96, .82)], fill=CONC, outline=INK, width=lw)
        for y in (.3, .46, .62):
            d.line([P(.04, y), P(.96, y)], fill=(110, 106, 98, 255), width=lw)
        d.text(P(.5, .4), "«CHE CI PROVI", font=font(SERIF, int(S * .075)), fill=RD, anchor="mm")
        d.text(P(.5, .55), "SHERLOCK HOLMES»", font=font(SERIF, int(S * .075)), fill=RD, anchor="mm")
        lab = "LA SCRITTA NEL CAVEAU · RICOSTRUZIONE"
    elif name == "cheque92":          # assegno di ringraziamento
        d.rectangle([P(.06, .3), P(.94, .7)], fill=(220, 230, 210, 255), outline=INK, width=lw)
        d.text(P(.12, .36), "LLOYDS BANK", font=f(.045), fill=GRN, anchor="lm")
        d.text(P(.12, .48), "PAGATE A: R. ROWLANDS", font=font(COURR, int(S * .04)), fill=INK, anchor="lm")
        d.rectangle([P(.62, .52), P(.9, .62)], fill=PAP, outline=INK); d.text(P(.76, .57), "£ 2.500", font=f(.06), fill=RD, anchor="mm")
        d.text(P(.12, .64), "RICOSTRUZIONE GRAFICA", font=font(COURR, int(S * .03)), fill=GRY, anchor="lm")
        lab = "IL GRAZIE DELLA BANCA"
    elif name == "archive92":         # faldoni sigillati
        for j, x in enumerate((.2, .4, .6)):
            d.rectangle([P(x, .25), P(x + .18, .78)], fill=(190, 160, 110, 255), outline=INK, width=lw)
            d.rectangle([P(x + .03, .32), P(x + .15, .42)], fill=PAP, outline=INK)
        d.rectangle([P(.1, .5), P(.9, .62)], fill=RD, outline=INK, width=lw)
        d.text(P(.5, .56), "CHIUSO FINO AL 2071", font=f(.06), fill=PAP, anchor="mm")
        lab = "ARCHIVI NAZIONALI · SCHEMA"
    elif name == "dnotice92":         # giornale con fascia nera
        d.rectangle([P(.14, .12), P(.86, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "THE DAILY ...", font=font(SERIF, int(S * .06)), fill=INK, anchor="mm")
        d.line([P(.18, .26), P(.82, .26)], fill=INK, width=lw)
        d.rectangle([P(.18, .3), P(.82, .44)], fill=INK)
        for y in range(50, 82, 5): d.line([P(.2, y / 100), P(.8, y / 100)], fill=GRY, width=lw)
        d.text(P(.5, .37), "D-NOTICE?", font=f(.07), fill=RD, anchor="mm")
        lab = "UNA CENSURA MAI PROVATA"
    elif name == "notes92":           # banconote in sterline
        for j in range(4):
            x0 = .16 + j * .05; y0 = .3 + j * .06
            d.rectangle([P(x0, y0), P(x0 + .56, y0 + .26)], fill=(196, 170, 110, 255), outline=INK, width=lw)
            d.ellipse([P(x0 + .36, y0 + .05), P(x0 + .5, y0 + .21)], outline=INK, width=lw)
            d.text(P(x0 + .16, y0 + .13), "£", font=f(.1), fill=INK, anchor="mm")
        lab = "STERLINE · SCHEMA"
    elif name == "gangji92":          # borsa consegnata
        _person(d, P, lw, .28, .22, .9, coat=NAVY); _person(d, P, lw, .72, .22, .9, coat=(90, 70, 50, 255))
        d.rectangle([P(.44, .62), P(.56, .72)], fill=(90, 60, 40, 255), outline=INK, width=lw)
        d.arc([P(.46, .56), P(.54, .66)], 180, 360, fill=INK, width=lw * 2)
        d.ellipse([P(.06, .06), P(.2, .2)], outline=GD, width=lw * 2); d.line([P(.18, .18), P(.24, .24)], fill=GD, width=lw * 3)
        lab = "LA CONSEGNA OSSERVATA"
    elif name == "rowlands92":        # sagoma a letto con radio
        d.rectangle([P(.08, .56), P(.92, .74)], fill=(150, 120, 90, 255), outline=INK, width=lw)
        d.rectangle([P(.08, .48), P(.18, .8)], fill=(110, 80, 60, 255), outline=INK)
        d.rectangle([P(.2, .5), P(.86, .6)], fill=(200, 196, 220, 255), outline=INK)
        d.ellipse([P(.22, .38), P(.34, .5)], fill=SKIN, outline=INK, width=lw)
        d.rectangle([P(.6, .3), P(.86, .46)], fill=(70, 60, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.63, .33), P(.76, .4)], fill=LGT)
        _waves(d, P, lw, .73, .25, .06, 3, GD, 200, 340)
        d.ellipse([P(.8, .06), P(.9, .16)], fill=PAP)
        lab = "SABATO, 23:00 · SAGOMA"
    elif name == "phonecall92":       # telefono e stazione di polizia
        d.rectangle([P(.12, .5), P(.5, .78)], fill=(40, 40, 46, 255), outline=INK, width=lw)
        d.ellipse([P(.2, .55), P(.42, .75)], fill=STEEL, outline=INK, width=lw)
        d.arc([P(.1, .32), P(.52, .6)], 180, 360, fill=INK, width=lw * 5)
        d.rectangle([P(.6, .3), P(.9, .78)], fill=(36, 44, 78, 255), outline=INK, width=lw)
        d.rectangle([P(.6, .22), P(.9, .3)], fill=(30, 60, 140, 255)); d.text(P(.75, .26), "POLICE", font=f(.04), fill=PAP, anchor="mm")
        d.rectangle([P(.7, .56), P(.8, .78)], fill=(80, 60, 44, 255))
        lab = "LA PRIMA TELEFONATA"
    elif name == "flyingsquad92":     # agenti in ascolto
        _person(d, P, lw, .25, .3, .9, coat=(70, 70, 76, 255)); _person(d, P, lw, .5, .26, .95, coat=(50, 50, 56, 255))
        d.rectangle([P(.62, .56), P(.92, .76)], fill=(50, 52, 58, 255), outline=INK, width=lw)
        for x in (.7, .84): d.ellipse([P(x - .04, .6), P(x + .04, .68)], fill=DARK, outline=INK)
        d.text(P(.5, .14), "FLYING SQUAD", font=f(.07), fill=GD, anchor="mm")
        lab = "IN ASCOLTO FINO ALLE 8:30"
    elif name == "detectives92":      # 120 investigatori
        for j in range(3):
            for i in range(6):
                _person(d, P, lw, .12 + i * .15, .18 + j * .22, .45, coat=(60 + 10 * j, 60, 70, 255))
        d.text(P(.5, .9), "FINO A 120 INVESTIGATORI", font=f(.05), fill=GD, anchor="mm")
        lab = None
    elif name == "pub92":
        d.rectangle([P(.1, .26), P(.9, .84)], fill=(70, 40, 30, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .18), P(.9, .28)], fill=DARK, outline=INK); d.text(P(.5, .23), "THE ... PUB", font=f(.05), fill=GD, anchor="mm")
        for x in (.2, .62): d.rectangle([P(x, .36), P(x + .18, .6)], fill=LGT, outline=INK)
        d.rectangle([P(.44, .5), P(.56, .84)], fill=(40, 26, 20, 255), outline=INK)
        lab = "UNA TRACCIA DAGLI INFORMATORI"
    elif name == "lance92":           # attrezzi che falliscono (generico)
        d.rectangle([P(.1, .6), P(.9, .8)], fill=CONC, outline=INK, width=lw)
        d.rectangle([P(.38, .3), P(.62, .6)], fill=(170, 60, 40, 255), outline=INK, width=lw)
        d.text(P(.5, .45), "?", font=f(.15), fill=PAP, anchor="mm")
        for x in (.2, .8): d.line([P(x - .05, .2), P(x + .05, .3)], fill=RD, width=lw * 3); d.line([P(x + .05, .2), P(x - .05, .3)], fill=RD, width=lw * 3)
        lab = "I PRIMI TENTATIVI FALLISCONO"
    elif name == "noise92":           # rumore coperto dal traffico
        d.rectangle([P(.06, .6), P(.94, .64)], fill=GRY)
        for x in (.22, .62):
            d.rectangle([P(x, .44), P(x + .24, .6)], fill=(170, 40, 40, 255), outline=INK, width=lw)
            d.rectangle([P(x + .02, .46), P(x + .22, .52)], fill=(170, 200, 210, 255))
            for xx in (x + .05, x + .19): d.ellipse([P(xx - .03, .56), P(xx + .03, .62)], fill=DARK)
        _waves(d, P, lw, .5, .3, .06, 3, GD, 180, 360)
        lab = "IL TRAFFICO DEL SABATO"
    elif name == "hole92":            # buco nel pavimento del caveau visto dall'alto
        d.rectangle([P(.1, .1), P(.9, .86)], fill=(150, 146, 136, 255), outline=INK, width=lw)
        for g in range(1, 8): d.line([P(.1 + g * .1, .1), P(.1 + g * .1, .86)], fill=(130, 126, 118, 255))
        d.polygon([P(.4, .38), P(.6, .36), P(.63, .55), P(.42, .6)], fill=(20, 16, 14, 255), outline=INK)
        d.text(P(.5, .76), "30 × 36 CM CIRCA", font=f(.05), fill=INK, anchor="mm")
        lab = "IL BUCO NEL PAVIMENTO · SCHEMA"
    elif name == "owner92":           # titolare di cassetta che non dichiara
        _person(d, P, lw, .35, .2, 1.1, coat=(60, 60, 70, 255))
        d.rectangle([P(.6, .4), P(.9, .7)], fill=STEEL, outline=INK, width=lw)
        d.ellipse([P(.72, .5), P(.78, .56)], fill=INK)
        d.text(P(.75, .3), "?", font=f(.14), fill=GD, anchor="mm")
        lab = "COSA C'ERA DENTRO?"
    elif name == "court92":           # Old Bailey stilizzato
        d.polygon([P(.1, .32), P(.5, .14), P(.9, .32)], fill=STONE, outline=INK)
        d.rectangle([P(.12, .32), P(.88, .8)], fill=STONE, outline=INK, width=lw)
        for x in (.2, .35, .5, .65, .8): d.rectangle([P(x - .03, .36), P(x + .03, .76)], fill=(220, 212, 196, 255), outline=INK)
        d.line([P(.5, .14), P(.5, .04)], fill=INK, width=lw * 2); d.ellipse([P(.46, .02), P(.54, .08)], fill=GD)
        lab = "OLD BAILEY · GENNAIO 1973"
    elif name == "sentence92":        # quattro condanne
        for j, (nm, yy) in enumerate((("GAVIN", "12"), ("STEPHENS", "12"), ("TUCKER", "12"), ("WOLFE", "8"))):
            y = .16 + j * .18
            d.rectangle([P(.1, y), P(.9, y + .14)], fill=PAP, outline=INK, width=lw)
            d.text(P(.15, y + .07), nm, font=f(.06), fill=INK, anchor="lm"); d.text(P(.85, y + .07), yy + " ANNI", font=f(.06), fill=RD, anchor="rm")
        lab = "LE CONDANNE · 1973"
    elif name == "film92":            # ciak + pellicola, film del 2008
        d.rectangle([P(.16, .36), P(.84, .8)], fill=DARK, outline=INK, width=lw)
        d.polygon([P(.16, .36), P(.84, .24), P(.86, .32), P(.18, .44)], fill=PAP, outline=INK)
        for k_ in range(6): d.line([P(.24 + k_ * .1, .35 - k_ * .017), P(.3 + k_ * .1, .42 - k_ * .017)], fill=INK, width=lw * 3)
        d.text(P(.5, .58), "2008", font=f(.12), fill=GD, anchor="mm"); d.text(P(.5, .7), "UN FILM, NON LA STORIA", font=f(.045), fill=PAP, anchor="mm")
        lab = "«THE BANK JOB» · FINZIONE"
    elif name == "lawsuit92":         # causa civile
        d.rectangle([P(.2, .14), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .24), "CAUSA CIVILE", font=f(.06), fill=INK, anchor="mm"); d.text(P(.5, .33), "CLIENTI CONTRO LA BANCA", font=f(.04), fill=INK, anchor="mm")
        for y in range(42, 70, 5): d.line([P(.27, y / 100), P(.73, y / 100)], fill=GRY, width=lw)
        d.text(P(.5, .77), "1973 · 1977", font=f(.06), fill=RD, anchor="mm")
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "alarm92":           # sensori del pavimento spenti
        d.rectangle([P(.1, .62), P(.9, .8)], fill=CONC, outline=INK, width=lw)
        for x in (.25, .5, .75):
            d.rectangle([P(x - .05, .52), P(x + .05, .62)], fill=STEEL2, outline=INK)
            d.ellipse([P(x - .02, .55), P(x + .02, .59)], fill=GRY)
        d.text(P(.5, .3), "OFF", font=f(.16), fill=RD, anchor="mm")
        lab = "SENSORI DEL PAVIMENTO SPENTI"
    elif name == "roadworks92":       # lavori stradali
        d.rectangle([P(.05, .72), P(.95, .78)], fill=GRY)
        for x in (.2, .45, .7):
            d.polygon([P(x, .72), P(x + .06, .5), P(x + .12, .72)], fill=(230, 120, 30, 255), outline=INK)
            d.rectangle([P(x + .03, .6), P(x + .09, .63)], fill=PAP)
        d.rectangle([P(.1, .3), P(.9, .44)], fill=(230, 190, 40, 255), outline=INK, width=lw)
        d.text(P(.5, .37), "LAVORI IN CORSO", font=f(.07), fill=INK, anchor="mm")
        lab = "FALSI ALLARMI IN ESTATE"
    elif name == "waiter92":          # cameriere che sente rumori
        _person(d, P, lw, .4, .2, 1.0, coat=(230, 230, 230, 255))
        _waves(d, P, lw, .6, .3, .06, 3, GD, -60, 60)
        d.text(P(.8, .3), "?!", font=f(.12), fill=GD, anchor="mm")
        lab = "UN CAMERIERE SENTE RUMORI"
    elif name == "lastmsg92":         # ultima trasmissione
        _walkie(d, P, lw, .25, .6, .8)
        d.rounded_rectangle([P(.42, .26), P(.95, .62)], radius=S * .03, fill=PAP, outline=INK, width=lw)
        d.text(P(.685, .37), "«PASSIAMO", font=f(.055), fill=INK, anchor="mm"); d.text(P(.685, .49), "ALL'ALTRO CANALE»", font=f(.05), fill=INK, anchor="mm")
        lab = "DOMENICA MATTINA"
    elif name == "split92":           # discussione sulla pausa
        _walkie(d, P, lw, .22, .6, .8); _walkie(d, P, lw, .78, .6, .8)
        d.rounded_rectangle([P(.06, .08), P(.5, .3)], radius=S * .03, fill=PAP, outline=INK, width=lw)
        d.text(P(.28, .19), "«BASTA, VADO»", font=f(.045), fill=INK, anchor="mm")
        d.rounded_rectangle([P(.5, .32), P(.94, .54)], radius=S * .03, fill=PAP, outline=INK, width=lw)
        d.text(P(.72, .43), "«RESTA ANCORA»", font=f(.045), fill=RD, anchor="mm")
        lab = "LA LITE ALLA RADIO · RICOSTRUZIONE"
    elif name == "fiveyears92":       # costume e scudetto: le due versioni dell'incasso
        d.text(P(.5, .3), "£ 500.000", font=f(.11), fill=PAP, anchor="mm")
        d.text(P(.5, .46), "?", font=f(.12), fill=GD, anchor="mm")
        d.text(P(.5, .64), "£ 3.000.000", font=f(.11), fill=RD, anchor="mm")
        lab = "LE STIME NON COINCIDONO"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c92[k] = out
    return out


_prev_icon_92 = fx.icon
def _icon_92(name, size, color=None):
    if isinstance(name, str):
        m = spic92(name, size)
        if m is not None: return m
    return _prev_icon_92(name, size, color)
fx.icon = _icon_92
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_92
        except Exception: pass


def sec92_img(n, W_=1400, H_=640):
    """SCENOGRAFIA PRINCIPALE: sezione di Baker Street (schema non in scala) che si arricchisce capitolo dopo capitolo.
    1 strada e negozi · 2 cantina di Le Sac · 3 tunnel a metà · 4 tunnel completo · 5 buco nel caveau · 6 vedetta e radio
    7 polizia alla porta, banda dentro · 8 lunedì: cassette aperte"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    gy = 300
    d.rectangle([0, gy, W_, H_], fill=EARTH2)
    d.rectangle([0, gy - 6, W_, gy], fill=GRY)
    fo = font(OSW, 28, 700); fs = font(COURR, 22)
    # facciate
    bl = [(60, 380, "LE SAC", (120, 80, 60, 255)), (400, 720, "CHICKEN INN", (170, 120, 50, 255)), (760, 1340, "LLOYDS BANK", STONE)]
    for (x0, x1, nm, col) in bl:
        top = 90 if nm == "LLOYDS BANK" else 130
        d.rectangle([x0, top, x1, gy - 6], fill=col, outline=INK, width=3)
        d.rectangle([x0, top, x1, top + 40], fill=(GRN if nm == "LLOYDS BANK" else DARK))
        d.text(((x0 + x1) / 2, top + 20), nm, font=fo, fill=PAP, anchor="mm")
    if n >= 2:
        d.rectangle([80, 150 + 30, 360, 230], fill=PAP, outline=INK); d.text((220, 205), "CHIUSO PER LAVORI", font=font(OSW, 26, 700), fill=RD, anchor="mm")
    # cantine
    d.rectangle([60, gy + 20, 380, gy + 150], fill=(60, 50, 42, 255), outline=INK, width=2)
    d.text((220, gy + 40), "CANTINA DI LE SAC", font=fs, fill=PAP, anchor="mm")
    d.rectangle([400, gy + 20, 720, gy + 120], fill=(60, 50, 42, 255), outline=INK, width=2)
    d.text((560, gy + 40), "CANTINA DEL RISTORANTE", font=fs, fill=PAP, anchor="mm")
    # caveau
    vx0, vx1, vy0, vy1 = 820, 1300, gy + 20, gy + 170
    d.rectangle([vx0, vy0, vx1, vy1], fill=(70, 74, 82, 255), outline=INK, width=4)
    d.rectangle([vx0 - 10, vy1, vx1 + 10, vy1 + 34], fill=CONC, outline=INK, width=2)
    d.text((vx0 + 90, vy1 + 17), "PAVIMENTO IN CEMENTO ARMATO", font=font(COURR, 18), fill=INK, anchor="lm")
    d.text(((vx0 + vx1) / 2, vy0 + 22), "IL CAVEAU", font=fo, fill=PAP, anchor="mm")
    # cassette
    nb = 0
    for j in range(3):
        for i in range(9):
            x = vx0 + 30 + i * 50; y = vy0 + 44 + j * 34
            op = n >= 8 and (i + j) % 4 != 0 or (n >= 5 and n < 8 and i > 5 and (i + j) % 2 == 0)
            d.rectangle([x, y, x + 42, y + 28], fill=((24, 22, 20, 255) if op else STEEL), outline=INK)
            nb += 1
    # porta con serratura a tempo
    d.rectangle([vx1 - 8, vy0 + 40, vx1 + 6, vy1 - 10], fill=STEEL2, outline=INK)
    if n == 7:
        d.ellipse([vx1 - 230, vy0 - 90, vx1 - 180, vy0 - 40], fill=PAP, outline=INK, width=3)
        d.line([(vx1 - 205, vy0 - 65), (vx1 - 205, vy0 - 82)], fill=INK, width=3); d.line([(vx1 - 205, vy0 - 65), (vx1 - 192, vy0 - 60)], fill=RD, width=3)
        for k_, x in enumerate((1180, 1240)):
            d.rectangle([x - 12, 230, x + 12, gy - 8], fill=NAVY, outline=INK); d.ellipse([x - 12, 204, x + 12, 230], fill=SKIN, outline=INK)
        d.text((1060, 190), "POLIZIA ALLA PORTA · DOMENICA", font=font(OSW, 22, 700), fill=RD, anchor="mm")
    # tunnel
    ty0, ty1 = gy + 250, gy + 295
    if n >= 3:
        tx1 = 560 if n == 3 else 860
        d.rectangle([300, gy + 150, 340, ty0], fill=(24, 20, 16, 255))
        d.rectangle([300, ty0, tx1, ty1], fill=(24, 20, 16, 255), outline=(200, 160, 100, 255), width=2)
        if n == 3:
            d.rectangle([tx1 - 30, ty0 + 5, tx1 - 10, ty1 - 5], fill=NAVY)
        d.text(((300 + tx1) / 2, ty0 - 18), "TUNNEL · CIRCA 12 METRI" if n >= 4 else "IL TUNNEL AVANZA", font=font(OSW, 24, 700), fill=GD, anchor="mm")
    if n >= 2:
        for k_ in range(4):
            d.ellipse([90 + k_ * 50, gy + 110, 140 + k_ * 50, gy + 145], fill=(150, 130, 96, 255), outline=INK)
        d.text((220, gy + 90), "TERRA NEI SACCHI", font=font(COURR, 18), fill=PAP, anchor="mm")
    if n >= 4:
        d.rectangle([840, vy1 + 34, 900, ty0], fill=(24, 20, 16, 255))
    if n >= 5:
        d.rectangle([852, vy1 - 4, 888, vy1 + 34], fill=(10, 8, 6, 255)); d.text((800, vy1 + 17), "BUCO", anchor="rm", font=font(OSW, 22, 700), fill=RD) if False else d.text((800, vy1 + 17), "BUCO", font=font(OSW, 22, 700), fill=RD, anchor="rm")
    if n >= 6:
        d.rectangle([150, 100, 176, 130], fill=NAVY); d.ellipse([150, 76, 176, 102], fill=SKIN, outline=INK)
        for r in (30, 50, 70):
            d.arc([163 - r, 100 - r, 163 + r, 100 + r], 290, 350, fill=GD, width=3)
        d.text((200, 66), "VEDETTA CON WALKIE-TALKIE", font=font(OSW, 22, 700), fill=GD, anchor="lm")
    if n >= 7 and n < 8:
        d.text((1380, 622), "LA BANDA È ANCORA DENTRO?", font=font(OSW, 24, 700), fill=RD, anchor="rs")
    if n >= 8:
        d.text((1380, 622), "LUNEDÌ: CIRCA 260 CASSETTE APERTE", font=font(OSW, 24, 700), fill=RD, anchor="rs")
    d.text((20, 622), "SCHEMA · SEZIONE NON IN SCALA · RICOSTRUZIONE", font=font(OSW, 24, 700), fill=GD, anchor="ls")
    return im
