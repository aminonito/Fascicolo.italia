# Elementi grafici del caso 043 (il processo a Galileo Galilei: Pisa, Padova, Firenze, Roma, Siena, Arcetri, Leida).
# Tutto disegnato da codice: persone, strumenti e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "042-cupido"))
from cup import *
import cup, fx

WPL.update({"Pisa": (10.40, 43.72), "Padova": (11.88, 45.41), "Firenze": (11.25, 43.77), "Roma": (12.50, 41.90),
            "Siena": (11.33, 43.32), "Venezia": (12.33, 45.44), "Leida": (4.49, 52.16), "Varsavia": (21.01, 52.23),
            "Torun": (18.60, 53.01)})

SKY = (24, 34, 64, 255); SUNC = (250, 200, 60, 255); EARTHC = (70, 130, 200, 255); LAND = (90, 160, 90, 255)
BRASS = (190, 150, 70, 255); WOOD = (130, 90, 50, 255); INK3 = (40, 36, 34, 255); PAPER = (236, 226, 200, 255)
_c43 = {}

def _earth(d, P, cx, cy, r, lw):
    d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], fill=EARTHC, outline=(30, 60, 110, 255), width=lw)
    d.ellipse([P(cx - r * .5, cy - r * .4), P(cx + r * .1, cy + r * .2)], fill=LAND)
    d.ellipse([P(cx + r * .1, cy + r * .2), P(cx + r * .6, cy + r * .6)], fill=LAND)

def _sun(d, P, cx, cy, r, lw):
    for k in range(12):
        a = k * math.pi / 6
        d.line([P(cx + math.cos(a) * r * 1.15, cy + math.sin(a) * r * 1.15), P(cx + math.cos(a) * r * 1.5, cy + math.sin(a) * r * 1.5)], fill=SUNC, width=lw * 2)
    d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], fill=SUNC, outline=(220, 150, 30, 255), width=lw)

