# Elementi grafici del caso 048 (la Coppa Rimet: 1930 – Roma in guerra – Londra 1966 – Rio 1983).
# Tutto disegnato da codice: la coppa, le persone, il cane e i luoghi sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "047-axum"))
from g47 import *
import g47, fx

WPL.update({"Roma": (12.50, 41.90), "Londra": (-0.13, 51.51), "Rio de Janeiro": (-43.20, -22.90), "Montevideo": (-56.16, -34.90),
            "Genova": (8.93, 44.41), "Parigi": (2.35, 48.86), "Città del Messico": (-99.13, 19.43), "Zurigo": (8.54, 47.37),
            "Stoccolma": (18.07, 59.33), "Santiago": (-70.67, -33.45), "Milano": (9.19, 45.46), "Buenos Aires": (-58.38, -34.60), "Cremona": (10.02, 45.13), "Manchester": (-2.24, 53.48)})

GLD = (218, 176, 70, 255); GLDD = (150, 112, 40, 255); GLDL = (246, 214, 120, 255)
LAP = (38, 70, 150, 255); LAPD = (22, 40, 96, 255)
_c48 = {}

def _rimet(d, P, cx, by, h, lw, col=GLD, dcol=GLDD, lcol=GLDL, base=LAP, based=LAPD):
    """coppa stilizzata: base squadrata blu, figura alata che regge una coppa sopra la testa (schema, non l'oggetto reale)"""
    s = h
    d.polygon([P(cx - .17 * s, by), P(cx + .17 * s, by), P(cx + .13 * s, by - .2 * s), P(cx - .13 * s, by - .2 * s)], fill=base, outline=based)
    d.rectangle([P(cx - .14 * s, by - .23 * s), P(cx + .14 * s, by - .2 * s)], fill=col)
    # corpo (veste) affusolato
    d.polygon([P(cx - .1 * s, by - .23 * s), P(cx + .1 * s, by - .23 * s), P(cx + .05 * s, by - .62 * s), P(cx - .05 * s, by - .62 * s)], fill=col, outline=dcol)
    for q in (-.04, 0, .04):
        d.line([P(cx + q * s, by - .25 * s), P(cx + q * .6 * s, by - .6 * s)], fill=dcol, width=max(1, lw // 2))
    # ali
    d.polygon([P(cx - .04 * s, by - .6 * s), P(cx - .24 * s, by - .86 * s), P(cx - .2 * s, by - .62 * s), P(cx - .08 * s, by - .45 * s)], fill=lcol, outline=dcol)
    d.polygon([P(cx + .04 * s, by - .6 * s), P(cx + .24 * s, by - .86 * s), P(cx + .2 * s, by - .62 * s), P(cx + .08 * s, by - .45 * s)], fill=lcol, outline=dcol)
    # testa e braccia
    d.ellipse([P(cx - .035 * s, by - .7 * s), P(cx + .035 * s, by - .63 * s)], fill=col, outline=dcol)
    d.line([P(cx - .04 * s, by - .6 * s), P(cx - .07 * s, by - .78 * s)], fill=col, width=lw)
    d.line([P(cx + .04 * s, by - .6 * s), P(cx + .07 * s, by - .78 * s)], fill=col, width=lw)
    # coppa sopra la testa
    d.polygon([P(cx - .13 * s, by - .92 * s), P(cx + .13 * s, by - .92 * s), P(cx + .07 * s, by - .78 * s), P(cx - .07 * s, by - .78 * s)], fill=col, outline=dcol)
    d.ellipse([P(cx - .13 * s, by - .95 * s), P(cx + .13 * s, by - .89 * s)], fill=lcol, outline=dcol)

def spic48(name, size):
    k = (name, size)
    if k in _c48: return _c48[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    if name == "zz":
        pass
    elif name == "tick":                  # spunta verde
        d.ellipse([P(.12, .12), P(.88, .88)], fill=(46, 120, 70, 255))
        d.line([P(.3, .52), P(.45, .67), P(.72, .36)], fill=WHITE + (255,), width=lw * 3, joint="curve")
    elif name == "collar":                # collare di cane (schema)
        d.ellipse([P(.2, .25), P(.8, .75)], outline=(170, 40, 40, 255), width=lw * 4)
        d.ellipse([P(.44, .7), P(.56, .82)], fill=GOLD + (255,))
        d.rectangle([P(.46, .2), P(.54, .3)], fill=(140, 140, 146, 255))
    elif name == "barge":                 # chiatta su un fiume (schema)
        d.rectangle([P(0, .68), P(1, 1)], fill=(40, 70, 110, 255))
        d.polygon([P(.08, .52), P(.92, .52), P(.84, .7), P(.16, .7)], fill=(70, 60, 50, 255))
        d.rectangle([P(.2, .4), P(.5, .52)], fill=(150, 120, 80, 255)); d.rectangle([P(.55, .44), P(.8, .52)], fill=(150, 120, 80, 255))
        for q in range(3): d.arc([P(.1 + q * .3, .76), P(.3 + q * .3, .84)], 200, 340, fill=(120, 160, 210, 255), width=lw)
    elif name == "shield48":              # scudo generico senza scritte
        d.polygon([P(.2, .15), P(.8, .15), P(.8, .5), P(.5, .88), P(.2, .5)], fill=(30, 50, 100, 255), outline=(200, 170, 60, 255))
        d.line([P(.2, .15), P(.8, .15), P(.8, .5), P(.5, .88), P(.2, .5), P(.2, .15)], fill=(200, 170, 60, 255), width=lw)
        d.ellipse([P(.42, .35), P(.58, .51)], fill=(200, 170, 60, 255))
    elif name == "woodbar":               # sbarra di legno a terra
        d.rectangle([P(.05, .8), P(.95, .86)], fill=(90, 80, 70, 255))
        d.polygon([P(.12, .72), P(.88, .66), P(.9, .74), P(.14, .8)], fill=(150, 104, 60, 255), outline=(90, 60, 34, 255))
        for x in (.3, .7): d.ellipse([P(x, .7), P(x + .03, .73)], fill=(180, 180, 186, 255))
    elif name == "vanplain":              # furgone grigio senza scritte
        d.rectangle([P(.08, .35), P(.66, .75)], fill=(96, 104, 112, 255), outline=(60, 66, 72, 255), width=lw)
        d.polygon([P(.66, .45), P(.82, .45), P(.92, .6), P(.92, .75), P(.66, .75)], fill=(110, 118, 126, 255), outline=(60, 66, 72, 255))
        d.polygon([P(.7, .49), P(.8, .49), P(.87, .6), P(.7, .6)], fill=(170, 200, 220, 255))
        for x in (.22, .78): d.ellipse([P(x - .07, .68), P(x + .07, .82)], fill=(30, 30, 32, 255))
    elif name == "rimet":
        _rimet(d, P, .5, .96, .92, lw)
    elif name == "rimet_grey":            # la copia (metallo, schema)
        _rimet(d, P, .5, .96, .92, lw, col=(170, 172, 176, 255), dcol=(100, 102, 108, 255), lcol=(205, 207, 210, 255), base=(90, 92, 98, 255), based=(60, 62, 66, 255))
    elif name == "rimet_case":            # teca di vetro con la coppa
        d.rectangle([P(.12, .82), P(.88, .97)], fill=(92, 66, 44, 255))
        _rimet(d, P, .5, .82, .66, lw)
        d.rectangle([P(.15, .08), P(.85, .82)], outline=(200, 225, 240, 255), width=lw)
        d.line([P(.22, .16), P(.32, .3)], fill=(220, 240, 250, 180), width=lw); d.line([P(.28, .14), P(.4, .3)], fill=(220, 240, 250, 140), width=lw)
    elif name == "rimet_case_empty":      # teca forzata e vuota
        d.rectangle([P(.12, .82), P(.88, .97)], fill=(92, 66, 44, 255))
        d.rectangle([P(.15, .08), P(.85, .82)], outline=(200, 225, 240, 255), width=lw)
        d.line([P(.85, .08), P(.97, .2)], fill=(200, 225, 240, 255), width=lw); d.line([P(.85, .82), P(.97, .7)], fill=(200, 225, 240, 255), width=lw)
        d.line([P(.97, .2), P(.97, .7)], fill=(200, 225, 240, 255), width=lw)
        d.rectangle([P(.4, .76), P(.6, .82)], fill=(60, 44, 30, 255))
        d.text(P(.5, .5), "?", font=font(OSW, int(S * .3), 700), fill=RED + (255,), anchor="mm")
    elif name == "rimet_top":             # il pezzo superiore staccabile (schema)
        d.polygon([P(.2, .35), P(.8, .35), P(.62, .7), P(.38, .7)], fill=GLD, outline=GLDD)
        d.ellipse([P(.2, .28), P(.8, .42)], fill=GLDL, outline=GLDD, width=lw)
        d.rectangle([P(.15, .8), P(.85, .9)], fill=(120, 90, 60, 255))
    elif name == "shoebox":               # scatola da scarpe chiusa
        d.polygon([P(.1, .45), P(.9, .45), P(.9, .85), P(.1, .85)], fill=(196, 150, 96, 255), outline=(120, 84, 50, 255))
        d.rectangle([P(.06, .36), P(.94, .48)], fill=(214, 170, 112, 255), outline=(120, 84, 50, 255), width=lw)
        d.polygon([P(.3, .74), P(.36, .6), P(.48, .6), P(.52, .68), P(.7, .7), P(.72, .76), P(.3, .76)], fill=(120, 84, 50, 255))
    elif name == "shoebox_open":          # scatola aperta con la coppa dentro
        d.polygon([P(.1, .55), P(.9, .55), P(.9, .9), P(.1, .9)], fill=(196, 150, 96, 255), outline=(120, 84, 50, 255))
        _rimet(d, P, .5, .78, .62, lw)
        d.polygon([P(.1, .55), P(.9, .55), P(.9, .9), P(.1, .9)], outline=(120, 84, 50, 255))
        d.rectangle([P(.1, .7), P(.9, .9)], fill=(196, 150, 96, 255), outline=(120, 84, 50, 255), width=lw)
        d.polygon([P(.9, .55), P(.98, .25), P(.98, .4), P(.94, .6)], fill=(214, 170, 112, 255))
    elif name == "bedbox":                # letto con la scatola sotto
        d.rectangle([P(.06, .3), P(.12, .88)], fill=(110, 76, 50, 255)); d.rectangle([P(.88, .5), P(.94, .88)], fill=(110, 76, 50, 255))
        d.rectangle([P(.12, .5), P(.88, .6)], fill=(150, 130, 112, 255)); d.rectangle([P(.15, .42), P(.3, .5)], fill=(230, 226, 214, 255))
        d.rectangle([P(.12, .6), P(.88, .64)], fill=(110, 76, 50, 255))
        d.rectangle([P(.5, .74), P(.78, .88)], fill=(196, 150, 96, 255), outline=(120, 84, 50, 255), width=lw)
        d.rectangle([P(.48, .71), P(.8, .76)], fill=(214, 170, 112, 255))
        d.line([P(.82, .72), P(.88, .66)], fill=GLDL, width=lw); d.line([P(.84, .78), P(.92, .78)], fill=GLDL, width=lw)
    elif name == "dog":                   # cane bianco e nero (schema)
        BK = (40, 38, 38, 255); WH_ = (236, 232, 222, 255)
        d.ellipse([P(.25, .42), P(.75, .7)], fill=BK)
        d.ellipse([P(.35, .52), P(.62, .7)], fill=WH_)
        for x in (.3, .42, .6, .7):
            d.rectangle([P(x, .62), P(x + .05, .88)], fill=BK); d.rectangle([P(x, .84), P(x + .05, .88)], fill=WH_)
        d.ellipse([P(.66, .26), P(.9, .48)], fill=BK); d.polygon([P(.82, .38), P(.97, .42), P(.84, .48)], fill=WH_)
        d.ellipse([P(.94, .4), P(.98, .44)], fill=BK)
        d.polygon([P(.68, .3), P(.7, .18), P(.76, .28)], fill=BK); d.ellipse([P(.78, .32), P(.81, .35)], fill=WH_)
        d.line([P(.26, .5), P(.1, .36)], fill=BK, width=lw * 2)
    elif name == "hedge":                 # siepe con il pacco nel giornale
        for j, x in enumerate((.12, .3, .5, .7, .88)):
            d.ellipse([P(x - .16, .22 + .04 * (j % 2)), P(x + .16, .6)], fill=(50, 104 + 10 * (j % 2), 56, 255))
        d.rectangle([P(0, .55), P(1, .62)], fill=(44, 90, 50, 255))
        d.rectangle([P(0, .78), P(1, .84)], fill=(110, 106, 100, 255))
        d.polygon([P(.35, .62), P(.62, .6), P(.66, .8), P(.38, .82)], fill=(226, 220, 200, 255), outline=(120, 116, 104, 255))
        for q in range(4): d.line([P(.4, .66 + q * .035), P(.6, .65 + q * .035)], fill=(120, 116, 104, 255), width=max(1, lw // 2))
        d.line([P(.5, .6), P(.52, .81)], fill=(150, 110, 60, 255), width=lw)
    elif name == "stamps":                # foglio di francobolli generici
        d.rectangle([P(.1, .14), P(.9, .86)], fill=(236, 230, 214, 255), outline=(150, 140, 120, 255), width=lw)
        cols = [(190, 60, 50, 255), (50, 90, 160, 255), (60, 130, 80, 255), (200, 150, 40, 255)]
        for r in range(3):
            for c in range(3):
                x0, y0 = .16 + c * .25, .2 + r * .22
                d.rectangle([P(x0, y0), P(x0 + .2, y0 + .17)], fill=cols[(r + c) % 4])
                d.rectangle([P(x0 + .03, y0 + .03), P(x0 + .17, y0 + .14)], fill=(240, 236, 224, 255))
                d.ellipse([P(x0 + .07, y0 + .05), P(x0 + .13, y0 + .11)], fill=cols[(r + c + 1) % 4])
    elif name == "hall":                  # sala a cupola (schema)
        d.rectangle([P(.1, .45), P(.9, .9)], fill=(178, 170, 158, 255), outline=(110, 104, 96, 255), width=lw)
        d.pieslice([P(.28, .2), P(.72, .62)], 180, 360, fill=(110, 120, 116, 255), outline=(80, 86, 84, 255), width=lw)
        d.rectangle([P(.46, .12), P(.54, .22)], fill=(110, 120, 116, 255))
        for c in range(6): d.rectangle([P(.15 + c * .12, .55), P(.22 + c * .12, .7)], fill=(80, 76, 70, 255))
        d.rectangle([P(.42, .74), P(.58, .9)], fill=(70, 50, 36, 255))
    elif name == "tower":                 # palazzo di uffici (schema)
        d.rectangle([P(.28, .08), P(.72, .94)], fill=(150, 156, 166, 255), outline=(90, 96, 106, 255), width=lw)
        for r in range(11):
            for c in range(4):
                d.rectangle([P(.32 + c * .1, .12 + r * .07), P(.38 + c * .1, .17 + r * .07)], fill=((240, 210, 120, 255) if (r, c) == (1, 2) else (60, 70, 86, 255)))
        d.text(P(.8, .19), "9°", font=font(OSW, int(S * .07), 700), fill=GOLD + (255,), anchor="lm")
    elif name == "crucible":              # crogiolo con oro fuso (schema)
        d.polygon([P(.25, .35), P(.75, .35), P(.68, .75), P(.32, .75)], fill=(80, 80, 84, 255), outline=(50, 50, 54, 255))
        d.ellipse([P(.27, .3), P(.73, .42)], fill=(250, 170, 40, 255))
        for x in (.32, .45, .58):
            d.polygon([P(x, .92), P(x + .05, .78), P(x + .1, .92)], fill=(230, 90, 30, 255))
        d.text(P(.5, .2), "?", font=font(OSW, int(S * .16), 700), fill=RED + (255,), anchor="mm")
    elif name == "ransom":                # lettera di riscatto (schema)
        d.rectangle([P(.18, .1), P(.82, .9)], fill=(236, 230, 214, 255), outline=(140, 130, 110, 255), width=lw)
        for q in range(7): d.line([P(.26, .22 + q * .08), P(.74, .22 + q * .08)], fill=(90, 84, 76, 255), width=max(1, lw // 2))
        d.text(P(.5, .8), "£", font=font(OSW, int(S * .16), 700), fill=RED + (255,), anchor="mm")
    elif name == "pounds":                # mazzette di sterline generiche
        for j in range(3):
            y = .62 - j * .12
            d.rectangle([P(.2, y), P(.8, y + .14)], fill=(150, 120, 170, 255), outline=(90, 70, 110, 255), width=lw)
            d.rectangle([P(.46, y), P(.54, y + .14)], fill=(236, 230, 214, 255))
        d.text(P(.5, .2), "£", font=font(OSW, int(S * .2), 700), fill=GOLD + (255,), anchor="mm")
    elif name == "fakecase":              # valigetta con soldi veri solo sopra (schema)
        d.rectangle([P(.12, .35), P(.88, .85)], fill=(110, 76, 50, 255), outline=(70, 50, 34, 255), width=lw)
        d.rectangle([P(.18, .41), P(.82, .5)], fill=(150, 120, 170, 255))
        d.rectangle([P(.18, .52), P(.82, .79)], fill=(236, 230, 214, 255))
        for q in range(5): d.line([P(.22, .56 + q * .045), P(.78, .56 + q * .045)], fill=(190, 184, 170, 255), width=max(1, lw // 2))
        d.rectangle([P(.4, .27), P(.6, .35)], outline=(70, 50, 34, 255), width=lw)
    elif name == "crowbar":               # piede di porco (schema)
        d.line([P(.2, .85), P(.72, .2)], fill=(120, 124, 132, 255), width=lw * 3)
        d.arc([P(.66, .1), P(.86, .3)], 200, 30, fill=(120, 124, 132, 255), width=lw * 3)
        d.line([P(.2, .85), P(.12, .8)], fill=(120, 124, 132, 255), width=lw * 3)
    elif name == "gate":                  # cancello di un parco (schema)
        d.rectangle([P(.08, .2), P(.18, .9)], fill=(90, 90, 96, 255)); d.rectangle([P(.82, .2), P(.92, .9)], fill=(90, 90, 96, 255))
        for q in range(9): d.line([P(.22 + q * .07, .3), P(.22 + q * .07, .9)], fill=(50, 50, 56, 255), width=lw)
        d.line([P(.18, .4), P(.82, .4)], fill=(50, 50, 56, 255), width=lw); d.line([P(.18, .8), P(.82, .8)], fill=(50, 50, 56, 255), width=lw)
        for x in (.2, .8): d.ellipse([P(x - .06, .2), P(x + .06, .32)], fill=(60, 110, 60, 255))
    elif name == "rule3":                 # tre stelle = tre vittorie
        for j in range(3):
            x = .2 + j * .3; cx, cy, r = x, .45, .12
            pts = [P(cx + r * math.cos(math.radians(-90 + 36 * q)) * (1 if q % 2 == 0 else .45), cy + r * math.sin(math.radians(-90 + 36 * q)) * (1 if q % 2 == 0 else .45)) for q in range(10)]
            d.polygon(pts, fill=GOLD + (255,))
        d.text(P(.5, .78), "3 = PER SEMPRE", font=font(OSW, int(S * .09), 700), fill=WHITE + (255,), anchor="mm")
    elif name == "lapis":                 # la base di pietra blu (schema)
        d.polygon([P(.2, .8), P(.8, .8), P(.72, .45), P(.28, .45)], fill=LAP, outline=LAPD)
        d.rectangle([P(.3, .4), P(.7, .45)], fill=GLD)
        for q in range(4): d.ellipse([P(.32 + q * .1, .55 + (q % 2) * .1), P(.35 + q * .1, .58 + (q % 2) * .1)], fill=(230, 200, 90, 255))
    elif name == "basement":              # scaffali in un seminterrato (schema)
        d.rectangle([P(.05, .1), P(.95, .9)], fill=(56, 58, 62, 255))
        for r in range(3):
            d.rectangle([P(.1, .3 + r * .22), P(.9, .32 + r * .22)], fill=(140, 120, 90, 255))
            for c in range(5): d.rectangle([P(.14 + c * .15, .2 + r * .22), P(.24 + c * .15, .3 + r * .22)], fill=(170, 140, 100, 255))
        d.polygon([P(.44, .74), P(.56, .74), P(.54, .64), P(.46, .64)], fill=LAP)
    elif name == "wings":                 # la Vittoria alata (schema del nome)
        _rimet(d, P, .5, .96, .92, lw)
        d.text(P(.5, .08), "VICTOIRE", font=font(OSW, int(S * .08), 700), fill=WHITE + (255,), anchor="mm")
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c48[k] = m
    return m

_prev_icon_48 = fx.icon
def _icon_48(name, size, color=None):
    if isinstance(name, str):
        m = spic48(name, size)
        if m is not None: return m
    return _prev_icon_48(name, size, color)
fx.icon = _icon_48
import pon
pon.icon = _icon_48

def cover_folder48(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 48, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 048", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA COPPA\nRUBATA\nDUE VOLTE", font=font(SERIF, int(w * 0.075), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "1930 · 1943 · 1966 · 1983", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
