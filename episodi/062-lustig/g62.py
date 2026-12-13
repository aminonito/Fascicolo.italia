# Elementi grafici del caso 062 (Victor Lustig, la Torre Eiffel venduta, 1925 - 1947).
# Tutto disegnato da codice: persone, luoghi, documenti e oggetti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun ritratto.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "061-dreyfus"))
from g61 import *
import g61, fx, fi

WPL.update({"Parigi": (2.35, 48.86), "Vienna": (16.37, 48.21), "Hostinné": (15.72, 50.54), "Dresda": (13.74, 51.05), "Le Havre": (0.11, 49.49),
            "New York": (-74.00, 40.71), "Chicago": (-87.63, 41.88), "Pittsburgh": (-79.99, 40.44), "Springfield (Missouri)": (-93.29, 37.21),
            "San Francisco": (-122.42, 37.77), "Alcatraz": (-122.42, 37.83), "Nebraska": (-99.9, 41.5), "Texas": (-99.0, 31.5), "Londra": (-0.13, 51.51)})

_c62 = {}
MAH = (112, 52, 34, 255); MAH_D = (78, 34, 22, 255); BRASS = (214, 170, 72, 255); IRON = (96, 88, 82, 255); IRON_L = (140, 130, 120, 255)
NOTE = (150, 178, 130, 255); NOTE_D = (70, 104, 70, 255)