def spic43(name, size):
    k = (name, size)
    if k in _c43: return _c43[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 45)
    if name == "telescope":      # cannocchiale su treppiede (schema generico)
        d.polygon([P(.12, .5), P(.78, .2), P(.84, .32), P(.18, .62)], fill=WOOD, outline=(80, 50, 25, 255))
        d.polygon([P(.78, .2), P(.9, .15), P(.94, .26), P(.84, .32)], fill=BRASS, outline=(120, 90, 40, 255))
        d.ellipse([P(.08, .5), P(.18, .62)], fill=BRASS)
        for (x, y) in ((.3, .92), (.5, .92), (.68, .92)):
            d.line([P(.48, .45), P(x, y)], fill=(90, 60, 30, 255), width=lw * 2)
    elif name == "helio":        # Sole al centro, Terra in orbita (schema)
        d.ellipse([P(.06, .06), P(.94, .94)], outline=(200, 200, 210, 200), width=lw)
        d.ellipse([P(.24, .24), P(.76, .76)], outline=(200, 200, 210, 160), width=lw)
        _sun(d, P, .5, .5, .12, lw); _earth(d, P, .86, .3, .07, lw)
        d.ellipse([P(.27, .62), P(.33, .68)], fill=(230, 220, 200, 255))
    elif name == "geocen":       # Terra al centro, Sole in orbita (schema)
        d.ellipse([P(.06, .06), P(.94, .94)], outline=(200, 200, 210, 200), width=lw)
        d.ellipse([P(.24, .24), P(.76, .76)], outline=(200, 200, 210, 160), width=lw)
        _earth(d, P, .5, .5, .13, lw); _sun(d, P, .84, .3, .06, lw)
        d.ellipse([P(.27, .62), P(.33, .68)], fill=(230, 220, 200, 255))
    elif name == "earthspin":    # la Terra con freccia di rotazione
        _earth(d, P, .5, .52, .3, lw)
        d.arc([P(.1, .12), P(.9, .92)], 200, 330, fill=RED4, width=lw * 2)
        d.polygon([P(.84, .2), P(.92, .34), P(.78, .34)], fill=RED4)
    elif name == "jupiter":      # pianeta con quattro lune (schema)
        d.ellipse([P(.36, .36), P(.64, .64)], fill=(214, 170, 120, 255), outline=(150, 110, 70, 255), width=lw)
        for y in (.44, .5, .56): d.line([P(.37, y), P(.63, y)], fill=(170, 120, 80, 255), width=lw)
        for x in (.1, .22, .78, .9): d.ellipse([P(x - .03, .47), P(x + .03, .53)], fill=(240, 240, 240, 255))
    elif name == "moonmount":    # Luna con crateri e montagne (schema)
        d.ellipse([P(.12, .12), P(.88, .88)], fill=(220, 218, 210, 255), outline=(150, 148, 140, 255), width=lw)
        for (x, y, r) in ((.35, .35, .08), (.6, .55, .1), (.42, .68, .06), (.68, .3, .05)):
            d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(180, 178, 170, 255))
        d.polygon([P(.5, .9), P(.6, .76), P(.7, .88)], fill=(160, 158, 150, 255))
    elif name == "venus":        # fasi di Venere (schema)
        for j, x in enumerate((.16, .38, .62, .84)):
            r = .08 + .02 * j
            d.ellipse([P(x - r, .5 - r), P(x + r, .5 + r)], fill=(40, 40, 50, 255), outline=(200, 200, 200, 255), width=lw)
            d.pieslice([P(x - r, .5 - r), P(x + r, .5 + r)], 90 - 30 * (3 - j), 270 + 30 * (3 - j), fill=(245, 240, 220, 255))
    elif name == "dialogue":     # libro con tre figure stilizzate in copertina (schema, non la copertina reale)
        d.rectangle([P(.2, .08), P(.8, .92)], fill=(150, 110, 70, 255), outline=(90, 60, 30, 255), width=lw)
        d.rectangle([P(.26, .14), P(.74, .86)], fill=PAPER)
        for x in (.36, .5, .64):
            d.ellipse([P(x - .04, .42), P(x + .04, .5)], fill=INK3); d.rectangle([P(x - .04, .5), P(x + .04, .64)], fill=INK3)
        d.text(P(.5, .28), "DIALOGO", font=font(SERIF, int(S * .07), 700), fill=INK3, anchor="mm")
        d.text(P(.5, .76), "1632", font=font(SERIF, int(S * .07), 700), fill=INK3, anchor="mm")
    elif name == "messenger":    # opuscolo del 1610 (schema)
        d.rectangle([P(.24, .1), P(.76, .9)], fill=PAPER, outline=(120, 100, 70, 255), width=lw)
        d.text(P(.5, .3), "SIDEREUS", font=font(SERIF, int(S * .07), 700), fill=INK3, anchor="mm")
        d.text(P(.5, .42), "NUNCIUS", font=font(SERIF, int(S * .07), 700), fill=INK3, anchor="mm")
        for j in range(4): d.ellipse([P(.32 + j * .1, .62), P(.36 + j * .1, .66)], fill=INK3)
        d.text(P(.5, .8), "1610", font=font(SERIF, int(S * .06), 700), fill=INK3, anchor="mm")
    elif name == "scroll":       # pergamena con sigillo (sentenza, schema)
        d.rectangle([P(.2, .14), P(.8, .86)], fill=PAPER, outline=(140, 120, 80, 255), width=lw)
        for j in range(7): d.line([P(.28, .26 + j * .07), P(.72, .26 + j * .07)], fill=(140, 120, 90, 255), width=lw)
        d.ellipse([P(.58, .7), P(.74, .86)], fill=RED4)
    elif name == "kneel":        # figura inginocchiata davanti a un leggio (sagoma)
        d.ellipse([P(.3, .2), P(.44, .34)], fill=(226,220,206,255))
        d.polygon([P(.3, .36), P(.46, .36), P(.5, .62), P(.3, .62)], fill=(226,220,206,255))
        d.polygon([P(.3, .62), P(.56, .62), P(.56, .7), P(.3, .7)], fill=(226,220,206,255))
        d.rectangle([P(.64, .44), P(.8, .48)], fill=WOOD); d.line([P(.72, .48), P(.72, .82)], fill=WOOD, width=lw * 2)
        d.rectangle([P(.64, .4), P(.8, .44)], fill=PAPER)
    elif name == "villa43":      # villa in collina (schema generico)
        d.polygon([P(.0, .9), P(.3, .62), P(.6, .72), P(1, .58), P(1, 1), P(0, 1)], fill=(110, 150, 90, 255))
        d.rectangle([P(.3, .4), P(.72, .7)], fill=(232, 214, 170, 255), outline=(150, 120, 80, 255), width=lw)
        d.polygon([P(.26, .42), P(.51, .26), P(.76, .42)], fill=(170, 80, 60, 255))
        for x in (.36, .5, .62): d.rectangle([P(x, .48), P(x + .06, .58)], fill=(90, 70, 50, 255))
        for x in (.12, .86): d.ellipse([P(x - .04, .42), P(x + .04, .66)], fill=(50, 90, 50, 255))
    elif name == "tide":         # onde del mare (schema)
        for j in range(3):
            y = .4 + j * .16
            pts = [P(.06 + q * .04, y + .04 * math.sin(q * .9)) for q in range(23)]
            d.line(pts, fill=(60, 120, 200, 255), width=lw * 2)
    elif name == "pendulum":
        d.line([P(.2, .12), P(.8, .12)], fill=WOOD, width=lw * 2); d.line([P(.5, .12), P(.66, .7)], fill=INK3, width=lw)
        d.ellipse([P(.6, .66), P(.74, .8)], fill=BRASS)
        d.arc([P(.2, .4), P(.8, .9)], 30, 150, fill=(160, 160, 170, 255), width=lw)
    elif name == "inclined":     # piano inclinato con sfera (schema)
        d.polygon([P(.08, .8), P(.92, .8), P(.08, .3)], fill=WOOD, outline=(80, 50, 25, 255))
        d.ellipse([P(.36, .38), P(.5, .52)], fill=BRASS)
    elif name == "blindeye":     # occhio chiuso
        d.arc([P(.14, .3), P(.86, .7)], 20, 160, fill=(226,220,206,255), width=lw * 2)
        for x in (.3, .42, .58, .7): d.line([P(x, .62), P(x - .02, .72)], fill=(226,220,206,255), width=lw)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c43[k] = m
    return m

_prev_icon_43 = fx.icon
def _icon_43(name, size, color=None):
    if isinstance(name, str):
        m = spic43(name, size)
        if m is not None: return m
    return _prev_icon_43(name, size, color)
fx.icon = _icon_43

def cover_folder43(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 43, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 043", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "CONDANNATO\nPERCHÉ LA TERRA\nGIRA", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "PISA · PADOVA · FIRENZE · ROMA", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
