# Elementi grafici del caso 091 (la tiara di Saitaferne, Odessa 1894 - Louvre 1896 - 1903).
# Tutto disegnato da codice: persone come SAGOME, luoghi e oggetti come SCHEMI. Nessuna foto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("090-edalji", "049-donazione", "048-rimet", "055-cavalli", "064-tavola-doria", "070-oro-troia"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
from g90 import *
import g90, fx, fi
import g49, g70
WPL.update({"Odessa": (30.73, 46.48), "Olbia": (31.90, 46.69), "Parigi": (2.35, 48.86), "Vienna": (16.37, 48.21), "Londra": (-0.13, 51.51),
            "Gerusalemme": (35.21, 31.77), "Atlanta": (-84.39, 33.75), "Herne": (7.22, 51.54), "Crimea": (34.10, 44.95), "Tel Aviv": (34.78, 32.08),
            "Mykolaiv": (31.99, 46.97), "Kiev": (30.52, 50.45), "Berlino": (13.40, 52.52)})

_c91 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); GD2 = (176, 132, 40, 255); GD3 = (250, 214, 110, 255)
PAP = (236, 226, 200, 255); SKIN = (176, 140, 112, 255); NAVY = (40, 46, 70, 255); STONE = (200, 190, 170, 255); SEA = (40, 80, 120, 255)

def _tiara(d, P, lw, cx, top, bot, w, f, shine=True, dents=False, split=False, falso=False):
    """tiara conica d'oro stilizzata: cupola, fasce (spirale, Iliade, vita scita, iscrizione). Schema, non copia dell'oggetto."""
    hw = w / 2
    body = [P(cx - hw, bot), P(cx - hw * .82, top + (bot - top) * .45), P(cx - hw * .45, top + (bot - top) * .12), P(cx, top), P(cx + hw * .45, top + (bot - top) * .12), P(cx + hw * .82, top + (bot - top) * .45), P(cx + hw, bot)]
    d.polygon(body, fill=GD, outline=GD2)
    d.line(body + [body[0]], fill=INK, width=lw)
    H_ = bot - top
    ys = [top + H_ * .42, top + H_ * .62, top + H_ * .80, top + H_ * .90]
    def half(y):
        r = (y - top) / H_
        return hw * (.45 + (.82 - .45) * min(1, (r - .12) / .33)) if r < .45 else hw * (.82 + .18 * (r - .45) / .55)
    for y in ys:
        hh = half(y); d.line([P(cx - hh, y), P(cx + hh, y)], fill=GD2, width=lw * 2)
    # spirale (serpente) in alto
    for k in range(60):
        a = k * .32; r = .004 + k * .0011
        x0 = cx + math.cos(a) * r * w * 2.2; y0 = top + H_ * .24 + math.sin(a) * r * w * 1.6
        d.ellipse([P(x0 - .004, y0 - .004), P(x0 + .004, y0 + .004)], fill=GD2)
    # fascia Iliade: figurine
    y1, y2 = ys[0], ys[1]
    for k in range(7):
        x = cx - half(y1) * .8 + k * half(y1) * 1.6 / 6
        d.ellipse([P(x - .012, y1 + .012), P(x + .012, y1 + .034)], fill=GD2)
        d.line([P(x, y1 + .034), P(x, y2 - .02)], fill=GD2, width=lw * 2)
        d.line([P(x - .015, y2 - .005), P(x, y2 - .02), P(x + .015, y2 - .005)], fill=GD2, width=lw)
    # fascia vita scita: cavallini
    y3 = ys[2]
    for k in range(5):
        x = cx - half(y3) * .75 + k * half(y3) * 1.5 / 4
        d.rectangle([P(x - .02, y3 - .05), P(x + .02, y3 - .03)], fill=GD2)
        d.line([P(x - .016, y3 - .03), P(x - .016, y3 - .01)], fill=GD2, width=lw); d.line([P(x + .016, y3 - .03), P(x + .016, y3 - .01)], fill=GD2, width=lw)
        d.line([P(x + .02, y3 - .05), P(x + .03, y3 - .065)], fill=GD2, width=lw * 2)
    # iscrizione
    yi = (ys[3] + bot) / 2
    d.text(P(cx, yi), "BASILEA MEGAN · SAITAPHARNEN", font=font(OSW, max(8, int(P(.032 * w / .5, 0)[0])), 700), fill=(110, 76, 20, 255), anchor="mm")
    if shine:
        d.line([P(cx - hw * .5, top + H_ * .3), P(cx - hw * .62, top + H_ * .7)], fill=GD3, width=lw * 3)
    if dents:
        for (dx, dy) in ((-.3, .52), (.28, .7), (.1, .88), (-.12, .3)):
            x = cx + dx * hw; y = top + dy * H_
            d.arc([P(x - .02, y - .015), P(x + .02, y + .015)], 200, 340, fill=(90, 60, 20, 255), width=lw * 2)
    if split:
        for y in (ys[0] - .01, ys[2] + .015):
            hh = half(y) + .03; d.line([P(cx - hh, y), P(cx + hh, y)], fill=RD, width=lw * 2)
    if falso:
        d.rounded_rectangle([P(cx - .27, top + H_ * .45), P(cx + .27, top + H_ * .63)], radius=int(P(.02, 0)[0]), outline=RD, width=lw * 4)
        d.text(P(cx, top + H_ * .54), "FALSO", font=f(.11), fill=RD, anchor="mm")

