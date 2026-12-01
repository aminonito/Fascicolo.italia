# Elementi grafici del caso 039 (il Giudizio universale di Memling: Bruges 1473, la cattura in mare, Danzica, Parigi, Berlino, Leningrado, Danzica).
# Tutto disegnato da codice: il trittico è uno SCHEMA a tre pannelli, non una riproduzione dell'opera. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "038-voynich"))
from vny import *
import vny, fx

WPL.update({"Bruges": (3.22, 51.21), "Firenze": (11.25, 43.77), "Fiesole": (11.29, 43.81), "Danzica": (18.65, 54.35), "Dunkerque": (2.38, 51.03),
            "Southampton": (-1.40, 50.90), "Londra": (-0.13, 51.51), "Pisa": (10.40, 43.72), "Amburgo": (9.99, 53.55), "Stade": (9.48, 53.60),
            "Lubecca": (10.69, 53.87), "Utrecht": (5.12, 52.09), "Parigi": (2.35, 48.86), "Berlino": (13.40, 52.52), "Leningrado": (30.31, 59.94),
            "Varsavia": (21.01, 52.23), "Roma": (12.50, 41.90), "Turingia": (10.20, 50.60), "Seligenstadt": (8.97, 50.04), "Bruxelles": (4.35, 50.85),
            "Praga": (14.42, 50.09), "Milano": (9.19, 45.46), "La Rochelle": (-1.15, 46.16), "Mosca": (37.62, 55.75), "Malines": (4.48, 51.03)})

GLD = (214, 172, 70, 255); GLDD = (150, 110, 40, 255); WOOD = (120, 80, 50, 255); SKY = (150, 170, 200, 255); FLM = (190, 80, 50, 255)
INK = (40, 36, 34, 255); CRM = (230, 220, 196, 255); BLU2 = (70, 100, 150, 255); GRN2 = (90, 130, 80, 255)
_c39 = {}