def _note(d, P, x0, y0, x1, y1, lw, txt="100"):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=NOTE, outline=NOTE_D, width=lw)
    d.rectangle([P(x0 + .02, y0 + .02), P(x1 - .02, y1 - .02)], outline=NOTE_D, width=max(1, lw // 2))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = (y1 - y0) * .3
    d.ellipse([P(cx - r * .8, cy - r), P(cx + r * .8, cy + r)], outline=NOTE_D, width=lw)
    S = P(1, 1)[0]
    d.text(P(x0 + .05, y0 + .05), txt, font=font(OSW, int(S * (y1 - y0) * .28), 700), fill=NOTE_D, anchor="la")

def spic62(name, size):
    k = (name, size)
    if k in _c62: return _c62[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 70)
    if name in ("moneybox", "moneybox_out"):          # la "scatola per fare soldi": cassetta di legno con fessure e manopole (schema)
        d.polygon([P(.12, .4), P(.3, .26), P(.9, .26), P(.72, .4)], fill=(140, 70, 46, 255), outline=INK)
        d.rectangle([P(.12, .4), P(.72, .82)], fill=MAH, outline=INK, width=lw)
        d.polygon([P(.72, .4), P(.9, .26), P(.9, .68), P(.72, .82)], fill=MAH_D, outline=INK)
        for x in (.22, .42): d.rectangle([P(x, .48), P(x + .14, .51)], fill=(20, 14, 10, 255))
        for x in (.3, .5, .62): d.ellipse([P(x - .04, .62), P(x + .04, .7)], fill=BRASS, outline=INK, width=lw)
        d.line([P(.3, .66), P(.33, .63)], fill=INK, width=lw); d.line([P(.5, .66), P(.47, .63)], fill=INK, width=lw)
        d.line([P(.8, .42), P(.86, .3)], fill=BRASS, width=lw * 2); d.ellipse([P(.84, .26), P(.89, .31)], fill=RED_)
        if name == "moneybox_out":
            _note(d, P, .2, .1, .5, .24, lw); _note(d, P, .4, .02, .7, .16, lw)
    elif name == "banknote":                          # banconota generica (schema, nessuna riproduzione)
        _note(d, P, .1, .3, .9, .7, lw)
        d.text(P(.5, .82), "SCHEMA", font=font(OSW, int(S * .07), 700), fill=GREY + (255,), anchor="mm")
    elif name == "banknotes2":                        # vera e falsa a confronto
        _note(d, P, .06, .32, .48, .62, lw); _note(d, P, .52, .32, .94, .62, lw)
        d.text(P(.27, .74), "VERA", font=font(OSW, int(S * .08), 700), fill=(220, 220, 220, 255), anchor="mm")
        d.text(P(.73, .74), "FALSA", font=font(OSW, int(S * .08), 700), fill=RED_, anchor="mm")
    elif name == "scrap":                             # mucchio di travi di ferro (rottame)
        for j, (a0, b0, a1, b1) in enumerate([(.1, .8, .9, .7), (.15, .62, .85, .78), (.2, .5, .8, .82), (.3, .44, .7, .84), (.12, .74, .6, .56)]):
            d.line([P(a0, b0), P(a1, b1)], fill=IRON if j % 2 else IRON_L, width=lw * 4)
            d.line([P(a0, b0), P(a1, b1)], fill=INK, width=max(1, lw // 2))
        d.rectangle([P(.06, .84), P(.94, .9)], fill=(70, 60, 50, 255))
    elif name == "locker":                            # armadietto a cassetta della metropolitana con chiave
        for j in range(3):
            for r in range(2):
                x0 = .14 + .24 * j; y0 = .18 + .34 * r
                d.rectangle([P(x0, y0), P(x0 + .22, y0 + .32)], fill=(150, 156, 160, 255) if (j, r) != (1, 1) else (190, 160, 80, 255), outline=INK, width=lw)
                d.rectangle([P(x0 + .15, y0 + .12), P(x0 + .19, y0 + .18)], fill=INK)
                for k_ in range(3): d.line([P(x0 + .03, y0 + .04 + .03 * k_), P(x0 + .12, y0 + .04 + .03 * k_)], fill=(90, 96, 100, 255), width=max(1, lw // 2))
        d.text(P(.5, .93), "N. 2", font=font(OSW, int(S * .07), 700), fill=GLD, anchor="mm")
    elif name == "cards":                             # carte da gioco (dorso generico)
        for j, a_ in enumerate((-18, 0, 18)):
            c = Image.new("RGBA", (S // 3, S // 2), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
            dc.rounded_rectangle([2, 2, S // 3 - 3, S // 2 - 3], radius=S // 40, fill=(245, 240, 230, 255), outline=INK, width=lw)
            dc.rectangle([S // 30, S // 30, S // 3 - S // 30, S // 2 - S // 30], outline=RED_, width=lw)
            dc.text((S // 6, S // 4), "♠♥♦♣"[j], font=font(SERIF, S // 8), fill=(RED_ if j == 1 else INK), anchor="mm")
            c = c.rotate(-a_, expand=True, resample=Image.BICUBIC)
            im.alpha_composite(c, (int(S * (.5 + j * .12 - .12) - c.width / 2), int(S * .5 - c.height / 2)))
    elif name == "tablet10":                          # le "dieci regole" su un foglio (schema)
        d.rectangle([P(.2, .1), P(.8, .9)], fill=PAPER, outline=INK, width=lw)
        f_ = font(OSW, int(S * .045), 700)
        for j in range(10):
            y = .16 + .072 * j
            d.text(P(.25, y), f"{j + 1}.", font=f_, fill=RED_, anchor="lm")
            d.line([P(.33, y), P(.33 + .4 * (0.6 + 0.4 * ((j * 7) % 5) / 4), y)], fill=(70, 60, 90, 255), width=lw)
    elif name == "sheetrope":                         # corda di lenzuola annodate da una finestra
        d.rectangle([P(.18, .06), P(.6, .4)], fill=(90, 84, 76, 255), outline=INK, width=lw)
        d.rectangle([P(.24, .1), P(.54, .36)], fill=(30, 34, 44, 255))
        for x in (.32, .4, .48): d.line([P(x, .1), P(x, .36)], fill=(160, 160, 166, 255), width=lw)
        pts = [(.42, .36), (.46, .5), (.4, .62), (.46, .76), (.42, .94)]
        for p, q in zip(pts, pts[1:]): d.line([P(*p), P(*q)], fill=(236, 232, 222, 255), width=lw * 5)
        for p in pts[1:-1]: d.ellipse([P(p[0] - .03, p[1] - .02), P(p[0] + .03, p[1] + .02)], fill=(210, 204, 190, 255), outline=INK)
    elif name == "bribe":                             # busta passata sotto il tavolo
        d.rectangle([P(.08, .5), P(.92, .56)], fill=WOOD, outline=INK, width=lw)
        d.rectangle([P(.38, .62), P(.68, .8)], fill=(222, 206, 160, 255), outline=INK, width=lw)
        d.line([P(.38, .62), P(.53, .72), P(.68, .62)], fill=INK, width=lw)
        _note(d, P, .44, .58, .62, .66, max(1, lw // 2), "")
    elif name in ("tower62", "eiffel"):                # torre a traliccio stilizzata (schema)
        BR = (150, 92, 60, 255); BRD = (96, 58, 38, 255)
        def lerp(a, b, t): return a + (b - a) * t
        # profilo: x esterno in funzione di y
        def xo(y):
            if y > .62: return lerp(.12, .3, (1 - y) / .38)
            return lerp(.3, .47, (.62 - y) / .52)
        ys = [.98, .9, .82, .74, .62, .52, .42, .32, .22, .12]
        for side in (-1, 1):
            pts = [(.5 + side * (.5 - xo(y)), y) for y in [.98, .62, .1]]
            d.line([P(*pts[0]), P(*pts[1]), P(*pts[2])], fill=BRD, width=lw * 3)
            inner = [(.5 + side * (.5 - xo(y)) * .6, y) for y in [.98, .62]]
            d.line([P(*inner[0]), P(*inner[1])], fill=BRD, width=lw * 2)
        for a_, b_ in zip(ys, ys[1:]):
            for side in (-1, 1):
                x1 = .5 + side * (.5 - xo(a_)); x2 = .5 + side * (.5 - xo(b_))
                d.line([P(x1, a_), P(.5 + side * (.5 - xo(b_)) * .55, b_)], fill=BR, width=lw)
                d.line([P(.5 + side * (.5 - xo(a_)) * .55, a_), P(x2, b_)], fill=BR, width=lw)
        d.arc([P(.26, .78), P(.74, 1.18)], 180, 360, fill=BRD, width=lw * 2)
        for y, w_ in ((.62, .44), (.4, .2)):
            d.rectangle([P(.5 - w_ / 2, y - .025), P(.5 + w_ / 2, y + .01)], fill=BRD, outline=INK)
        d.rectangle([P(.45, .08), P(.55, .12)], fill=BRD, outline=INK)
        d.line([P(.5, .08), P(.5, .0)], fill=INK, width=lw)
        if name == "eiffel": pass
    elif name == "eiffel_x":                          # la torre con il cartello "IN VENDITA?"
        im.alpha_composite(spic62("tower62", S))
        d.rectangle([P(.52, .5), P(.96, .66)], fill=(240, 220, 120, 255), outline=INK, width=lw)
        d.text(P(.74, .58), "IN VENDITA?", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
    else:
        _c62[k] = None; return None
    out = im.resize((size, size), Image.LANCZOS)
    _c62[k] = out
    return out

_prev_icon_62 = fx.icon
def _icon_62(name, size, color=None):
    if isinstance(name, str):
        m = spic62(name, size)
        if m is not None: return m
    return _prev_icon_62(name, size, color)
fx.icon = _icon_62

def cover_folder62(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 62, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 062", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA TORRE\nEIFFEL VENDUTA", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1925 · 1935 · 1936 · 1947", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