def _person(d, P, lw, x, y, s, coat=(46, 46, 54, 255), hat=None, beard=False, apron=False, q=False, f=None):
    d.polygon([P(x - .17 * s, y + .66 * s), P(x - .13 * s, y + .22 * s), P(x + .13 * s, y + .22 * s), P(x + .17 * s, y + .66 * s)], fill=coat, outline=INK)
    if apron: d.polygon([P(x - .09 * s, y + .3 * s), P(x + .09 * s, y + .3 * s), P(x + .11 * s, y + .64 * s), P(x - .11 * s, y + .64 * s)], fill=(140, 110, 80, 255), outline=INK)
    d.ellipse([P(x - .085 * s, y - .02 * s), P(x + .085 * s, y + .2 * s)], fill=SKIN, outline=INK, width=lw)
    if beard: d.chord([P(x - .08 * s, y + .06 * s), P(x + .08 * s, y + .24 * s)], 0, 180, fill=(60, 44, 34, 255))
    if hat == "top":
        d.rectangle([P(x - .07 * s, y - .16 * s), P(x + .07 * s, y + .01 * s)], fill=INK); d.rectangle([P(x - .11 * s, y - .005 * s), P(x + .11 * s, y + .02 * s)], fill=INK)
    elif hat == "cap":
        d.chord([P(x - .09 * s, y - .06 * s), P(x + .09 * s, y + .1 * s)], 180, 360, fill=(60, 60, 66, 255)); d.rectangle([P(x - .02 * s, y + .015 * s), P(x + .13 * s, y + .035 * s)], fill=(60, 60, 66, 255))
    elif hat == "kippa":
        d.chord([P(x - .05 * s, y - .03 * s), P(x + .05 * s, y + .04 * s)], 180, 360, fill=NAVY)
    else:
        d.chord([P(x - .09 * s, y - .04 * s), P(x + .09 * s, y + .1 * s)], 180, 360, fill=(40, 34, 30, 255))
    if q and f: d.text(P(x + .2 * s, y), "?", font=f(.14 * s), fill=GD, anchor="mm")

def _facade(d, P, lw, x0, y0, x1, y1, label, f, col=STONE, dome=False):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=col, outline=INK, width=lw)
    d.polygon([P(x0 - .02, y0), P((x0 + x1) / 2, y0 - .12), P(x1 + .02, y0)], fill=col, outline=INK)
    n = 7
    for k in range(n):
        x = x0 + .04 + k * (x1 - x0 - .08) / (n - 1)
        d.rectangle([P(x - .015, y0 + .05), P(x + .015, y1 - .02)], fill=(230, 222, 204, 255), outline=INK)
    d.rectangle([P(x0 - .03, y1), P(x1 + .03, y1 + .03)], fill=(150, 140, 124, 255), outline=INK)
    d.rectangle([P((x0 + x1) / 2 - .2, y0 - .23), P((x0 + x1) / 2 + .2, y0 - .15)], fill=(20, 18, 16, 230))
    d.text(P((x0 + x1) / 2, y0 - .19), label, font=f(.06), fill=PAP, anchor="mm")

