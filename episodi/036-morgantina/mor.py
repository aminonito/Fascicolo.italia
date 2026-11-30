# Elementi grafici del caso 036 (la Dea di Morgantina: scavo clandestino, Svizzera, Londra, Getty 1988, ritorno ad Aidone 2011):
# dea acrolito stilizzata (non è l'opera originale), dea in tre pezzi, cassetta di carote, campione di calcare, polline,
# moneta generica, teatro greco, crinale, foto istantanea con frammenti, base antisismica, cassa da trasporto, villa sul mare.
# Tutto disegnato da codice: nessuna foto, nessun logo di musei.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "035-sannicola"))
from snc import *
import snc, fx

WPL.update({"Morgantina": (14.48, 37.43), "Aidone": (14.45, 37.41), "Enna": (14.28, 37.57), "Gela": (14.25, 37.07), "Siracusa": (15.29, 37.08),
            "Chiasso": (9.03, 45.83), "Lugano": (8.95, 46.00), "Londra": (-0.13, 51.51), "Malibu": (-118.78, 34.03), "Los Angeles": (-118.24, 34.05),
            "Roma": (12.50, 41.90), "Ginevra": (6.14, 46.20), "Palermo": (13.36, 38.12), "Catania": (15.09, 37.50), "Princeton": (-74.66, 40.35),
            "New York": (-74.0, 40.71), "Fiumicino": (12.25, 41.79), "Cartagine": (10.32, 36.85), "Piazza Armerina": (14.37, 37.38)})

LS = (206, 190, 156, 255); LSD = (160, 144, 112, 255); MB = (244, 242, 236, 255); MBD = (200, 196, 188, 255)
GD = (214, 172, 70, 255); RD = (186, 40, 40, 255); WH = (240, 236, 226, 255); BR = (118, 84, 52, 255); GR = (80, 130, 90, 255)
OR = (230, 120, 40, 255); DK = (44, 44, 48, 255)