def _panel(d, P, x0, y0, x1, y1, lw, kind):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=GLD, outline=GLDD, width=lw)
    ix0, iy0, ix1, iy1 = x0 + .02, y0 + .02, x1 - .02, y1 - .02
    if kind == "c":   # pannello centrale: cielo in alto, arco, bilancia schematica al centro, terra in basso
        d.rectangle([P(ix0, iy0), P(ix1, iy1)], fill=SKY)
        d.rectangle([P(ix0, (iy0 + iy1) / 2 + .1), P(ix1, iy1)], fill=(120, 100, 70, 255))
        cx = (ix0 + ix1) / 2; hh = iy1 - iy0; iy0 = iy0 + 0 * hh
        d.arc([P(cx - .16, iy0 + .03), P(cx + .16, iy0 + .3)], 180, 360, fill=(200, 120, 160, 255), width=lw)
        d.ellipse([P(cx - .04, iy0 + .07), P(cx + .04, iy0 + .15)], fill=CRM)
        d.line([P(cx, iy0 + .32), P(cx, iy0 + .44)], fill=INK, width=lw)
        d.line([P(cx - .1, iy0 + .36), P(cx + .1, iy0 + .36)], fill=INK, width=lw)
        for sx in (-.1, .1):
            d.line([P(cx + sx, iy0 + .36), P(cx + sx, iy0 + .42)], fill=INK, width=max(2, lw // 2))
            d.arc([P(cx + sx - .04, iy0 + .40), P(cx + sx + .04, iy0 + .46)], 0, 180, fill=INK, width=lw)
    elif kind == "l":  # pannello sinistro: luce e una porta d'oro stilizzata
        d.rectangle([P(ix0, iy0), P(ix1, iy1)], fill=(170, 190, 210, 255))
        d.rectangle([P(ix0 + .03, iy0 + (iy1 - iy0) * .12), P(ix1 - .03, iy0 + (iy1 - iy0) * .5)], fill=GLD, outline=GLDD, width=lw)
        d.polygon([P(ix0 + .03, iy0 + (iy1 - iy0) * .12), P((ix0 + ix1) / 2, iy0 + .005), P(ix1 - .03, iy0 + (iy1 - iy0) * .12)], fill=GLD)
        d.rectangle([P(ix0, iy0 + (iy1 - iy0) * .72), P(ix1, iy1)], fill=(140, 150, 120, 255))
    else:              # pannello destro: toni scuri e rossi
        d.rectangle([P(ix0, iy0), P(ix1, iy1)], fill=(70, 50, 50, 255))
        hh = iy1 - iy0
        for k in range(4):
            y = iy0 + hh * (.1 + k * .2)
            d.polygon([P(ix0 + .01, y + hh * .14), P((ix0 + ix1) / 2 - .02, y), P((ix0 + ix1) / 2, y + hh * .14)], fill=FLM)
            d.polygon([P((ix0 + ix1) / 2, y + hh * .16), P(ix1 - .02, y + hh * .04), P(ix1 - .01, y + hh * .16)], fill=FLM)

def spic39(name, size):
    k = (name, size)
    if k in _c39: return _c39[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 70)
    if name == "triptych":   # trittico aperto: schema a tre pannelli, non l'opera
        _panel(d, P, .04, .26, .30, .74, lw, "l"); _panel(d, P, .30, .20, .70, .80, lw, "c"); _panel(d, P, .70, .26, .96, .74, lw, "r")
    elif name == "triptych_closed":  # trittico chiuso: due ante grigie con due sagome in preghiera
        for x0 in (.18, .5):
            d.rectangle([P(x0, .2), P(x0 + .32, .8)], fill=GLD, outline=GLDD, width=lw)
            d.rectangle([P(x0 + .03, .23), P(x0 + .29, .77)], fill=(150, 150, 150, 255))
            cx = x0 + .16
            d.ellipse([P(cx - .045, .36), P(cx + .045, .45)], fill=(205, 205, 205, 255))
            d.polygon([P(cx - .09, .72), P(cx - .06, .48), P(cx + .06, .48), P(cx + .09, .72)], fill=(205, 205, 205, 255))
            d.line([P(cx, .5), P(cx + (.07 if x0 < .3 else -.07), .44)], fill=(120, 120, 120, 255), width=lw)
    elif name == "galley":    # galea mediterranea: scafo lungo, remi, vela latina, bandiera senza stemma
        d.polygon([P(.06, .6), P(.94, .6), P(.84, .72), P(.16, .72)], fill=WOOD)
        for j in range(9):
            x = .2 + j * .07; d.line([P(x, .66), P(x - .05, .82)], fill=(90, 60, 40, 255), width=lw)
        d.line([P(.5, .6), P(.5, .14)], fill=WOOD, width=lw * 2)
        d.polygon([P(.5, .16), P(.82, .5), P(.3, .5)], fill=CRM, outline=(170, 160, 140, 255))
        d.polygon([P(.5, .14), P(.62, .1), P(.5, .06)], fill=(170, 60, 50, 255))
        d.rectangle([P(0, .82), P(1, .9)], fill=(70, 110, 150, 255))
    elif name == "cog":       # nave del nord (caracca/cocca): scafo alto, due castelli, vela quadra
        d.polygon([P(.12, .5), P(.88, .5), P(.78, .76), P(.22, .76)], fill=(100, 70, 45, 255))
        d.rectangle([P(.12, .4), P(.3, .5)], fill=(120, 85, 55, 255)); d.rectangle([P(.72, .42), P(.9, .5)], fill=(120, 85, 55, 255))
        d.line([P(.5, .5), P(.5, .1)], fill=WOOD, width=lw * 2)
        d.rectangle([P(.32, .16), P(.68, .44)], fill=CRM, outline=(170, 160, 140, 255), width=lw)
        d.line([P(.5, .16), P(.5, .44)], fill=(190, 60, 50, 255), width=lw * 2)
        d.polygon([P(.5, .1), P(.62, .07), P(.5, .03)], fill=(200, 200, 200, 255))
        d.rectangle([P(0, .76), P(1, .86)], fill=(70, 110, 150, 255))
    elif name == "alum":      # sacchi di allume (minerale bianco usato per tingere i tessuti)
        for j, (x, y) in enumerate([(.3, .62), (.62, .62), (.46, .4)]):
            d.rounded_rectangle([P(x - .16, y - .14), P(x + .16, y + .16)], S // 20, fill=(200, 180, 140, 255), outline=(140, 120, 90, 255), width=lw)
            d.line([P(x - .06, y - .14), P(x + .06, y - .14)], fill=(140, 120, 90, 255), width=lw * 2)
        for j in range(7):
            x = .2 + j * .1; d.polygon([P(x, .86), P(x + .04, .8), P(x + .08, .86)], fill=(245, 245, 245, 255), outline=(180, 180, 180, 255))
    elif name == "cloth":     # rotoli di stoffa
        for j, c in enumerate([(160, 50, 50, 255), (60, 90, 150, 255), (90, 130, 80, 255)]):
            y = .3 + j * .18
            d.rounded_rectangle([P(.16, y), P(.84, y + .14)], S // 14, fill=c, outline=INK, width=lw)
            d.ellipse([P(.78, y), P(.9, y + .14)], fill=tuple(min(255, v + 40) for v in c[:3]) + (255,), outline=INK, width=lw)
    elif name == "hanse":     # rete di città mercantili collegate (schema), con una piccola nave
        pts = [(.2, .3), (.48, .2), (.78, .32), (.3, .62), (.62, .56), (.84, .72)]
        for (p_, q_) in [(0, 1), (1, 2), (0, 3), (1, 4), (2, 4), (3, 4), (4, 5), (2, 5)]:
            d.line([P(*pts[p_]), P(*pts[q_])], fill=GLDD, width=lw)
        for (x, y) in pts:
            d.ellipse([P(x - .06, y - .06), P(x + .06, y + .06)], fill=GLD, outline=INK, width=lw)
            d.rectangle([P(x - .025, y - .03), P(x + .025, y + .02)], fill=INK)
        d.polygon([P(.36, .84), P(.6, .84), P(.56, .9), P(.4, .9)], fill=WOOD); d.line([P(.48, .84), P(.48, .74)], fill=WOOD, width=lw)
        d.rectangle([P(.43, .75), P(.53, .82)], fill=CRM)
    elif name == "letter_marque":  # lettera di corsa: pergamena con sigillo pendente
        d.rectangle([P(.2, .1), P(.8, .74)], fill=CRM, outline=(170, 150, 110, 255), width=lw)
        for j in range(6): d.line([P(.28, .2 + j * .08), P(.72 - (j % 2) * .1, .2 + j * .08)], fill=(120, 100, 80, 255), width=lw)
        d.line([P(.5, .74), P(.5, .84)], fill=(170, 60, 50, 255), width=lw)
        d.ellipse([P(.42, .82), P(.58, .96)], fill=(170, 50, 40, 255))
    elif name == "papal":     # tiara stilizzata (autorità del papa), senza stemmi
        for j, y in enumerate((.66, .5, .34)):
            w = .28 - j * .05
            d.rounded_rectangle([P(.5 - w, y - .08), P(.5 + w, y + .1)], S // 30, fill=(235, 235, 235, 255), outline=GLDD, width=lw)
            d.line([P(.5 - w, y + .1), P(.5 + w, y + .1)], fill=GLD, width=lw * 2)
        d.ellipse([P(.46, .14), P(.54, .22)], fill=GLD)
        d.line([P(.5, .22), P(.5, .26)], fill=GLD, width=lw)
    elif name == "pillar":    # pilastro di chiesa gotica con il trittico appeso
        d.rectangle([P(.12, .05), P(.3, .95)], fill=(170, 160, 150, 255), outline=(120, 110, 100, 255), width=lw)
        d.polygon([P(.3, .05), P(.6, .05), P(.6, .1)], fill=(150, 140, 130, 255))
        _panel(d, P, .38, .36, .52, .64, max(2, lw // 2), "l"); _panel(d, P, .52, .32, .74, .68, max(2, lw // 2), "c"); _panel(d, P, .74, .36, .88, .64, max(2, lw // 2), "r")
    elif name == "chapel":    # cappella in collina con cipresso (verso Fiesole), schema
        d.polygon([P(0, .8), P(.4, .62), P(.8, .7), P(1, .8), P(1, 1), P(0, 1)], fill=GRN2)
        d.rectangle([P(.34, .42), P(.7, .74)], fill=(225, 210, 180, 255), outline=(150, 130, 100, 255), width=lw)
        d.polygon([P(.3, .44), P(.52, .26), P(.74, .44)], fill=(170, 80, 60, 255))
        d.rounded_rectangle([P(.47, .56), P(.57, .74)], S // 30, fill=(110, 80, 50, 255))
        d.ellipse([P(.8, .3), P(.9, .7)], fill=(50, 80, 50, 255))
    elif name == "crate_art": # cassa di legno a doghe per il trasporto di opere d'arte
        d.rectangle([P(.1, .28), P(.9, .82)], fill=(180, 135, 85, 255), outline=(110, 75, 45, 255), width=lw)
        for j in range(1, 4):
            y = .28 + j * .135; d.line([P(.1, y), P(.9, y)], fill=(130, 90, 55, 255), width=max(2, lw // 2))
        for x in (.1, .86): d.rectangle([P(x, .28), P(x + .04, .82)], fill=(140, 100, 60, 255))
        d.line([P(.14, .3), P(.86, .8)], fill=(140, 100, 60, 255), width=lw * 2)
        d.rectangle([P(.3, .47), P(.7, .63)], fill=(230, 220, 196, 255), outline=(170, 50, 40, 255), width=max(2, lw // 2))
        d.text(P(.5, .55), "FRAGILE", font=font(OSW, int(S * .07), 700), fill=(170, 50, 40, 255), anchor="mm")
    elif name == "risk":      # lista di controllo del rischio con termometro e bolla d'umidità
        d.rectangle([P(.16, .12), P(.64, .86)], fill=CRM, outline=(150, 140, 120, 255), width=lw)
        for j in range(5):
            y = .24 + j * .13
            d.rectangle([P(.22, y - .03), P(.28, y + .03)], outline=INK, width=lw); d.line([P(.33, y), P(.58, y)], fill=(120, 110, 100, 255), width=lw)
            if j < 3: d.line([P(.22, y), P(.25, y + .03), P(.29, y - .04)], fill=(50, 140, 70, 255), width=lw)
        d.rounded_rectangle([P(.74, .2), P(.82, .74)], S // 20, fill=(240, 240, 240, 255), outline=INK, width=lw)
        d.ellipse([P(.7, .68), P(.86, .84)], fill=(190, 50, 50, 255)); d.rectangle([P(.765, .4), P(.795, .72)], fill=(190, 50, 50, 255))
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c39[k] = im
    return im

_prev_icon_39 = fx.icon
def _icon_39(name, size, color=None):
    if isinstance(name, str):
        m = spic39(name, size)
        if m is not None: return m
    return _prev_icon_39(name, size, color)
fx.icon = _icon_39

def cover_folder39(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 39, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 039", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL QUADRO\nCATTURATO\nIN MARE", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "BRUGES 1473 · DANZICA", font=font(TYPE, int(w * 0.045)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