def spic91(name, size):
    k = (name, size)
    if k in _c91: return _c91[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, max(8, int(S * r)), w)
    lab = None
    if name in ("tiara91", "tiara91_q", "tiara91_x", "tiara91_dent", "tiara91_parts", "tiara91_shine"):
        if name == "tiara91_parts":
            # tre pezzi separati
            _tiara(d, P, lw, .5, .06, .9, .6, f, split=True)
            lab = "TRE PEZZI SALDATI · SCHEMA"
        else:
            _tiara(d, P, lw, .5, .06, .9, .62, f, dents=(name == "tiara91_dent"), falso=(name == "tiara91_x"))
            lab = {"tiara91": "LA TIARA · SCHEMA", "tiara91_q": "ANTICA?", "tiara91_x": "UN FALSO MODERNO", "tiara91_dent": "AMMACCATURE «D'EPOCA»", "tiara91_shine": "TROPPO PERFETTA"}[name]
            if name == "tiara91_q": d.text(P(.86, .16), "?", font=f(.22), fill=GD, anchor="mm")
            if name == "tiara91_shine":
                for (x, y) in ((.3, .2), (.74, .32), (.62, .14)):
                    d.line([P(x - .05, y), P(x + .05, y)], fill=(255, 250, 220, 255), width=lw * 2); d.line([P(x, y - .05), P(x, y + .05)], fill=(255, 250, 220, 255), width=lw * 2)
    elif name in ("goldsmith91", "goldsmith91_q"):
        d.rectangle([P(.05, .62), P(.95, .68)], fill=(120, 86, 56, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .68), P(.14, .92)], fill=(100, 70, 46, 255)); d.rectangle([P(.86, .68), P(.9, .92)], fill=(100, 70, 46, 255))
        _person(d, P, lw, .3, .2, 1.0, apron=True, hat="kippa", beard=True)
        _tiara(d, P, lw, .68, .3, .62, .3, f)
        d.line([P(.44, .44), P(.56, .34)], fill=(110, 110, 116, 255), width=lw * 4); d.rectangle([P(.53, .29), P(.6, .35)], fill=(90, 90, 96, 255))
        d.text(P(.62, .24), "tic", font=f(.05), fill=GD, anchor="mm")
        lab = "L'ORAFO DI ODESSA · SAGOMA"
        if name == "goldsmith91_q": d.text(P(.88, .14), "?", font=f(.2), fill=GD, anchor="mm"); lab = "ISRAEL ROUCHOMOVSKY · SAGOMA"
    elif name in ("brothers91", "brothers91_q"):
        _person(d, P, lw, .32, .18, 1.0, coat=(60, 50, 44, 255), hat="top", beard=True)
        _person(d, P, lw, .66, .2, .95, coat=(50, 56, 64, 255), hat="top")
        if name == "brothers91_q":
            d.text(P(.88, .12), "?", font=f(.2), fill=GD, anchor="mm")
        lab = "I FRATELLI HOCHMANN · SAGOME"
    elif name == "louvre91":
        _facade(d, P, lw, .12, .38, .88, .82, "LOUVRE", f)
        d.polygon([P(.44, .82), P(.5, .7), P(.56, .82)], fill=(160, 200, 220, 160), outline=INK)
        lab = "IL MUSEO DEL LOUVRE · SCHEMA"
    elif name == "vienna91":
        _facade(d, P, lw, .14, .4, .86, .82, "VIENNA", f, col=(196, 186, 160, 255))
        lab = "MUSEO DI CORTE · SCHEMA"
    elif name == "bm91":
        _facade(d, P, lw, .14, .4, .86, .82, "LONDRA", f, col=(214, 210, 200, 255))
        lab = "BRITISH MUSEUM · SCHEMA"
    elif name in ("refuse91_v", "refuse91_l"):
        _facade(d, P, lw, .14, .4, .86, .82, "VIENNA" if name.endswith("v") else "LONDRA", f, col=(196, 186, 160, 255))
        d.line([P(.1, .2), P(.9, .9)], fill=RD, width=lw * 6); d.line([P(.9, .2), P(.1, .9)], fill=RD, width=lw * 6)
        lab = "NON COMPRA"
    elif name == "olbia91":
        d.rectangle([P(0, .7), P(1, 1)], fill=SEA)
        for k in range(6): d.arc([P(.05 + k * .16, .76), P(.17 + k * .16, .82)], 200, 340, fill=(120, 170, 210, 255), width=lw)
        d.polygon([P(.05, .7), P(.15, .45), P(.95, .45), P(.95, .7)], fill=(150, 130, 96, 255), outline=INK)
        for x in (.2, .4, .62, .82): d.rectangle([P(x, .3), P(x + .07, .45)], fill=STONE, outline=INK)
        d.rectangle([P(.15, .38), P(.95, .45)], fill=STONE, outline=INK)
        for x in range(9): d.rectangle([P(.17 + x * .088, .34), P(.21 + x * .088, .38)], fill=STONE, outline=INK)
        d.polygon([P(.45, .3), P(.55, .2), P(.65, .3)], fill=(200, 120, 80, 255), outline=INK)
        lab = "OLBIA, CITTÀ GRECA · SCHEMA"
    elif name in ("scythian91", "scythian91_gift"):
        d.ellipse([P(.18, .45), P(.72, .7)], fill=(120, 80, 50, 255), outline=INK)
        d.polygon([P(.66, .5), P(.84, .3), P(.9, .36), P(.74, .58)], fill=(120, 80, 50, 255), outline=INK)
        for x in (.25, .36, .55, .66): d.line([P(x, .66), P(x - .02, .9)], fill=(100, 66, 40, 255), width=lw * 4)
        d.line([P(.2, .5), P(.08, .66)], fill=(90, 60, 36, 255), width=lw * 3)
        d.polygon([P(.38, .48), P(.4, .26), P(.54, .26), P(.56, .48)], fill=(150, 50, 40, 255), outline=INK)
        d.ellipse([P(.41, .12), P(.53, .27)], fill=SKIN, outline=INK, width=lw)
        d.polygon([P(.4, .16), P(.47, .03), P(.54, .16)], fill=(120, 40, 34, 255), outline=INK)
        d.arc([P(.5, .14), P(.7, .44)], 270, 90, fill=INK, width=lw * 2)
        lab = "UN CAVALIERE SCITA · SAGOMA"
        if name == "scythian91_gift":
            d.ellipse([P(.78, .7), P(.94, .86)], fill=GD, outline=INK); d.text(P(.86, .78), "€?", font=f(.0001), fill=GD)
            d.text(P(.86, .62), "DONI", font=f(.06), fill=GD, anchor="mm"); lab = "IL RE SCITA E I DONI DI OLBIA"
    elif name == "kurgan91":
        d.rectangle([P(0, .72), P(1, .76)], fill=(80, 100, 60, 255))
        d.chord([P(.1, .36), P(.9, 1.08)], 180, 360, fill=(110, 120, 70, 255), outline=INK)
        d.rectangle([P(.42, .56), P(.58, .72)], fill=(40, 34, 28, 255), outline=INK)
        d.ellipse([P(.46, .6), P(.54, .66)], fill=GD)
        lab = "UN KURGAN, TUMULO SCITA · SCHEMA"
    elif name == "odessa91":
        d.rectangle([P(0, .66), P(1, 1)], fill=SEA)
        for k in range(8): d.polygon([P(.08 + k * .05, .66 - k * .045), P(.5, .66 - k * .045), P(.5, .62 - k * .045), P(.08 + k * .05, .62 - k * .045)], fill=STONE if k % 2 else (186, 176, 156, 255), outline=INK)
        d.rectangle([P(.5, .2), P(.9, .34)], fill=(220, 210, 180, 255), outline=INK)
        d.polygon([P(.62, .76), P(.92, .76), P(.86, .84), P(.66, .84)], fill=(70, 50, 40, 255), outline=INK); d.line([P(.77, .76), P(.77, .5)], fill=INK, width=lw * 2)
        d.polygon([P(.77, .52), P(.9, .7), P(.77, .7)], fill=PAP, outline=INK)
        lab = "ODESSA, PORTO SUL MAR NERO"
    elif name in ("books91",):
        for k, (t, c) in enumerate((("BILDER-\nATLAS", (110, 40, 36, 255)), ("ANTIQUITÉS\nDE LA RUSSIE\nMÉRIDIONALE", (40, 60, 90, 255)))):
            x = .1 + k * .42
            d.rectangle([P(x, .14), P(x + .36, .84)], fill=c, outline=INK, width=lw)
            d.rectangle([P(x + .03, .14), P(x + .05, .84)], fill=(0, 0, 0, 80))
            d.multiline_text(P(x + .2, .44), t, font=f(.045), fill=GD, anchor="mm", align="center")
        lab = "I DUE LIBRI DI MODELLI · SCHEMA"
    elif name == "inscr91":
        d.rectangle([P(.04, .34), P(.96, .62)], fill=GD, outline=GD2, width=lw * 2)
        d.text(P(.5, .43), "HE BOULE KAI HO DEMOS", font=f(.07), fill=(110, 76, 20, 255), anchor="mm")
        d.text(P(.5, .53), "SAITAPHARNEN", font=f(.08), fill=(110, 76, 20, 255), anchor="mm")
        d.text(P(.5, .72), "«il consiglio e i cittadini di Olbia\nonorano il grande e invincibile re Saitaferne»", font=f(.04, 400), fill=PAP, anchor="mm", align="center")
        lab = "L'ISCRIZIONE (TRASLITTERATA) · RICOSTRUZIONE"
    elif name == "iliad91":
        for x, c in ((.25, (150, 50, 40, 255)), (.75, (40, 60, 110, 255))):
            d.polygon([P(x - .1, .86), P(x - .07, .42), P(x + .07, .42), P(x + .1, .86)], fill=c, outline=INK)
            d.ellipse([P(x - .06, .26), P(x + .06, .42)], fill=SKIN, outline=INK, width=lw)
            d.chord([P(x - .07, .2), P(x + .07, .36)], 180, 360, fill=GD); d.line([P(x, .2), P(x, .12)], fill=RD, width=lw * 3)
        d.line([P(.33, .5), P(.45, .44)], fill=INK, width=lw * 3); d.line([P(.67, .5), P(.55, .44)], fill=INK, width=lw * 3)
        d.text(P(.5, .3), "!", font=f(.14), fill=GD, anchor="mm")
        d.ellipse([P(.46, .6), P(.54, .68)], fill=SKIN, outline=INK); d.polygon([P(.44, .9), P(.47, .68), P(.53, .68), P(.56, .9)], fill=PAP, outline=INK)
        lab = "ACHILLE, AGAMENNONE E BRISEIDE · SCHEMA"
    elif name == "scylife91":
        d.rectangle([P(0, .78), P(1, .82)], fill=(80, 100, 60, 255))
        d.ellipse([P(.08, .4), P(.2, .54)], fill=SKIN, outline=INK); d.polygon([P(.06, .78), P(.09, .54), P(.19, .54), P(.22, .78)], fill=(150, 50, 40, 255), outline=INK)
        d.arc([P(.18, .44), P(.3, .7)], 270, 90, fill=INK, width=lw * 2); d.line([P(.24, .57), P(.6, .5)], fill=INK, width=lw)
        d.ellipse([P(.6, .46), P(.66, .54)], outline=RD, width=lw * 2)
        d.ellipse([P(.62, .56), P(.92, .7)], fill=(120, 80, 50, 255), outline=INK); d.polygon([P(.88, .6), P(.97, .48), P(.99, .52), P(.92, .64)], fill=(120, 80, 50, 255))
        for x in (.66, .72, .82, .88): d.line([P(x, .68), P(x, .8)], fill=(100, 66, 40, 255), width=lw * 3)
        lab = "VITA DEGLI SCITI: ARCO E CAVALLI · SCHEMA"
    elif name == "tools91":
        d.line([P(.15, .8), P(.4, .3)], fill=(120, 86, 56, 255), width=lw * 5); d.rectangle([P(.32, .2), P(.5, .32)], fill=(110, 110, 116, 255), outline=INK)
        d.line([P(.55, .85), P(.62, .25)], fill=(140, 140, 146, 255), width=lw * 4); d.polygon([P(.6, .25), P(.62, .15), P(.64, .25)], fill=(140, 140, 146, 255))
        d.line([P(.75, .85), P(.85, .3)], fill=(90, 90, 96, 255), width=lw * 4); d.ellipse([P(.82, .22), P(.9, .3)], fill=RD)
        lab = "MARTELLO, CESELLO, SALDATORE · SCHEMA"
    elif name in ("expert91", "expert91_v"):
        _person(d, P, lw, .38, .2, 1.05, coat=(56, 50, 46, 255), beard=True)
        d.ellipse([P(.6, .28), P(.82, .5)], outline=GD, width=lw * 4); d.line([P(.78, .47), P(.9, .62)], fill=GD, width=lw * 6)
        lab = "IL PROFESSORE TEDESCO · SAGOMA" if name == "expert91" else "IL PROFESSORE RUSSO · SAGOMA"
    elif name == "patina91":
        d.ellipse([P(.06, .26), P(.46, .66)], fill=(100, 130, 100, 255), outline=INK, width=lw)
        for (x, y) in ((.18, .36), (.3, .5), (.2, .55), (.36, .38)): d.ellipse([P(x - .03, y - .02), P(x + .03, y + .02)], fill=(70, 100, 80, 255))
        d.ellipse([P(.54, .26), P(.94, .66)], fill=GD3, outline=INK, width=lw)
        d.line([P(.64, .36), P(.7, .44)], fill=(255, 255, 240, 255), width=lw * 3)
        d.text(P(.26, .76), "2.000 ANNI", font=f(.06), fill=PAP, anchor="mm"); d.text(P(.74, .76), "LA TIARA", font=f(.06), fill=GD, anchor="mm")
        lab = "NESSUNA PATINA DEL TEMPO · SCHEMA"
    elif name == "intrans91":
        d.rectangle([P(.12, .08), P(.88, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "L'INTRANSIGEANT", font=f(.065), fill=INK, anchor="mm"); d.line([P(.16, .23), P(.84, .23)], fill=INK, width=lw)
        d.text(P(.5, .34), "LA TIARA\nÈ FALSA?", font=f(.08), fill=RD, anchor="mm", align="center")
        for q in range(6): d.line([P(.18, .5 + .06 * q), P(.82, .5 + .06 * q)], fill=(120, 110, 90, 255), width=lw)
        lab = "RICOSTRUZIONE GRAFICA"
    elif name == "matin91":
        d.rectangle([P(.12, .08), P(.88, .9)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "LE MATIN", font=f(.08), fill=INK, anchor="mm"); d.line([P(.16, .24), P(.84, .24)], fill=INK, width=lw)
        d.text(P(.5, .36), "«L'HO VISTO\nFABBRICARLA»", font=f(.07), fill=RD, anchor="mm", align="center")
        for q in range(5): d.line([P(.18, .54 + .06 * q), P(.82, .54 + .06 * q)], fill=(120, 110, 90, 255), width=lw)
        lab = "1903 · RICOSTRUZIONE GRAFICA"
    elif name == "letter91":
        d.rectangle([P(.16, .12), P(.84, .86)], fill=PAP, outline=INK, width=lw)
        for q in range(9): d.line([P(.22, .22 + .065 * q), P(.78 - (.2 if q == 8 else 0), .22 + .065 * q)], fill=(80, 80, 120, 255), width=lw)
        d.text(P(.7, .8), "Lifschitz", font=font(SERIF, int(S * .05)), fill=(60, 60, 110, 255), anchor="mm")
        lab = "LA LETTERA DI LIFSCHITZ · RICOSTR."
    elif name in ("workshop91",):
        d.rectangle([P(.06, .1), P(.94, .9)], fill=(60, 56, 52, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .6), P(.9, .66)], fill=(120, 86, 56, 255))
        _person(d, P, lw, .32, .22, .9, apron=True, hat="kippa", beard=True)
        d.rectangle([P(.56, .5), P(.78, .6)], fill=GD3, outline=GD2, width=lw)
        d.rectangle([P(.8, .3), P(.9, .5)], fill=(90, 90, 96, 255), outline=INK); d.ellipse([P(.83, .38), P(.87, .42)], fill=GD)
        lab = "CHIUSO NEL LABORATORIO DEL MUSEO"
    elif name == "goldsheet91":
        d.polygon([P(.12, .4), P(.82, .3), P(.9, .62), P(.2, .72)], fill=GD3, outline=GD2)
        d.line([P(.22, .5), P(.6, .44)], fill=(255, 250, 220, 255), width=lw * 3)
        lab = "UNA LAMINA D'ORO · SCHEMA"
    elif name == "piece91":
        d.polygon([P(.1, .32), P(.9, .26), P(.92, .62), P(.08, .68)], fill=GD, outline=GD2)
        for k in range(5):
            x = .2 + k * .15
            d.ellipse([P(x - .03, .36), P(x + .03, .42)], fill=GD2); d.line([P(x, .42), P(x, .58)], fill=GD2, width=lw * 3)
        d.text(P(.5, .8), "LO STESSO DISEGNO", font=f(.06), fill=GD, anchor="mm")
        lab = "IL PEZZO RIFATTO A PARIGI · SCHEMA"
    elif name == "storage91":
        d.rectangle([P(.04, .12), P(.96, .9)], fill=(46, 44, 42, 255), outline=INK, width=lw)
        for r in range(3):
            d.rectangle([P(.08, .3 + r * .2), P(.92, .32 + r * .2)], fill=(110, 100, 86, 255))
            for c in range(4):
                if (r, c) == (1, 2): continue
                d.rectangle([P(.12 + c * .2, .18 + r * .2), P(.26 + c * .2, .3 + r * .2)], fill=(150, 120, 86, 255), outline=INK)
        d.rectangle([P(.52, .38), P(.66, .5)], fill=(150, 120, 86, 255), outline=GD, width=lw * 2); d.text(P(.59, .44), "TIARA", font=f(.03), fill=INK, anchor="mm")
        lab = "NEI DEPOSITI · SCHEMA"
    elif name == "medal91":
        d.polygon([P(.38, .06), P(.5, .3), P(.62, .06)], fill=(40, 70, 140, 255)); d.polygon([P(.42, .06), P(.5, .22), P(.58, .06)], fill=RD)
        d.ellipse([P(.25, .28), P(.75, .78)], fill=GD, outline=GD2, width=lw * 3)
        d.text(P(.5, .5), "SALON", font=f(.08), fill=(110, 76, 20, 255), anchor="mm"); d.text(P(.5, .62), "ARTI DECORATIVE", font=f(.035), fill=(110, 76, 20, 255), anchor="mm")
        lab = "MEDAGLIA D'ORO · SCHEMA"
    elif name == "plaque91":
        d.rectangle([P(0, 0), P(1, .94)], fill=(150, 120, 100, 255))
        for r in range(9):
            for c in range(6): d.rectangle([P(c * .18 - (.09 if r % 2 else 0), r * .1), P(c * .18 + .17 - (.09 if r % 2 else 0), r * .1 + .09)], outline=(120, 94, 76, 255), width=lw)
        d.rectangle([P(.2, .28), P(.8, .66)], fill=(70, 70, 76, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .4), "QUI LAVORAVA", font=f(.05), fill=GD, anchor="mm"); d.text(P(.5, .52), "L'ORAFO", font=f(.07), fill=GD, anchor="mm")
        lab = "2014 · TARGA A ODESSA · SCHEMA"
    elif name == "fakes91":
        for k in range(8):
            x = .1 + (k % 4) * .21; y = .18 + (k // 4) * .34
            d.rectangle([P(x, y), P(x + .17, y + .26)], fill=(150, 110, 50, 255), outline=INK, width=lw)
            d.rectangle([P(x + .02, y + .02), P(x + .15, y + .24)], fill=(90, 100, 70, 255))
            d.ellipse([P(x + .055, y + .05), P(x + .115, y + .13)], fill=(200, 170, 120, 255))
        lab = "1954 · IL «SALONE DEI FALSI» · SCHEMA"
    elif name == "postcard91":
        d.rectangle([P(.08, .16), P(.92, .82)], fill=PAP, outline=INK, width=lw)
        _tiara(d, P, lw, .3, .26, .7, .28, f)
        d.text(P(.66, .36), "MADE IN", font=f(.06), fill=INK, anchor="mm"); d.text(P(.66, .48), "ODESSA", font=f(.08), fill=RD, anchor="mm")
        d.text(P(.66, .64), "ah ah ah", font=f(.045, 400), fill=(120, 110, 90, 255), anchor="mm")
        lab = "CARTOLINE SATIRICHE · RICOSTRUZIONE"
    elif name == "curators91":
        for k, x in enumerate((.2, .5, .8)): _person(d, P, lw, x, .2, .8, coat=(46 + 10 * k, 46, 54, 255), beard=(k != 1))
        lab = "DIRETTORE, CONSERVATORE, ARCHEOLOGO"
    elif name == "pressfight91":
        for k in range(5):
            x = .08 + k * .17; y = .2 + (k % 2) * .12
            d.rectangle([P(x, y), P(x + .2, y + .5)], fill=PAP, outline=INK, width=lw)
            d.text(P(x + .1, y + .1), ("VERA!", "FALSA!")[k % 2], font=f(.04), fill=(RD if k % 2 else (40, 100, 60, 255)), anchor="mm")
            for q in range(4): d.line([P(x + .03, y + .2 + q * .06), P(x + .17, y + .2 + q * .06)], fill=(120, 110, 90, 255), width=lw)
        lab = "1896-1903 · LA GUERRA DEI GIORNALI"
    elif name == "rubles91":
        for k in range(3):
            d.rectangle([P(.14 + k * .05, .3 + k * .07), P(.72 + k * .05, .62 + k * .07)], fill=(170, 150, 110, 255), outline=INK, width=lw)
        d.text(P(.53, .58), "₽", font=f(.14), fill=INK, anchor="mm")
        lab = "IL COMPENSO DELL'ORAFO · SCHEMA"
    elif name == "peasants91":
        _person(d, P, lw, .3, .22, .9, coat=(110, 90, 60, 255), hat="cap"); _person(d, P, lw, .62, .24, .85, coat=(90, 80, 60, 255), hat="cap")
        d.line([P(.8, .3), P(.86, .86)], fill=(120, 86, 56, 255), width=lw * 3); d.polygon([P(.82, .82), P(.92, .82), P(.88, .94)], fill=(130, 130, 136, 255))
        d.text(P(.12, .16), "?", font=f(.14), fill=GD, anchor="mm")
        lab = "«L'HANNO TROVATA DEI CONTADINI»"
    elif name == "train91":
        d.rectangle([P(.04, .5), P(.3, .74)], fill=(50, 50, 56, 255), outline=INK, width=lw); d.rectangle([P(.1, .36), P(.18, .5)], fill=(50, 50, 56, 255))
        for x in (.32, .6):
            d.rectangle([P(x, .46), P(x + .26, .74)], fill=(80, 40, 36, 255), outline=INK, width=lw)
            for w in (0, .09, .18): d.rectangle([P(x + .02 + w, .5), P(x + .07 + w, .58)], fill=(220, 230, 230, 255))
        for x in (.1, .22, .38, .5, .66, .78): d.ellipse([P(x - .04, .72), P(x + .04, .8)], fill=INK)
        d.rectangle([P(0, .8), P(1, .82)], fill=(130, 130, 130, 255))
        lab = "1903 · DA ODESSA A PARIGI"
    elif name == "consulate91":
        _facade(d, P, lw, .16, .4, .84, .82, "CONSOLATO", f, col=(210, 204, 190, 255))
        for k, c in enumerate(((40, 70, 140, 255), (240, 240, 240, 255), (200, 50, 40, 255))):
            d.rectangle([P(.46 + k * .04, .1), P(.5 + k * .04, .18)], fill=c)
        d.line([P(.46, .1), P(.46, .3)], fill=INK, width=lw * 2)
        lab = "IL CONSOLATO FRANCESE · SCHEMA"
    elif name == "replica91":
        _tiara(d, P, lw, .32, .2, .8, .34, f); _tiara(d, P, lw, .72, .2, .8, .34, f, shine=False)
        d.text(P(.52, .5), "=", font=f(.14), fill=PAP, anchor="mm")
        lab = "COPIE A LONDRA E TEL AVIV · SCHEMA"
    elif name == "record91":
        d.ellipse([P(.2, .14), P(.8, .74)], fill=(40, 46, 70, 255), outline=GD, width=lw * 4)
        d.text(P(.5, .38), "RECORD", font=f(.1), fill=GD, anchor="mm"); d.text(P(.5, .52), "TRUFFA D'ORAFO", font=f(.05), fill=PAP, anchor="mm")
        lab = "UN RECORD MONDIALE · SCHEMA"
    elif name == "showcase91":
        d.rectangle([P(.2, .14), P(.8, .7)], fill=(150, 190, 210, 90), outline=(200, 220, 230, 255), width=lw * 2)
        _tiara(d, P, lw, .5, .2, .66, .34, f)
        d.rectangle([P(.16, .7), P(.84, .9)], fill=(70, 60, 52, 255), outline=INK, width=lw)
        lab = "IN VETRINA AL LOUVRE · 1896-1903"
    elif name == "quote91":
        d.rectangle([P(.08, .2), P(.92, .76)], fill=(30, 28, 26, 255), outline=GD, width=lw * 2)
        d.text(P(.5, .38), "«DETTATO", font=f(.09), fill=GD, anchor="mm"); d.text(P(.5, .54), "DALL'INVIDIA»", font=f(.09), fill=GD, anchor="mm")
        lab = "LA RISPOSTA DEL MUSEO"
    elif name == "calendar_apr1":
        d.rectangle([P(.2, .14), P(.8, .84)], fill=PAP, outline=INK, width=lw); d.rectangle([P(.2, .14), P(.8, .32)], fill=RD)
        d.text(P(.5, .23), "APRILE 1896", font=f(.06), fill=PAP, anchor="mm"); d.text(P(.5, .58), "1", font=f(.32), fill=INK, anchor="mm")
        d.text(P(.86, .3), "🐟", font=f(.001), fill=PAP)
        lab = "IL GIORNO DEL PESCE D'APRILE"
    else:
        return None
    if lab: d.text(P(.5, .965), lab, font=f(.05 if len(lab) < 26 else (.04 if len(lab) < 34 else .033)), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c91[k] = out
    return out

_prev_icon_91 = fx.icon
def _icon_91(name, size, color=None):
    if isinstance(name, str):
        m = spic91(name, size)
        if m is not None: return m
    return _prev_icon_91(name, size, color)
fx.icon = _icon_91
import sys as _s
for _n, _m in list(_s.modules.items()):
    if _n.startswith("g") and _n[1:].isdigit() and hasattr(_m, "fx"):
        try: _m.fx.icon = _icon_91
        except Exception: pass
