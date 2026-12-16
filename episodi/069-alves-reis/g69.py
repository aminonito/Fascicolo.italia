# Elementi grafici del caso 069 (Alves Reis e la crisi delle banconote portoghesi, 1924-1932).
# Tutto disegnato da codice: banconote, documenti, edifici e persone sono SCHEMI stilizzati. Nessuna foto, nessuna banconota reale riprodotta.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "068-treno-postale"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g68 import *
import g68, fx, fi

WPL.update({"Lisbona": (-9.14, 38.72), "Porto": (-8.61, 41.15), "Luanda": (13.23, -8.84), "L'Aia": (4.30, 52.08), "Londra": (-0.13, 51.51),
            "Berlino": (13.40, 52.52), "Cannes": (7.01, 43.55), "Haarlem": (4.64, 52.38), "Parigi": (2.35, 48.86), "Angola": (17.5, -12.3)})

_c69 = {}
INK9 = (24, 22, 20, 255); RED9 = (200, 50, 40, 255); GOLD9 = (214, 176, 80, 255); PAP9 = (236, 226, 200, 255)
NOTE9 = (176, 150, 196, 255); NOTE9D = (120, 96, 146, 255); GRN9 = (70, 140, 90, 255); BLUE9 = (60, 90, 150, 255); GREY9 = (120, 120, 126, 255)

