# Elementi grafici del caso 056 (il caso Braibanti: il reato di plagio, 1964-1981).
# Tutto disegnato da codice: persone, edifici, libri e documenti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "055-cavalli"))
from g55 import *
import g55, fx, pon, fi

WPL.update({"Fiorenzuola d'Arda": (9.91, 44.93), "Castell'Arquato": (9.87, 44.85), "Piacenza": (9.69, 45.05), "Parma": (10.33, 44.80),
            "Firenze": (11.25, 43.77), "Modena": (10.93, 44.65), "Verona": (10.99, 45.44), "Roma": (12.50, 41.90), "Venezia": (12.34, 45.44)})

_c56 = {}
INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (190, 44, 38, 255); GLD = (222, 178, 70, 255)
BRK = (160, 92, 62, 255); BRK2 = (120, 66, 44, 255); STONE = (214, 200, 176, 255); GRY = (120, 120, 126, 255)

def _book(d, P, lw, col, title, sub, S):
    d.rectangle([P(.2, .1), P(.8, .9)], fill=col, outline=INK, width=lw)
    d.rectangle([P(.2, .1), P(.27, .9)], fill=tuple(max(0, c - 40) for c in col[:3]) + (255,))
    d.rectangle([P(.33, .25), P(.74, .5)], outline=GLD, width=lw)
    f = fi.font(fi.OSW, int(S * .07), 700)
    for j, ln in enumerate(title.split("\n")):
        d.text(P(.535, .32 + j * .09), ln, font=f, fill=GLD, anchor="mm")
    if sub: d.text(P(.535, .7), sub, font=fi.font(fi.OSW, int(S * .09), 700), fill=PAP, anchor="mm")