def _goddess(d, P, lw, pieces=False):
    # testa e braccia in marmo bianco, corpo panneggiato in calcare: sagoma stilizzata
    off = [(0, 0), (0, 0), (0, 0)] if not pieces else [(-.06, -.04), (.0, .03), (.07, .09)]
    o0, o1, o2 = off
    sh = lambda p, o: (p[0] + o[0], p[1] + o[1])
    up = [(.38, .30), (.62, .30), (.66, .52), (.34, .52)]
    mid = [(.34, .52), (.66, .52), (.70, .72), (.30, .72)]
    low = [(.30, .72), (.70, .72), (.74, .94), (.26, .94)]
    for poly, o in ((up, o0), (mid, o1), (low, o2)):
        d.polygon([P(*sh(p, o)) for p in poly], fill=LS, outline=LSD, width=lw)
    for k in range(5):
        x = .40 + k * .05
        d.line([P(*sh((x, .55), o1)), P(*sh((x - .02, .70), o1))], fill=LSD, width=lw // 2)
        d.line([P(*sh((x - .02, .75), o2)), P(*sh((x - .04, .92), o2))], fill=LSD, width=lw // 2)
    d.ellipse([P(*sh((.44, .14), o0)), P(*sh((.56, .28), o0))], fill=MB, outline=MBD, width=lw)
    d.line([P(*sh((.62, .32), o0)), P(*sh((.80, .40), o0))], fill=MB, width=lw * 3)
    d.line([P(*sh((.38, .32), o0)), P(*sh((.30, .48), o0))], fill=MB, width=lw * 3)

_c36 = {}
def spic36(name, size):
    k = (name, size)
    if k in _c36: return _c36[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 50)
    if name == "goddess":
        _goddess(d, P, lw)
    elif name == "goddess3":
        _goddess(d, P, lw, pieces=True)
        for y in (.52, .72): d.line([P(.20, y + .01), P(.26, y - .01)], fill=RD, width=lw)
    elif name == "carrots":
        d.rectangle([P(.10, .50), P(.90, .88)], fill=BR, outline=(80, 56, 34, 255), width=lw)
        for j in range(7):
            x = .16 + j * .11
            d.polygon([P(x, .52), P(x + .08, .52), P(x + .04, .30)], fill=OR)
            d.line([P(x + .04, .52), P(x + .01, .60)], fill=GR, width=lw)
            d.line([P(x + .04, .30), P(x + .02, .20)], fill=GR, width=lw); d.line([P(x + .04, .30), P(x + .07, .20)], fill=GR, width=lw)
        for y in (.62, .75): d.line([P(.10, y), P(.90, y)], fill=(80, 56, 34, 255), width=lw)
    elif name == "rock":
        d.polygon([P(.14, .70), P(.22, .40), P(.46, .28), P(.74, .34), P(.88, .58), P(.80, .80), P(.36, .84)], fill=LS, outline=LSD, width=lw)
        for (x, y) in [(.36, .50), (.56, .46), (.66, .64), (.44, .68), (.30, .62)]: d.ellipse([P(x, y), P(x + .03, y + .03)], fill=LSD)
        d.rectangle([P(.60, .10), P(.86, .26)], fill=WH, outline=(120, 110, 90, 255), width=lw // 2)
        d.text(P(.73, .18), "A-1", font=font(OSW, int(S * .07), 700), fill=(60, 50, 40, 255), anchor="mm")
    elif name == "pollen":
        for (x, y, r) in [(.34, .40, .14), (.64, .34, .10), (.58, .66, .16), (.28, .70, .08)]:
            d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(226, 196, 70, 255), outline=(170, 140, 40, 255), width=lw)
            for j in range(10):
                a = j * math.pi / 5; d.line([P(x + r * math.cos(a), y + r * math.sin(a)), P(x + (r + .03) * math.cos(a), y + (r + .03) * math.sin(a))], fill=(170, 140, 40, 255), width=lw)
    elif name == "ancoin":
        d.ellipse([P(.10, .10), P(.90, .90)], fill=(176, 120, 70, 255), outline=(120, 80, 40, 255), width=lw * 2)
        d.ellipse([P(.18, .18), P(.82, .82)], outline=(140, 96, 52, 255), width=lw)
        d.ellipse([P(.36, .28), P(.62, .56)], fill=(150, 100, 56, 255))
        d.polygon([P(.30, .70), P(.70, .70), P(.62, .56), P(.38, .56)], fill=(150, 100, 56, 255))
    elif name == "theatre":
        for j in range(7):
            r = .44 - j * .05
            d.pieslice([P(.5 - r, .80 - r), P(.5 + r, .80 + r)], 180, 360, fill=((200, 186, 150, 255) if j % 2 else (176, 160, 124, 255)))
        d.rectangle([P(.04, .80), P(.96, .90)], fill=(150, 134, 100, 255))
        for x in (.5,):
            d.line([P(x, .36), P(x, .80)], fill=(140, 124, 92, 255), width=lw)
    elif name == "ridge":
        d.polygon([P(0, .80), P(.12, .56), P(.30, .50), P(.56, .46), P(.74, .38), P(.86, .30), P(1, .46), P(1, .80)], fill=(120, 140, 90, 255))
        d.polygon([P(0, .80), P(1, .80), P(1, .92), P(0, .92)], fill=(160, 150, 100, 255))
        for x in (.36, .44, .52): d.rectangle([P(x, .42), P(x + .04, .48)], fill=LS)
    elif name == "snapshot":
        d.rectangle([P(.14, .10), P(.86, .90)], fill=WH, outline=(190, 186, 176, 255), width=lw)
        d.rectangle([P(.20, .16), P(.80, .68)], fill=(70, 66, 60, 255))
        for (x0, y0, x1, y1) in [(.26, .40, .40, .62), (.44, .34, .58, .62), (.62, .44, .74, .62)]:
            d.polygon([P(x0, y1), P(x0 + .01, y0), P(x1 - .01, y0), P(x1, y1)], fill=LS)
        d.ellipse([P(.30, .24), P(.36, .32)], fill=MB)
    elif name == "seisbase":
        d.rectangle([P(.16, .58), P(.84, .70)], fill=(150, 154, 160, 255), outline=(96, 100, 108, 255), width=lw)
        d.rectangle([P(.12, .78), P(.88, .88)], fill=(110, 114, 120, 255))
        for x in (.24, .42, .58, .76):
            d.ellipse([P(x - .05, .70), P(x + .05, .78)], fill=(230, 190, 60, 255), outline=(150, 120, 30, 255), width=lw)
        d.rectangle([P(.40, .20), P(.60, .58)], fill=LS); d.ellipse([P(.44, .10), P(.56, .22)], fill=MB)
    elif name == "case":
        d.rectangle([P(.10, .24), P(.90, .86)], fill=(170, 130, 80, 255), outline=(110, 80, 46, 255), width=lw)
        for x in (.10, .90): d.rectangle([P(x - .04, .24), P(x + .04, .86)], fill=(130, 96, 58, 255))
        d.text(P(.5, .44), "FRAGILE", font=font(OSW, int(S * .1), 700), fill=RD, anchor="mm")
        d.line([P(.40, .68), P(.50, .58), P(.60, .68)], fill=DK, width=lw); d.line([P(.50, .58), P(.50, .78)], fill=DK, width=lw)
    elif name == "seavilla":
        d.rectangle([P(0, .76), P(1, .96)], fill=(70, 130, 190, 255))
        d.rectangle([P(.16, .40), P(.84, .72)], fill=(236, 220, 186, 255), outline=(170, 150, 110, 255), width=lw)
        d.polygon([P(.10, .42), P(.50, .24), P(.90, .42)], fill=(180, 80, 60, 255))
        for x in (.26, .40, .54, .68): d.rectangle([P(x, .48), P(x + .06, .70)], fill=(250, 246, 236, 255))
        d.line([P(.94, .76), P(.94, .40)], fill=BR, width=lw * 2)
        for a in (200, 250, 290, 340): d.arc([P(.84, .30), P(1.04, .50)], a, a + 40, fill=GR, width=lw * 2)
    elif name == "shovel_dig":
        d.line([P(.24, .20), P(.52, .70)], fill=BR, width=lw * 2)
        d.polygon([P(.46, .66), P(.62, .62), P(.66, .86), P(.50, .90)], fill=(170, 176, 184, 255))
        d.polygon([P(0, .86), P(.40, .80), P(.70, .84), P(1, .80), P(1, 1), P(0, 1)], fill=(90, 70, 50, 255))
    elif name == "lawbook":
        d.rectangle([P(.20, .14), P(.80, .88)], fill=(120, 30, 30, 255), outline=(80, 20, 20, 255), width=lw)
        d.rectangle([P(.26, .20), P(.74, .82)], outline=GD, width=lw // 2)
        d.text(P(.5, .50), "§", font=font(SERIF, int(S * .3)), fill=GD, anchor="mm")
    elif name == "plan":
        d.rectangle([P(.08, .12), P(.92, .88)], fill=(46, 80, 140, 255))
        for j in range(1, 8): d.line([P(.08 + j * .105, .12), P(.08 + j * .105, .88)], fill=(150, 180, 220, 255), width=lw)
        for j in range(1, 7): d.line([P(.08, .12 + j * .108), P(.92, .12 + j * .108)], fill=(150, 180, 220, 255), width=lw)
        d.rectangle([P(.40, .40), P(.62, .60)], fill=(230, 200, 80, 255))
    elif name == "shake":
        d.polygon([P(.04, .40), P(.30, .40), P(.52, .50), P(.40, .62), P(.04, .62)], fill=(60, 80, 130, 255))
        d.polygon([P(.96, .40), P(.70, .40), P(.48, .50), P(.60, .62), P(.96, .62)], fill=(120, 60, 50, 255))
        d.rounded_rectangle([P(.30, .38), P(.70, .66)], radius=int(S * .08), fill=(226, 186, 150, 255), outline=(170, 130, 100, 255), width=lw)
        for x in (.40, .48, .56): d.line([P(x, .42), P(x, .62)], fill=(170, 130, 100, 255), width=lw // 2)
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c36[k] = im
    return im

_prev_icon_36 = fx.icon
def _icon_36(name, size, color=None):
    if isinstance(name, str):
        m = spic36(name, size)
        if m is not None: return m
    return _prev_icon_36(name, size, color)
fx.icon = _icon_36

def cover_folder36(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 43, 0.6); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, w - 30, h - 30], outline=(120, 90, 50, 255), width=3)
    d.text((w / 2, h * .28), "FASCICOLO N. 036", font=font(TYPE, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .50), "LA DEA IN TRE PEZZI", font=font(SERIF, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .66), "MORGANTINA · MALIBU · AIDONE", font=font(TYPE, int(w * .045)), fill=(90, 70, 50, 255), anchor="mm")
    recon_label(d, w, h)
    return im