def _note(d, S, P, x0, y0, x1, y1, serial, lw, hl=False):
    d.rounded_rectangle([P(x0, y0), P(x1, y1)], S // 40, fill=NOTE9, outline=INK9, width=lw)
    d.rounded_rectangle([P(x0 + .02, y0 + .03), P(x1 - .02, y1 - .03)], S // 50, outline=NOTE9D, width=lw)
    w = x1 - x0; h = y1 - y0
    # medaglione con una caravella stilizzata (nessun ritratto reale)
    cx, cy = x0 + w * .72, y0 + h * .5; r = h * .3
    d.ellipse([P(cx - r * .8, cy - r), P(cx + r * .8, cy + r)], fill=(214, 200, 226, 255), outline=NOTE9D, width=lw)
    d.polygon([P(cx - r * .5, cy + r * .2), P(cx + r * .5, cy + r * .2), P(cx + r * .35, cy + r * .45), P(cx - r * .35, cy + r * .45)], fill=(110, 80, 50, 255))
    d.line([P(cx, cy - r * .6), P(cx, cy + r * .2)], fill=INK9, width=lw)
    d.polygon([P(cx, cy - r * .55), P(cx + r * .35, cy - r * .1), P(cx, cy + r * .1)], fill=PAP9, outline=INK9)
    d.text(P(x0 + w * .3, y0 + h * .42), "500", font=font(SERIF, int(S * h * .34), 700), fill=INK9, anchor="mm")
    d.text(P(x0 + w * .3, y0 + h * .7), "ESCUDOS", font=font(OSW, int(S * h * .13), 700), fill=INK9, anchor="mm")
    d.rectangle([P(x0 + w * .05, y0 + h * .1), P(x0 + w * .5, y0 + h * .24)], fill=((255, 220, 120, 255) if hl else PAP9), outline=(RED9 if hl else INK9), width=lw)
    d.text(P(x0 + w * .275, y0 + h * .17), serial, font=font(COURR, int(S * h * .11), 700), fill=(RED9 if hl else INK9), anchor="mm")

def spic69(name, size):
    k = (name, size)
    if k in _c69: return _c69[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    if name == "note500":                                  # banconota generica da 500 escudos (schema)
        _note(d, S, P, .05, .28, .95, .72, "1AP 12345", lw)
    elif name == "note500_dup":                           # due banconote con lo stesso numero
        _note(d, S, P, .04, .08, .9, .46, "1AP 12345", lw, hl=True)
        _note(d, S, P, .1, .52, .96, .9, "1AP 12345", lw, hl=True)
        d.text(P(.5, .49), "=", font=font(OSW, int(S * .12), 700), fill=RED9, anchor="mm")
    elif name == "note_stack":                            # mazzette di banconote
        for j in range(5):
            y = .7 - .1 * j
            d.rounded_rectangle([P(.12 + .02 * j, y - .1), P(.88 + .02 * j, y + .08)], S // 50, fill=NOTE9, outline=INK9, width=lw)
            d.rectangle([P(.42 + .02 * j, y - .1), P(.52 + .02 * j, y + .08)], fill=PAP9, outline=INK9)
        d.text(P(.5, .14), "500 × 200.000", font=font(OSW, int(S * .09), 700), fill=INK9, anchor="mm")
    elif name == "press":                                 # macchina da stampa (schema)
        d.rectangle([P(.12, .55), P(.88, .86)], fill=(70, 74, 84, 255), outline=INK9, width=lw)
        for x in (.3, .5, .7):
            d.ellipse([P(x - .1, .3), P(x + .1, .5)], fill=GREY9, outline=INK9, width=lw)
            d.ellipse([P(x - .03, .37), P(x + .03, .43)], fill=INK9)
        d.rectangle([P(.6, .6), P(.95, .72)], fill=NOTE9, outline=INK9)
        d.rectangle([P(.15, .86), P(.25, .95)], fill=INK9); d.rectangle([P(.75, .86), P(.85, .95)], fill=INK9)
    elif name == "diploma":                               # diploma falso (schema)
        d.rectangle([P(.12, .18), P(.88, .82)], fill=PAP9, outline=INK9, width=lw)
        d.text(P(.5, .3), "DIPLOMA", font=font(SERIF, int(S * .1), 700), fill=INK9, anchor="mm")
        for y in (.42, .5, .58): d.line([P(.22, y), P(.78, y)], fill=GREY9, width=lw)
        d.ellipse([P(.6, .62), P(.76, .78)], fill=RED9, outline=INK9)
        d.text(P(.32, .7), "OXFORD?", font=font(OSW, int(S * .06), 700), fill=RED9, anchor="mm")
    elif name in ("contract", "contract_x"):              # contratto con sigilli (schema)
        d.rectangle([P(.16, .08), P(.84, .92)], fill=PAP9, outline=INK9, width=lw)
        d.text(P(.5, .17), "CONTRATTO", font=font(SERIF, int(S * .08), 700), fill=INK9, anchor="mm")
        d.line([P(.5, .25), P(.5, .7)], fill=GREY9, width=lw)
        for y in range(8):
            d.line([P(.22, .28 + .05 * y), P(.45, .28 + .05 * y)], fill=GREY9, width=lw); d.line([P(.55, .28 + .05 * y), P(.78, .28 + .05 * y)], fill=GREY9, width=lw)
        for j, x in enumerate((.3, .5, .7)):
            d.ellipse([P(x - .07, .74), P(x + .07, .88)], fill=[RED9, BLUE9, GOLD9][j], outline=INK9, width=lw)
        if name == "contract_x":
            d.line([P(.18, .12), P(.82, .9)], fill=RED9, width=lw * 4); d.line([P(.82, .12), P(.18, .9)], fill=RED9, width=lw * 4)
    elif name == "palace":                                # palazzo di Lisbona (schema)
        d.rectangle([P(.1, .4), P(.9, .88)], fill=(230, 214, 186, 255), outline=INK9, width=lw)
        d.polygon([P(.06, .4), P(.5, .16), P(.94, .4)], fill=(170, 80, 60, 255), outline=INK9)
        for r in range(2):
            for c in range(5):
                x = .17 + .15 * c; y = .48 + .18 * r
                d.rectangle([P(x, y), P(x + .08, y + .11)], fill=(120, 150, 170, 255), outline=INK9)
        d.rectangle([P(.45, .74), P(.55, .88)], fill=(110, 70, 40, 255), outline=INK9)
    elif name == "bank69":                                # banca con colonne e scritta generica
        d.polygon([P(.08, .34), P(.5, .1), P(.92, .34)], fill=(200, 196, 186, 255), outline=INK9)
        d.rectangle([P(.1, .34), P(.9, .42)], fill=(214, 210, 200, 255), outline=INK9)
        d.text(P(.5, .38), "BANCO", font=font(OSW, int(S * .06), 700), fill=INK9, anchor="mm")
        for x in (.18, .34, .5, .66, .82): d.rectangle([P(x - .04, .42), P(x + .04, .82)], fill=(226, 222, 212, 255), outline=INK9)
        d.rectangle([P(.06, .82), P(.94, .9)], fill=(190, 186, 176, 255), outline=INK9)
    elif name == "bank69_new":                            # banca nuova dei truffatori
        d.rectangle([P(.14, .3), P(.86, .88)], fill=(220, 200, 160, 255), outline=INK9, width=lw)
        d.rectangle([P(.14, .2), P(.86, .32)], fill=GRN9, outline=INK9)
        d.text(P(.5, .26), "NUOVA BANCA · 1925", font=font(OSW, int(S * .055), 700), fill=PAP9, anchor="mm")
        for x in (.22, .42, .62): d.rectangle([P(x, .42), P(x + .14, .6)], fill=(140, 170, 190, 255), outline=INK9)
        d.rectangle([P(.44, .68), P(.56, .88)], fill=(110, 70, 40, 255), outline=INK9)
    elif name == "caravel":                               # caravella stilizzata
        d.polygon([P(.12, .62), P(.88, .62), P(.76, .8), P(.24, .8)], fill=(120, 80, 50, 255), outline=INK9)
        d.line([P(.5, .16), P(.5, .62)], fill=INK9, width=lw * 2); d.line([P(.3, .3), P(.3, .62)], fill=INK9, width=lw)
        d.polygon([P(.5, .18), P(.74, .38), P(.5, .56)], fill=PAP9, outline=INK9)
        d.polygon([P(.3, .3), P(.44, .45), P(.3, .58)], fill=PAP9, outline=INK9)
        d.line([P(.05, .86), P(.95, .86)], fill=BLUE9, width=lw * 2)
    elif name == "suitcase":                              # valigia diplomatica
        d.rounded_rectangle([P(.14, .32), P(.86, .82)], S // 30, fill=(110, 76, 50, 255), outline=INK9, width=lw)
        d.rectangle([P(.4, .22), P(.6, .32)], outline=INK9, width=lw * 2)
        d.rectangle([P(.3, .5), P(.7, .62)], fill=PAP9, outline=INK9)
        d.text(P(.5, .56), "DIPLOMATICA", font=font(OSW, int(S * .05), 700), fill=INK9, anchor="mm")
    elif name == "inflation":                             # grafico del contante che sale
        d.line([P(.12, .86), P(.9, .86)], fill=INK9, width=lw); d.line([P(.12, .86), P(.12, .12)], fill=INK9, width=lw)
        pts = [(.14, .74), (.3, .7), (.46, .64), (.6, .5), (.74, .36), (.88, .2)]
        d.line([P(*q) for q in pts], fill=RED9, width=lw * 3)
        d.text(P(.5, .94), "CONTANTE IN CIRCOLAZIONE · SCHEMA", font=font(OSW, int(S * .045), 700), fill=INK9, anchor="mm")
    elif name == "lords":                                 # aula con toghe (schema)
        d.rectangle([P(.08, .2), P(.92, .86)], fill=(120, 40, 40, 255), outline=INK9, width=lw)
        for j in range(5):
            x = .18 + .16 * j
            d.ellipse([P(x - .05, .36), P(x + .05, .46)], fill=(214, 180, 140, 255), outline=INK9)
            d.rectangle([P(x - .06, .46), P(x + .06, .72)], fill=(30, 30, 34, 255))
        d.rectangle([P(.08, .72), P(.92, .86)], fill=(90, 60, 40, 255))
    elif name == "cheque":                                # assegno
        d.rectangle([P(.06, .32), P(.94, .7)], fill=(210, 230, 214, 255), outline=INK9, width=lw)
        d.text(P(.12, .42), "ASSEGNO", font=font(OSW, int(S * .06), 700), fill=INK9, anchor="lm")
        d.line([P(.12, .55), P(.7, .55)], fill=GREY9, width=lw); d.line([P(.55, .64), P(.88, .64)], fill=GREY9, width=lw)
        d.rectangle([P(.72, .4), P(.9, .5)], fill=PAP9, outline=INK9)
    elif name == "prison69":                              # cella con calendario
        d.rectangle([P(.12, .14), P(.88, .86)], fill=(90, 90, 96, 255), outline=INK9, width=lw)
        for x in range(6): d.line([P(.2 + .12 * x, .14), P(.2 + .12 * x, .86)], fill=(40, 40, 44, 255), width=lw * 2)
        d.rectangle([P(.3, .3), P(.7, .6)], fill=PAP9, outline=INK9)
        d.text(P(.5, .45), "54 GIORNI", font=font(OSW, int(S * .07), 700), fill=RED9, anchor="mm")
    elif name == "magnote":                               # lente su un numero di serie
        _note(d, S, P, .04, .3, .8, .7, "1AP 12345", lw, hl=True)
        d.ellipse([P(.42, .1), P(.82, .5)], outline=INK9, width=lw * 3)
        d.line([P(.78, .46), P(.96, .66)], fill=INK9, width=lw * 5)
    else:
        return None
    out = im.resize((size, size), Image.LANCZOS)
    _c69[k] = out
    return out

_prev_icon_69 = fx.icon
def _icon_69(name, size, color=None):
    if isinstance(name, str):
        m = spic69(name, size)
        if m is not None: return m
    return _prev_icon_69(name, size, color)
fx.icon = _icon_69
g68.fx.icon = _icon_69
try:
    import pon; pon.icon = _icon_69
except Exception:
    pass

def cover_folder69(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 69, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 069", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "200.000 BANCONOTE\nVERE MA FALSE", font=font(SERIF, int(w * 0.07), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "LISBONA · LONDRA · 1924-1925", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
