# Elementi grafici del caso 100 (lo scandalo Horizon delle Poste britanniche, 1999-2024).
# Tutto disegnato da codice: persone come SAGOME, uffici e schermi come SCHEMI generici. Nessuna foto, nessun logo reale (niente marchi Post Office o Fujitsu).
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("099-breitwieser", "098-piltdown", "097-bancorio", "096-whitney"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g99 import *
import g99, fx, fi

WPL.update({"Londra": (-0.13, 51.51), "Llandudno": (-3.83, 53.32), "Craig-y-Don": (-3.81, 53.32), "Bridlington": (-0.19, 54.08), "Hull": (-0.34, 53.74),
            "Anglesey": (-4.33, 53.27), "Caernarfon": (-4.27, 53.14), "Surrey": (-0.45, 51.32), "South Warnborough": (-0.97, 51.23), "Fenny Compton": (-1.38, 52.17),
            "Guildford": (-0.57, 51.24), "Edimburgo": (-3.19, 55.95), "Belfast": (-5.93, 54.60), "Cardiff": (-3.18, 51.48), "Birmingham": (-1.89, 52.48),
            "Manchester": (-2.24, 53.48), "Bransholme": (-0.33, 53.79), "Gaerwen": (-4.27, 53.22)})

_c100 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
DARK = (34, 36, 42, 255); WOOD = (150, 104, 62, 255); SCR = (40, 70, 60, 255); GLOW = (120, 230, 150, 255); BLU = (60, 110, 190, 255)
POST = (190, 40, 40, 255); WHT = (240, 238, 232, 255)


def _screen(d, P, x0, y0, x1, y1, lw, lines, red_last=True):
    d.rectangle([P(x0 - .03, y0 - .03), P(x1 + .03, y1 + .03)], fill=(70, 72, 78, 255), outline=INK, width=lw)
    d.rectangle([P(x0, y0), P(x1, y1)], fill=SCR, outline=INK, width=lw)
    d.rectangle([P((x0 + x1) / 2 - .05, y1 + .03), P((x0 + x1) / 2 + .05, y1 + .1)], fill=(70, 72, 78, 255), outline=INK, width=lw)
    d.rectangle([P((x0 + x1) / 2 - .16, y1 + .1), P((x0 + x1) / 2 + .16, y1 + .13)], fill=(70, 72, 78, 255), outline=INK, width=lw)
    return d


def spic100(name, size):
    k = (name, size)
    if k in _c100: return _c100[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    fc = lambda r: font(COURR, int(S * r))
    lab = None
    if name == "po100":  # un ufficio postale di paese, generico
        d.rectangle([P(.1, .34), P(.9, .86)], fill=(225, 215, 195, 255), outline=INK, width=lw)
        d.polygon([P(.06, .34), P(.5, .14), P(.94, .34)], fill=(120, 80, 70, 255), outline=INK)
        d.rectangle([P(.14, .38), P(.86, .48)], fill=POST, outline=INK, width=lw)
        d.text(P(.5, .43), "UFFICIO POSTALE", font=f(.06), fill=WHT, anchor="mm")
        d.rectangle([P(.16, .54), P(.5, .78)], fill=(170, 200, 220, 255), outline=INK, width=lw)
        d.rectangle([P(.6, .56), P(.78, .86)], fill=WOOD, outline=INK, width=lw)
        d.rounded_rectangle([P(.82, .66), P(.9, .86)], radius=int(S * .02), fill=POST, outline=INK, width=lw)
        lab = "UNA FILIALE DI PAESE · SCHEMA"
    elif name == "terminal100":
        _screen(d, P, .14, .16, .86, .62, lw, [])
        for j, t in enumerate(["CONTABILITÀ FILIALE", "INCASSI   £ 4.210,00", "CASSA     £ 3.170,00"]):
            d.text(P(.19, .24 + j * .09), t, font=fc(.05), fill=GLOW, anchor="lm")
        d.text(P(.19, .52), "DIFFERENZA  -£ ?", font=fc(.055), fill=(250, 110, 90, 255), anchor="lm")
        d.rectangle([P(.2, .8), P(.8, .88)], fill=(90, 92, 98, 255), outline=INK, width=lw)
        lab = "IL TERMINALE · SCHEMA · CIFRE DI ESEMPIO"
    elif name == "short100":
        _screen(d, P, .14, .16, .86, .62, lw, [])
        d.text(P(.5, .3), "AMMANCO", font=f(.09), fill=(250, 110, 90, 255), anchor="mm")
        d.text(P(.5, .46), "-£", font=f(.13), fill=(250, 110, 90, 255), anchor="mm")
        d.rectangle([P(.2, .8), P(.8, .88)], fill=(90, 92, 98, 255), outline=INK, width=lw)
        lab = "SOLDI CHE MANCANO · SOLO SULLO SCHERMO"
    elif name == "bug100":
        _screen(d, P, .14, .16, .86, .62, lw, [])
        d.ellipse([P(.42, .28), P(.58, .5)], fill=(30, 30, 30, 255), outline=GLOW, width=lw)
        for s_ in (-1, 1):
            for y in (.32, .39, .46):
                d.line([P(.5 + s_ * .07, y), P(.5 + s_ * .16, y - .03)], fill=GLOW, width=lw)
        d.text(P(.5, .56), "ERRORE", font=f(.05), fill=(250, 110, 90, 255), anchor="mm")
        lab = "UN DIFETTO DEL SISTEMA · SCHEMA"
    elif name == "remote100":
        _screen(d, P, .08, .22, .42, .5, lw, [])
        _screen(d, P, .58, .22, .92, .5, lw, [])
        d.text(P(.25, .36), "FILIALE", font=f(.05), fill=GLOW, anchor="mm")
        d.text(P(.75, .36), "ASSISTENZA", font=f(.05), fill=GLOW, anchor="mm")
        d.line([P(.58, .62), P(.42, .62)], fill=RD, width=lw * 3)
        d.polygon([P(.42, .58), P(.36, .62), P(.42, .66)], fill=RD)
        d.text(P(.5, .76), "MODIFICHE A DISTANZA", font=f(.055), fill=PAP, anchor="mm")
        lab = "ACCESSO REMOTO · SCHEMA"
    elif name == "helpline100":
        d.rounded_rectangle([P(.2, .4), P(.5, .86)], radius=int(S * .04), fill=DARK, outline=INK, width=lw)
        d.arc([P(.16, .2), P(.54, .6)], 200, 340, fill=DARK, width=lw * 6)
        d.rounded_rectangle([P(.46, .14), P(.94, .4)], radius=int(S * .04), fill=PAP, outline=INK, width=lw)
        d.polygon([P(.52, .4), P(.5, .5), P(.6, .4)], fill=PAP, outline=INK)
        d.text(P(.7, .22), "«È L'UNICO", font=f(.05), fill=INK, anchor="mm")
        d.text(P(.7, .3), "CASO»", font=f(.05), fill=RD, anchor="mm")
        lab = "IL NUMERO DI ASSISTENZA · SCHEMA"
    elif name == "letter100":
        d.rectangle([P(.2, .1), P(.8, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .18), "AVVISO", font=f(.07), fill=INK, anchor="mm")
        for j in range(7): d.line([P(.27, .3 + j * .06), P(.73, .3 + j * .06)], fill=GRY, width=lw)
        d.text(P(.5, .76), "RIPIANARE", font=f(.06), fill=RD, anchor="mm")
        lab = "LA RICHIESTA DI PAGARE · RICOSTRUZIONE"
    elif name == "law100":
        d.rectangle([P(.2, .1), P(.8, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "LEGGE", font=f(.08), fill=INK, anchor="mm")
        d.text(P(.5, .3), "2024", font=f(.08), fill=RD, anchor="mm")
        for j in range(5): d.line([P(.27, .42 + j * .06), P(.73, .42 + j * .06)], fill=GRY, width=lw)
        d.ellipse([P(.56, .7), P(.74, .86)], fill=RD, outline=INK, width=lw)
        lab = "LA LEGGE CHE ANNULLA LE CONDANNE"
    elif name == "tv100":
        d.rectangle([P(.1, .2), P(.9, .72)], fill=(70, 72, 78, 255), outline=INK, width=lw)
        d.rectangle([P(.15, .25), P(.85, .67)], fill=(30, 40, 60, 255))
        for j, x in enumerate((.3, .5, .7)):
            d.ellipse([P(x - .04, .36), P(x + .04, .44)], fill=PAP); d.rectangle([P(x - .06, .45), P(x + .06, .62)], fill=PAP)
        d.line([P(.4, .72), P(.34, .84)], fill=INK, width=lw * 2); d.line([P(.6, .72), P(.66, .84)], fill=INK, width=lw * 2)
        lab = "LA SERIE IN TV · SCHEMA"
    elif name == "comp100":
        d.rectangle([P(.1, .3), P(.9, .72)], fill=(230, 240, 225, 255), outline=INK, width=lw)
        d.text(P(.5, .44), "RISARCIMENTO", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .58), "£ 600.000", font=f(.1), fill=RD, anchor="mm")
        lab = "L'OFFERTA FISSA · SCHEMA"
    elif name == "shop100":
        d.rectangle([P(.1, .4), P(.9, .86)], fill=(220, 210, 190, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .3), P(.9, .4)], fill=BLU, outline=INK, width=lw)
        d.text(P(.5, .35), "NEGOZIO · POSTA", font=f(.055), fill=WHT, anchor="mm")
        for x in (.16, .54): d.rectangle([P(x, .48), P(x + .3, .7)], fill=(170, 200, 220, 255), outline=INK, width=lw)
        lab = "NEGOZIO E SPORTELLO INSIEME"
    elif name == "jfsa100":
        d.rectangle([P(.14, .56), P(.86, .64)], fill=WOOD, outline=INK, width=lw)
        for j, x in enumerate((.2, .35, .5, .65, .8)):
            d.ellipse([P(x - .05, .3), P(x + .05, .4)], fill=(80, 84, 92, 255), outline=INK, width=lw)
            d.pieslice([P(x - .08, .4), P(x + .08, .66)], 180, 360, fill=(80, 84, 92, 255), outline=INK)
        d.text(P(.5, .78), "FENNY COMPTON · 2009", font=f(.06), fill=GD, anchor="mm")
        lab = "LA PRIMA RIUNIONE · SCHEMA"
    elif name == "inquiry100":
        d.rectangle([P(.1, .5), P(.9, .62)], fill=WOOD, outline=INK, width=lw)
        d.ellipse([P(.45, .26), P(.55, .36)], fill=(80, 84, 92, 255), outline=INK, width=lw)
        d.pieslice([P(.42, .36), P(.58, .56)], 180, 360, fill=(80, 84, 92, 255), outline=INK)
        for x in (.2, .8): d.rectangle([P(x - .06, .3), P(x + .06, .5)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .76), "INCHIESTA PUBBLICA", font=f(.06), fill=GD, anchor="mm")
        lab = "SIR WYN WILLIAMS · SCHEMA"
    elif name == "report100":
        for j in range(3):
            d.rectangle([P(.24 + j * .05, .14 + j * .04), P(.7 + j * .05, .84 + j * .02)], fill=PAP, outline=INK, width=lw)
        d.text(P(.57, .3), "RELAZIONE", font=f(.06), fill=INK, anchor="mm")
        d.text(P(.57, .4), "VOLUME 1", font=f(.06), fill=RD, anchor="mm")
        d.text(P(.57, .5), "8 LUGLIO 2025", font=f(.045), fill=INK, anchor="mm")
        lab = "IL PRIMO RAPPORTO DELL'INCHIESTA"
    elif name == "quashed100":
        d.rectangle([P(.2, .1), P(.8, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "CONDANNA", font=f(.07), fill=INK, anchor="mm")
        for j in range(5): d.line([P(.27, .32 + j * .06), P(.73, .32 + j * .06)], fill=GRY, width=lw)
        d.line([P(.22, .14), P(.78, .84)], fill=RD, width=lw * 4); d.line([P(.78, .14), P(.22, .84)], fill=RD, width=lw * 4)
        d.text(P(.5, .76), "ANNULLATA", font=f(.08), fill=RD, anchor="mm")
        lab = "CONDANNA ANNULLATA"
    elif name == "pay100":
        d.rectangle([P(.14, .3), P(.86, .7)], fill=(210, 230, 200, 255), outline=INK, width=lw)
        d.ellipse([P(.4, .38), P(.6, .62)], outline=INK, width=lw)
        d.text(P(.5, .5), "£", font=f(.12), fill=INK, anchor="mm")
        d.text(P(.5, .8), "DI TASCA PROPRIA", font=f(.06), fill=RD, anchor="mm")
        lab = "PAGARE L'AMMANCO"
    elif name == "mp100":
        d.rectangle([P(.14, .5), P(.86, .84)], fill=(120, 110, 96, 255), outline=INK, width=lw)
        for x in (.22, .36, .5, .64, .78): d.rectangle([P(x - .04, .3), P(x + .04, .5)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        d.polygon([P(.1, .3), P(.5, .14), P(.9, .3)], fill=(150, 140, 120, 255), outline=INK)
        lab = "IL PARLAMENTO · SCHEMA"
    elif name == "police100":
        d.rectangle([P(.2, .2), P(.8, .86)], fill=(40, 60, 110, 255), outline=INK, width=lw)
        d.text(P(.5, .32), "INDAGINE", font=f(.07), fill=WHT, anchor="mm")
        d.text(P(.5, .44), "DI POLIZIA", font=f(.07), fill=WHT, anchor="mm")
        d.text(P(.5, .62), "NESSUNA", font=f(.07), fill=GD, anchor="mm")
        d.text(P(.5, .72), "ACCUSA FORMALE", font=f(.055), fill=GD, anchor="mm")
        lab = "AL 30 NOVEMBRE 2026"
    elif name == "card100":
        d.rounded_rectangle([P(.14, .3), P(.86, .72)], radius=int(S * .04), fill=(70, 120, 180, 255), outline=INK, width=lw)
        d.rectangle([P(.2, .4), P(.34, .52)], fill=GD, outline=INK, width=lw)
        d.text(P(.5, .64), "CARTA SUSSIDI", font=f(.06), fill=WHT, anchor="mm")
        lab = "LA CARTA ELETTRONICA · SCHEMA"
    elif name == "cash100":
        for j in range(4):
            d.rectangle([P(.2 + j * .03, .3 + j * .08), P(.72 + j * .03, .56 + j * .08)], fill=(150, 190, 150, 255), outline=INK, width=lw)
        d.text(P(.55, .67), "£", font=f(.12), fill=INK, anchor="mm")
        lab = "CONTANTE · SCHEMA"
    elif name == "contract100":
        d.rectangle([P(.22, .1), P(.78, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "CONTRATTO", font=f(.07), fill=INK, anchor="mm")
        for j in range(7): d.line([P(.29, .32 + j * .06), P(.71, .32 + j * .06)], fill=GRY, width=lw)
        d.line([P(.5, .8), P(.7, .8)], fill=INK, width=lw)
        lab = "IL CONTRATTO · RICOSTRUZIONE"
    elif name == "server100":
        for j in range(3):
            d.rectangle([P(.3, .16 + j * .22), P(.7, .34 + j * .22)], fill=(70, 72, 78, 255), outline=INK, width=lw)
            d.ellipse([P(.36, .23 + j * .22), P(.4, .27 + j * .22)], fill=GLOW)
        lab = "I COMPUTER CENTRALI · SCHEMA"
    elif name == "files100":
        for j in range(3):
            d.rectangle([P(.2 + j * .05, .16 + j * .05), P(.68 + j * .05, .8 + j * .04)], fill=(210, 180, 120, 255), outline=INK, width=lw)
        d.text(P(.55, .4), "ATTI", font=f(.08), fill=INK, anchor="mm")
        lab = "FASCICOLI · RICOSTRUZIONE"
    elif name == "home100":
        d.rectangle([P(.2, .44), P(.8, .86)], fill=(220, 205, 180, 255), outline=INK, width=lw)
        d.polygon([P(.14, .44), P(.5, .16), P(.86, .44)], fill=(150, 70, 60, 255), outline=INK)
        d.rectangle([P(.44, .64), P(.56, .86)], fill=WOOD, outline=INK, width=lw)
        lab = "LA CASA · SCHEMA"
    elif name == "civil100":
        d.rectangle([P(.22, .1), P(.78, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "CAUSA CIVILE", font=f(.065), fill=INK, anchor="mm")
        d.text(P(.5, .3), "LE POSTE CONTRO IL TITOLARE", font=f(.035), fill=INK, anchor="mm")
        for j in range(5): d.line([P(.29, .42 + j * .06), P(.71, .42 + j * .06)], fill=GRY, width=lw)
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "letters100":
        for j in range(3):
            d.rectangle([P(.2 + j * .06, .2 + j * .06), P(.66 + j * .06, .56 + j * .06)], fill=PAP, outline=INK, width=lw)
            d.line([P(.2 + j * .06, .2 + j * .06), P(.43 + j * .06, .4 + j * .06), P(.66 + j * .06, .2 + j * .06)], fill=INK, width=lw)
        lab = "LETTERE · SCHEMA"
    elif name == "cw100":
        d.rectangle([P(.24, .1), P(.76, .86)], fill=(40, 90, 150, 255), outline=INK, width=lw)
        d.text(P(.5, .2), "RIVISTA DI", font=f(.06), fill=WHT, anchor="mm")
        d.text(P(.5, .28), "INFORMATICA", font=f(.06), fill=WHT, anchor="mm")
        _screen(d, P, .34, .4, .66, .6, lw, [])
        lab = "LA RIVISTA · RICOSTRUZIONE"
    elif name == "benefit100":
        d.rectangle([P(.2, .2), P(.8, .8)], fill=(200, 190, 160, 255), outline=INK, width=lw)
        d.text(P(.5, .34), "PENSIONI", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .46), "E SUSSIDI", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .64), "£", font=f(.12), fill=RD, anchor="mm")
        lab = "RITIRO ALLO SPORTELLO · SCHEMA"
    elif name == "receipt100":
        d.rectangle([P(.3, .1), P(.7, .88)], fill=WHT, outline=INK, width=lw)
        d.text(P(.5, .18), "RICEVUTA", font=fc(.05), fill=INK, anchor="mm")
        for j in range(6): d.line([P(.35, .28 + j * .08), P(.65, .28 + j * .08)], fill=GRY, width=lw)
        d.text(P(.5, .8), "TOT £ ...", font=fc(.05), fill=INK, anchor="mm")
        lab = "RICEVUTE · SCHEMA"
    elif name == "ssreport100":
        d.rectangle([P(.22, .1), P(.78, .88)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .22), "RAPPORTO", font=f(.07), fill=INK, anchor="mm")
        d.text(P(.5, .32), "PROVVISORIO · 2013", font=f(.05), fill=RD, anchor="mm")
        for j in range(5): d.line([P(.29, .44 + j * .06), P(.71, .44 + j * .06)], fill=GRY, width=lw)
        lab = "SECOND SIGHT · RICOSTRUZIONE"
    elif name == "wall100":
        for r in range(5):
            for c in range(5):
                x = .12 + c * .16 + (.08 if r % 2 else 0); y = .2 + r * .12
                d.rectangle([P(x, y), P(x + .15, y + .11)], fill=(150, 80, 60, 255), outline=INK, width=lw)
        lab = "UN MURO"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .032)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c100[k] = out
    return out


def branch100_img(n, W_=1400, H_=640):
    """SCENOGRAFIA PRINCIPALE: la filiale vista in pianta, che si riempie capitolo dopo capitolo (schema generico, non una filiale precisa)."""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fo = font(OSW, 30, 700); fs = font(COURR, 22); fb = font(OSW, 40, 700)
    d.rectangle([60, 80, 1340, 580], fill=(70, 62, 54, 255), outline=INK, width=4)
    # bancone e terminale
    d.rectangle([120, 300, 720, 360], fill=WOOD, outline=INK, width=3); d.text((420, 330), "BANCONE", font=fo, fill=PAP, anchor="mm")
    d.rectangle([300, 200, 540, 290], fill=SCR, outline=INK, width=3)
    d.text((420, 230), "HORIZON", font=font(OSW, 28, 700), fill=GLOW, anchor="mm")
    col = lambda k: RD if k == n else GD
    if n >= 2:
        d.text((420, 268), "-£ ???", font=font(OSW, 28, 700), fill=(250, 110, 90, 255), anchor="mm")
    # cassaforte / cassa
    d.rectangle([140, 420, 300, 540], fill=(90, 92, 98, 255), outline=INK, width=3); d.text((220, 480), "CASSA", font=fo, fill=PAP, anchor="mm")
    # area clienti
    d.rectangle([800, 120, 1300, 540], outline=(150, 140, 120, 255), width=2); d.text((1050, 150), "CLIENTI", font=fo, fill=(170, 160, 140, 255), anchor="mm")
    d.rectangle([1000, 560, 1100, 580], fill=GD); d.text((1120, 560), "INGRESSO", font=fo, fill=PAP, anchor="lm")
    steps = {1: (880, 220, "1 · IL NUOVO SISTEMA (1999-2000)"), 2: (880, 270, "2 · I CONTI NON TORNANO"), 3: (880, 320, "3 · «È L'UNICO CASO»"),
             4: (880, 370, "4 · PAGARE DI TASCA PROPRIA"), 5: (880, 420, "5 · L'ACCUSA E IL TRIBUNALE"), 6: (880, 470, "6 · UNA CONDANNA ALLA VOLTA"),
             7: (880, 520, "7 · ACCESSO A DISTANZA (EMERSO DOPO)")}
    for k_, (x, y, t) in steps.items():
        if n >= k_: d.text((x, y), t, font=font(OSW, 28, 700), fill=col(k_), anchor="lm")
    if n >= 3:
        d.ellipse([580, 390, 660, 470], fill=DARK, outline=INK, width=3); d.text((620, 430), "TEL", font=fo, fill=PAP, anchor="mm")
    if n >= 4:
        d.text((220, 400), "£ DI TASCA", font=font(OSW, 26, 700), fill=col(4), anchor="mm")
    if n >= 7:
        d.line([(1340, 240), (560, 240)], fill=RD, width=5); d.polygon([(560, 228), (540, 240), (560, 252)], fill=RD)
    d.text((20, 20), "LA FILIALE · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "pianta generica · non una filiale precisa · non in scala", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


def count100_img(n, W_=1400, H_=640):
    """scenografia del capitolo numeri: il contatore delle condanne annullate"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fs = font(COURR, 22)
    rows = [("DIC 2020", "SOUTHWARK", "6 ANNULLATE"), ("APR 2021", "CORTE D'APPELLO", "39 ANNULLATE"), ("GIU 2024", "TUTTI I TRIBUNALI", "110 ANNULLATE"),
            ("MAG 2024", "LEGGE DEL PARLAMENTO", "ANNULLAMENTO IN BLOCCO"), ("SET 2026", "DATI DEL GOVERNO", "620 PERSONE")]
    for j, (a_, b_, c_) in enumerate(rows):
        if n <= j: continue
        y = 110 + j * 98; hl = (j == n - 1)
        d.rectangle([60, y - 38, 1340, y + 38], fill=((70, 40, 36, 255) if hl else (44, 48, 56, 255)), outline=INK, width=2)
        d.text((90, y), a_, font=font(OSW, 40, 700), fill=GD, anchor="lm")
        d.text((380, y), b_, font=font(OSW, 36, 700), fill=PAP, anchor="lm")
        d.text((1310, y), c_, font=font(OSW, 40, 700), fill=(RD if hl else PAP), anchor="rm")
    d.text((20, 20), "CONDANNE ANNULLATE · SCHEMA", font=font(OSW, 28, 700), fill=GD, anchor="la")
    d.text((W_ - 20, H_ - 16), "cifre secondo tribunali, Post Office e governo britannico citati in descrizione", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im


_prev_icon_100 = fx.icon
def _icon_100(name, size, color=None):
    if isinstance(name, str):
        m = spic100(name, size)
        if m is not None: return m
    return _prev_icon_100(name, size, color)
fx.icon = _icon_100
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_100
        except Exception: pass