def spic56(name, size):
    k = (name, size)
    if k in _c56: return _c56[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 60)
    if name == "ant":                                # formica stilizzata (schema)
        BK = (176, 104, 52, 255)
        d.ellipse([P(.08, .42), P(.3, .6)], fill=BK)          # testa
        d.ellipse([P(.3, .44), P(.5, .58)], fill=BK)          # torace
        d.ellipse([P(.5, .36), P(.92, .66)], fill=BK)         # addome
        for x, s in ((.34, -1), (.4, -1), (.46, -1), (.34, 1), (.4, 1), (.46, 1)):
            d.line([P(x, .51), P(x + (x - .4) * 1.8, .51 + s * .14), P(x + (x - .4) * 2.4 - .02, .51 + s * .26)], fill=BK, width=lw * 2)
        d.line([P(.14, .44), P(.08, .3), P(.02, .26)], fill=BK, width=lw * 2)
        d.line([P(.2, .43), P(.2, .28), P(.14, .22)], fill=BK, width=lw * 2)
        d.ellipse([P(.13, .46), P(.17, .5)], fill=(230, 220, 200, 255))
    elif name == "anthill":                          # formicaio artificiale: teca con gallerie
        d.rectangle([P(.1, .2), P(.9, .85)], fill=(196, 160, 110, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .2), P(.9, .85)], outline=(220, 230, 240, 255), width=lw * 2)
        for pts in ([(.2, .3), (.35, .45), (.3, .6), (.5, .7)], [(.5, .3), (.55, .45), (.75, .5), (.7, .72)], [(.35, .45), (.6, .4)]):
            d.line([P(*q) for q in pts], fill=(110, 78, 48, 255), width=lw * 4)
        for q in ((.2, .3), (.5, .7), (.7, .72), (.75, .5)): d.ellipse([P(q[0] - .05, q[1] - .04), P(q[0] + .05, q[1] + .04)], fill=(110, 78, 48, 255))
        for q in ((.3, .58), (.56, .44), (.68, .7)): d.ellipse([P(q[0] - .015, q[1] - .01), P(q[0] + .015, q[1] + .01)], fill=INK)
        d.rectangle([P(.06, .85), P(.94, .9)], fill=(120, 90, 60, 255))
    elif name == "torrione":                         # torre medievale in mattoni con merli (schema generico)
        d.rectangle([P(.3, .22), P(.7, .92)], fill=BRK, outline=INK, width=lw)
        for x in (.3, .4, .5, .6):
            d.rectangle([P(x, .14), P(x + .06, .22)], fill=BRK, outline=INK, width=lw)
        for y in range(8):
            d.line([P(.3, .3 + y * .08), P(.7, .3 + y * .08)], fill=BRK2, width=max(1, lw // 2))
        for (x, y) in ((.4, .34), (.55, .34), (.47, .55)):
            d.rectangle([P(x, y), P(x + .06, y + .1)], fill=(40, 34, 40, 255))
            d.pieslice([P(x, y - .03), P(x + .06, y + .03)], 180, 360, fill=(40, 34, 40, 255))
        d.rectangle([P(.45, .78), P(.55, .92)], fill=(90, 60, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .92), P(.9, .95)], fill=(110, 130, 80, 255))
    elif name == "mind":                             # profilo di testa con spirale (schema: la "mente")
        d.polygon([P(.3, .9), P(.3, .7), P(.2, .62), P(.22, .5), P(.18, .44), P(.24, .4), P(.26, .26), P(.4, .12), P(.6, .1), P(.76, .2), P(.82, .38), P(.76, .56), P(.66, .66), P(.66, .9)], fill=(70, 90, 120, 255), outline=INK)
        cx, cy = .53, .36
        pts = [P(cx + .012 * t * math.cos(t), cy + .012 * t * math.sin(t)) for t in [j * .2 for j in range(70)]]
        d.line(pts, fill=GLD, width=lw * 2)
    elif name == "mind2":                            # due profili: uno "dentro la mente" dell'altro (tesi dell'accusa)
        for ox, col in ((-.16, (70, 90, 120, 255)), (.16, (110, 70, 70, 255))):
            fl = 1 if ox < 0 else -1
            Q = lambda a, b: P(.5 + ox + fl * (a - .5) * .7, .15 + b * .7)
            d.polygon([Q(.3, .95), Q(.3, .7), Q(.18, .6), Q(.22, .48), Q(.26, .26), Q(.42, .12), Q(.62, .1), Q(.78, .22), Q(.82, .42), Q(.7, .62), Q(.66, .95)], fill=col, outline=INK)
        d.line([P(.4, .38), P(.6, .38)], fill=GLD, width=lw * 3)
        d.polygon([P(.6, .33), P(.68, .38), P(.6, .43)], fill=GLD)
        d.text(P(.5, .08), "?", font=fi.font(fi.OSW, int(S * .14), 700), fill=GLD, anchor="mm")
    elif name == "theater":                          # palcoscenico con sipario
        d.rectangle([P(.06, .14), P(.94, .9)], fill=(30, 26, 30, 255), outline=INK, width=lw)
        d.polygon([P(.06, .14), P(.3, .14), P(.2, .5), P(.24, .9), P(.06, .9)], fill=(150, 34, 34, 255))
        d.polygon([P(.94, .14), P(.7, .14), P(.8, .5), P(.76, .9), P(.94, .9)], fill=(150, 34, 34, 255))
        d.rectangle([P(.06, .1), P(.94, .2)], fill=(170, 40, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.06, .82), P(.94, .9)], fill=(120, 90, 60, 255))
        d.ellipse([P(.42, .3), P(.58, .62)], fill=(250, 240, 200, 90))
        draw_person = fx.draw_person
    elif name == "clinic":                           # edificio sanitario generico (schema, nessun simbolo ufficiale)
        d.rectangle([P(.12, .3), P(.88, .9)], fill=(226, 224, 214, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .24), P(.88, .3)], fill=(150, 160, 170, 255), outline=INK, width=lw)
        for r in range(3):
            for c in range(4):
                d.rectangle([P(.18 + c * .18, .36 + r * .16), P(.28 + c * .18, .46 + r * .16)], fill=(120, 140, 160, 255), outline=INK, width=max(1, lw // 2))
        for x in (.2, .32, .44, .56, .68, .8): d.line([P(x, .36), P(x, .78)], fill=(90, 90, 96, 140), width=max(1, lw // 2))
        d.rectangle([P(.44, .74), P(.56, .9)], fill=(90, 80, 70, 255))
    elif name == "codex603":
        _book(d, P, lw, (60, 70, 100, 255), "CODICE\nPENALE", "ART. 603", S)
        d.text(P(.535, .82), "1930", font=fi.font(fi.COURR, int(S * .05)), fill=PAP, anchor="mm")
    elif name == "codex603x":
        _book(d, P, lw, (60, 70, 100, 255), "CODICE\nPENALE", "ART. 603", S)
        d.line([P(.18, .58), P(.86, .82)], fill=RED_, width=lw * 4); d.line([P(.18, .82), P(.86, .58)], fill=RED_, width=lw * 4)
    elif name == "costituzione":
        _book(d, P, lw, (150, 40, 40, 255), "COSTITU-\nZIONE", "ART. 25", S)
    elif name == "signatures":                       # foglio di firme (schema)
        d.rectangle([P(.2, .08), P(.8, .92)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .15), "APPELLO", font=fi.font(fi.OSW, int(S * .07), 700), fill=INK, anchor="mm")
        for j in range(8):
            y = .27 + j * .08
            d.line([P(.26, y + .03), P(.36, y - .01), P(.44, y + .03), P(.54, y - .02), P(.62, y + .02), P(.68 - (j % 3) * .04, y)], fill=(40, 50, 110, 255), width=max(2, lw // 2 + 1))
    elif name == "poem":                             # foglio di versi
        d.rectangle([P(.22, .08), P(.78, .92)], fill=PAP, outline=INK, width=lw)
        for j in range(10):
            w_ = .5 - (j * 37 % 7) * .04
            d.line([P(.3, .18 + j * .07), P(.3 + w_ * .9, .18 + j * .07)], fill=(90, 80, 70, 255), width=max(2, lw // 2))
    elif name == "typewriter":
        d.rectangle([P(.14, .5), P(.86, .86)], fill=(60, 64, 70, 255), outline=INK, width=lw)
        d.rectangle([P(.26, .2), P(.74, .5)], fill=PAP, outline=INK, width=lw)
        for j in range(4): d.line([P(.32, .28 + j * .05), P(.68 - j * .04, .28 + j * .05)], fill=(90, 80, 70, 255), width=max(2, lw // 2))
        d.rectangle([P(.1, .46), P(.9, .52)], fill=(40, 40, 44, 255))
        for r in range(3):
            for c in range(8): d.ellipse([P(.2 + c * .08, .58 + r * .08), P(.25 + c * .08, .63 + r * .08)], fill=(220, 220, 210, 255))
    elif name == "palazzo":                          # palazzo romano generico (schema)
        d.rectangle([P(.12, .2), P(.88, .9)], fill=(206, 150, 96, 255), outline=INK, width=lw)
        d.rectangle([P(.1, .16), P(.9, .22)], fill=(160, 110, 70, 255), outline=INK, width=lw)
        for r in range(4):
            for c in range(5):
                d.rectangle([P(.18 + c * .14, .28 + r * .14), P(.26 + c * .14, .38 + r * .14)], fill=(60, 70, 60, 255), outline=INK, width=max(1, lw // 2))
        d.rectangle([P(.43, .76), P(.57, .9)], fill=(90, 60, 40, 255))
    elif name == "cell":                             # cella: finestra con sbarre su muro
        d.rectangle([P(.08, .1), P(.92, .9)], fill=(150, 146, 136, 255), outline=INK, width=lw)
        d.rectangle([P(.34, .22), P(.66, .5)], fill=(150, 190, 220, 255), outline=INK, width=lw)
        for x in (.4, .46, .52, .58): d.line([P(x, .22), P(x, .5)], fill=(50, 50, 56, 255), width=lw * 2)
        d.rectangle([P(.16, .7), P(.52, .78)], fill=(110, 90, 70, 255))
    elif name == "radical":                          # megafono generico (campagna pubblica)
        d.polygon([P(.2, .42), P(.62, .2), P(.62, .8), P(.2, .58)], fill=(200, 180, 60, 255), outline=INK)
        d.rectangle([P(.1, .42), P(.22, .58)], fill=(80, 80, 86, 255), outline=INK, width=lw)
        for j in range(3): d.arc([P(.6 + j * .06, .3 - j * .05), P(.76 + j * .08, .7 + j * .05)], -50, 50, fill=GLD, width=lw * 2)
    elif name == "scale_tilt":                       # bilancia sbilanciata
        d.line([P(.5, .14), P(.5, .86)], fill=GLD, width=lw * 3); d.rectangle([P(.34, .86), P(.66, .9)], fill=GLD)
        d.line([P(.2, .22), P(.8, .38)], fill=GLD, width=lw * 3)
        for (x, y) in ((.2, .22), (.8, .38)):
            d.line([P(x, y), P(x - .1, y + .2)], fill=GLD, width=lw); d.line([P(x, y), P(x + .1, y + .2)], fill=GLD, width=lw)
            d.pieslice([P(x - .13, y + .12), P(x + .13, y + .3)], 0, 180, fill=GLD)
        d.text(P(.2, .56), "?", font=fi.font(fi.OSW, int(S * .14), 700), fill=PAP, anchor="mm")
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c56[k] = m
    return m

_prev_icon_56 = fx.icon
def _icon_56(name, size, color=None):
    if isinstance(name, str):
        m = spic56(name, size)
        if m is not None: return m
    return _prev_icon_56(name, size, color)
fx.icon = _icon_56
pon.icon = _icon_56

def cover_folder56(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 56, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 056", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL CASO\nBRAIBANTI", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1964 · 1968 · 1971 · 1981", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
