# Elementi grafici del caso 040 (Antonio Meucci: Firenze, L'Avana, Staten Island, il caveat, le cause con la Bell).
# Tutto disegnato da codice: apparecchi e persone sono SCHEMI stilizzati, non riproduzioni di oggetti reali. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "039-memling"))
from mem import *
import mem, fx

WPL.update({"Firenze": (11.25, 43.77), "L'Avana": (-82.38, 23.13), "New York": (-74.0, 40.71), "Staten Island": (-74.15, 40.58),
            "Boston": (-71.06, 42.36), "Washington": (-77.04, 38.90), "Filadelfia": (-75.16, 39.95), "Ottawa": (-75.70, 45.42),
            "Genova": (8.93, 44.41), "Cadice": (-6.29, 36.53), "Edimburgo": (-3.19, 55.95), "Londra": (-0.13, 51.51), "Roma": (12.50, 41.90)})

INK = (40, 36, 34, 255); CRM = (230, 220, 196, 255); WD = (130, 85, 50, 255); WD2 = (95, 60, 35, 255); CU = (200, 120, 60, 255); GL = (214, 172, 70, 255)
_c40 = {}

def spic40(name, size):
    k = (name, size)
    if k in _c40: return _c40[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(3, S // 40)
    if name == "telettrofono":   # apparecchio stilizzato: scatola di legno, imbuto parlante, filo di rame
        d.rounded_rectangle([P(.16, .38), P(.56, .78)], S // 30, fill=WD, outline=WD2, width=lw)
        d.ellipse([P(.24, .46), P(.48, .70)], fill=(60, 45, 35, 255), outline=GL, width=lw)
        d.ellipse([P(.32, .54), P(.40, .62)], fill=GL)
        d.polygon([P(.56, .52), P(.74, .40), P(.74, .76), P(.56, .64)], fill=(170, 170, 176, 255), outline=(110, 110, 116, 255))
        d.line([P(.16, .7), P(.06, .82), P(.12, .94), P(.5, .94), P(.9, .9)], fill=CU, width=lw * 2, joint="curve")
    elif name == "candle":
        for j, x in enumerate((.25, .5, .75)):
            h = .5 - j % 2 * .1
            d.rectangle([P(x - .07, .92 - h), P(x + .07, .92)], fill=(240, 232, 205, 255), outline=(180, 170, 140, 255), width=lw)
            d.line([P(x, .92 - h), P(x, .88 - h)], fill=INK, width=lw)
            d.polygon([P(x, .76 - h), P(x - .04, .86 - h), P(x, .9 - h), P(x + .04, .86 - h)], fill=(250, 180, 60, 255))
        d.rectangle([P(.1, .92), P(.9, .96)], fill=WD)
    elif name == "ferry":        # traghetto a vapore con ruota a pale (schema)
        d.rectangle([P(0, .8), P(1, .9)], fill=(60, 100, 150, 255))
        d.polygon([P(.08, .62), P(.92, .62), P(.84, .8), P(.16, .8)], fill=(230, 225, 210, 255), outline=INK, width=lw)
        d.rectangle([P(.22, .46), P(.78, .62)], fill=(200, 190, 170, 255), outline=INK, width=lw)
        for x in (.3, .42, .54, .66): d.rectangle([P(x, .5), P(x + .06, .56)], fill=(80, 110, 150, 255))
        d.rectangle([P(.46, .22), P(.54, .46)], fill=(60, 55, 50, 255))
        d.ellipse([P(.38, .08), P(.62, .24)], fill=(170, 170, 175, 200))
        d.pieslice([P(.36, .5), P(.64, .78)], 180, 360, fill=(150, 50, 40, 255), outline=INK, width=lw)
    elif name == "tubes":        # tubi acustici tra palco e graticcia (schema)
        d.rectangle([P(.06, .76), P(.94, .86)], fill=WD)
        for x, c in ((.25, CU), (.5, (170, 170, 176, 255)), (.75, CU)):
            d.line([P(x, .76), P(x, .22)], fill=c, width=lw * 3)
            d.polygon([P(x - .1, .1), P(x + .1, .1), P(x + .02, .24), P(x - .02, .24)], fill=c)
    elif name == "battery":      # pile di Bunsen stilizzate
        for x in (.12, .42, .72):
            d.rectangle([P(x, .4), P(x + .2, .9)], fill=(150, 180, 200, 200), outline=INK, width=lw)
            d.rectangle([P(x + .07, .22), P(x + .13, .6)], fill=(60, 60, 64, 255))
        d.line([P(.22, .22), P(.22, .12), P(.52, .12), P(.52, .22)], fill=CU, width=lw)
        d.line([P(.52, .12), P(.82, .12), P(.82, .22)], fill=CU, width=lw)
    elif name == "spark":        # scintilla elettrica
        d.polygon([P(.55, .05), P(.25, .55), P(.47, .55), P(.38, .95), P(.75, .4), P(.52, .4), P(.65, .05)], fill=(250, 210, 60, 255), outline=(200, 150, 30, 255))
    elif name == "horseshoe":    # elettrocalamita a ferro di cavallo con bobina
        d.arc([P(.18, .12), P(.82, .76)], 0, 180, fill=(190, 50, 50, 255), width=S // 8)
        for x in (.18, .70):
            d.rectangle([P(x, .1), P(x + .12, .44)], fill=(190, 50, 50, 255))
            d.rectangle([P(x, .02), P(x + .12, .1)], fill=(200, 200, 205, 255))
        for j in range(6): d.line([P(.16, .2 + j * .04), P(.32, .22 + j * .04)], fill=CU, width=lw)
    elif name == "caveat":       # avviso di brevetto (schema), con data e sigillo
        d.rectangle([P(.18, .06), P(.82, .94)], fill=CRM, outline=(150, 140, 120, 255), width=lw)
        d.text(P(.5, .16), "CAVEAT", font=font(OSW, int(S * .09), 700), fill=INK, anchor="mm")
        for j in range(6): d.line([P(.26, .3 + j * .08), P(.74, .3 + j * .08)], fill=(120, 110, 100, 255), width=lw)
        d.ellipse([P(.56, .74), P(.76, .92)], fill=(170, 50, 40, 255))
    elif name == "patentdoc":    # brevetto concesso (schema)
        d.rectangle([P(.16, .06), P(.84, .94)], fill=(240, 236, 220, 255), outline=GL, width=lw * 2)
        d.text(P(.5, .17), "PATENT", font=font(OSW, int(S * .09), 700), fill=INK, anchor="mm")
        for j in range(5): d.line([P(.26, .32 + j * .08), P(.74, .32 + j * .08)], fill=(120, 110, 100, 255), width=lw)
        d.ellipse([P(.38, .72), P(.62, .92)], fill=GL, outline=(150, 110, 40, 255), width=lw)
    elif name == "capitol":      # edificio con cupola (schema del Congresso)
        d.rectangle([P(.08, .62), P(.92, .9)], fill=(230, 228, 220, 255), outline=(150, 150, 140, 255), width=lw)
        for x in range(8): d.rectangle([P(.14 + x * .1, .66), P(.18 + x * .1, .86)], fill=(190, 188, 180, 255))
        d.rectangle([P(.34, .46), P(.66, .62)], fill=(230, 228, 220, 255), outline=(150, 150, 140, 255), width=lw)
        d.pieslice([P(.34, .2), P(.66, .7)], 180, 360, fill=(235, 233, 225, 255), outline=(150, 150, 140, 255), width=lw)
        d.rectangle([P(.48, .1), P(.52, .22)], fill=(150, 150, 140, 255))
    elif name == "mapleleaf":    # foglia stilizzata (Canada), senza bandiera
        pts = [(.5, .05), (.58, .25), (.72, .18), (.68, .38), (.9, .32), (.8, .5), (.92, .56), (.66, .66), (.7, .78), (.53, .72), (.53, .95), (.47, .95), (.47, .72), (.3, .78), (.34, .66), (.08, .56), (.2, .5), (.1, .32), (.32, .38), (.28, .18), (.42, .25)]
        d.polygon([P(x, y) for x, y in pts], fill=(200, 50, 45, 255))
    elif name == "redshirt":     # camicia rossa (garibaldini), sagoma
        d.polygon([P(.3, .12), P(.42, .08), P(.5, .16), P(.58, .08), P(.7, .12), P(.92, .3), P(.82, .44), P(.74, .38), P(.74, .92), P(.26, .92), P(.26, .38), P(.18, .44), P(.08, .3)], fill=(190, 45, 40, 255), outline=(120, 30, 25, 255))
        for j in range(4): d.ellipse([P(.48, .28 + j * .14), P(.52, .32 + j * .14)], fill=(240, 230, 200, 255))
    elif name == "poorbox":      # aiuto pubblico: ciotola e pane (schema)
        d.chord([P(.12, .4), P(.88, .9)], 0, 180, fill=(170, 150, 120, 255), outline=WD2, width=lw)
        d.ellipse([P(.3, .3), P(.7, .56)], fill=(210, 160, 90, 255), outline=(150, 100, 50, 255), width=lw)
    elif name == "bulbtelephone":  # apparecchio di fine Ottocento a muro (schema generico, senza marchio)
        d.rounded_rectangle([P(.3, .08), P(.7, .62)], S // 30, fill=WD, outline=WD2, width=lw)
        d.ellipse([P(.42, .2), P(.58, .36)], fill=(60, 60, 64, 255))
        for x in (.36, .56): d.ellipse([P(x, .1), P(x + .08, .16)], fill=GL)
        d.rectangle([P(.46, .62), P(.54, .76)], fill=WD2)
        d.ellipse([P(.38, .74), P(.62, .9)], fill=(60, 60, 64, 255))
        d.line([P(.7, .4), P(.86, .5), P(.86, .7)], fill=INK, width=lw)
        d.rounded_rectangle([P(.8, .66), P(.92, .86)], S // 40, fill=(40, 40, 44, 255))
    elif name == "pistol_x":
        return None
    else:
        return None
    im = im.resize((size, size), Image.LANCZOS); _c40[k] = im
    return im

_prev_icon_40 = fx.icon
def _icon_40(name, size, color=None):
    if isinstance(name, str):
        m = spic40(name, size)
        if m is not None: return m
    return _prev_icon_40(name, size, color)
fx.icon = _icon_40

def cover_folder40(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 40, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 040", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "L'INVENTORE\nE I 10\nDOLLARI", font=font(SERIF, int(w * 0.085), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.78), "STATEN ISLAND 1871-1889", font=font(TYPE, int(w * 0.045)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
