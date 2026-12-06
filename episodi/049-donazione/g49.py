# Elementi grafici del caso 049 (la Donazione di Costantino e Lorenzo Valla, 1440).
# Tutto disegnato da codice: documenti, persone e luoghi sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "048-rimet"))
from g48 import *
import g48, fx

WPL.update({"Roma": (12.50, 41.90), "Napoli": (14.27, 40.85), "Pavia": (9.16, 45.19), "Costantinopoli": (28.98, 41.01),
            "Basilea": (7.59, 47.56), "Magonza": (8.27, 50.0), "Londra": (-0.13, 51.51), "Wittenberg": (12.65, 51.87),
            "Aquisgrana": (6.08, 50.78), "Firenze": (11.25, 43.77), "Piacenza": (9.69, 45.05), "Gaeta": (13.57, 41.21)})
PARCH = (232, 214, 172, 255); PARCHD = (150, 120, 80, 255); INK = (70, 50, 40, 255)
_c49 = {}

def spic49(name, size):
    k = (name, size)
    if k in _c49: return _c49[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    if name == "donatio":                 # pergamena con sigillo (schema, testo inventato illeggibile)
        d.rectangle([P(.18, .1), P(.82, .86)], fill=PARCH, outline=PARCHD, width=lw)
        d.ellipse([P(.13, .04), P(.87, .16)], fill=(214, 192, 146, 255), outline=PARCHD, width=lw)
        d.ellipse([P(.13, .8), P(.87, .92)], fill=(214, 192, 146, 255), outline=PARCHD, width=lw)
        for q in range(10):
            d.line([P(.26, .2 + q * .055), P(.74 - (q % 3) * .05, .2 + q * .055)], fill=INK, width=max(1, lw // 2))
        d.ellipse([P(.58, .66), P(.76, .84)], fill=(170, 40, 40, 255), outline=(110, 20, 20, 255), width=lw)
        d.line([P(.62, .84), P(.6, .95)], fill=(170, 40, 40, 255), width=lw); d.line([P(.72, .84), P(.74, .95)], fill=(170, 40, 40, 255), width=lw)
    elif name == "donatio_x":             # pergamena con timbro FALSO
        m = spic49("donatio", size); im.paste(m.resize((S, S)), (0, 0))
        d.text(P(.5, .45), "FALSO", font=font(OSW, int(S * .17), 700), fill=(200, 40, 40, 230), anchor="mm", stroke_width=lw, stroke_fill=(250, 240, 230, 255))
    elif name == "quill":                 # penna d'oca e calamaio
        d.rectangle([P(.3, .72), P(.6, .9)], fill=(40, 40, 46, 255)); d.ellipse([P(.3, .66), P(.6, .78)], fill=(70, 70, 80, 255))
        d.polygon([P(.45, .72), P(.8, .1), P(.9, .14), P(.5, .72)], fill=(236, 232, 220, 255), outline=(150, 140, 120, 255))
        for q in range(6): d.line([P(.55 + q * .05, .55 - q * .08), P(.66 + q * .05, .56 - q * .08)], fill=(200, 194, 180, 255), width=lw)
    elif name == "tiara":                 # copricapo a tre corone (schema generico)
        d.polygon([P(.3, .85), P(.7, .85), P(.64, .3), P(.5, .14), P(.36, .3)], fill=(236, 232, 224, 255), outline=(150, 140, 120, 255))
        for y in (.75, .55, .38): d.rectangle([P(.31 + (.85 - y) * .08, y), P(.69 - (.85 - y) * .08, y + .05)], fill=GOLD + (255,))
        d.ellipse([P(.46, .06), P(.54, .14)], fill=GOLD + (255,))
    elif name == "satrap":                # la parola anacronistica
        d.rectangle([P(.06, .32), P(.94, .68)], fill=PARCH, outline=PARCHD, width=lw)
        d.text(P(.5, .5), "SATRAPAE", font=font(SERIF, int(S * .13), 700), fill=INK, anchor="mm")
        d.ellipse([P(.03, .2), P(.97, .8)], outline=(200, 40, 40, 255), width=lw * 2)
    elif name == "lens_text":             # lente su righe di testo
        d.rectangle([P(.1, .15), P(.8, .9)], fill=PARCH, outline=PARCHD, width=lw)
        for q in range(9): d.line([P(.18, .25 + q * .07), P(.72, .25 + q * .07)], fill=INK, width=max(1, lw // 2))
        d.ellipse([P(.4, .3), P(.8, .7)], fill=(220, 236, 246, 120), outline=(60, 60, 66, 255), width=lw * 2)
        d.line([P(.76, .66), P(.92, .86)], fill=(60, 60, 66, 255), width=lw * 3)
        d.text(P(.6, .5), "?", font=font(OSW, int(S * .14), 700), fill=RED + (255,), anchor="mm")
    elif name == "press":                 # torchio da stampa (schema)
        d.rectangle([P(.2, .1), P(.3, .9)], fill=(110, 80, 50, 255)); d.rectangle([P(.7, .1), P(.8, .9)], fill=(110, 80, 50, 255))
        d.rectangle([P(.2, .1), P(.8, .2)], fill=(130, 96, 60, 255))
        for q in range(5): d.line([P(.44, .22 + q * .045), P(.56, .25 + q * .045)], fill=(80, 80, 86, 255), width=lw)
        d.ellipse([P(.56, .24), P(.66, .34)], outline=(80, 80, 86, 255), width=lw)
        d.rectangle([P(.3, .45), P(.7, .52)], fill=(90, 70, 46, 255)); d.rectangle([P(.25, .62), P(.75, .7)], fill=(236, 230, 214, 255))
        d.rectangle([P(.15, .85), P(.85, .9)], fill=(90, 70, 46, 255))
    elif name == "index_book":            # libro chiuso con catena e lucchetto (proibito)
        d.rectangle([P(.2, .18), P(.8, .86)], fill=(120, 40, 36, 255), outline=(70, 20, 18, 255), width=lw)
        d.line([P(.1, .4), P(.9, .64)], fill=(150, 150, 156, 255), width=lw * 2); d.line([P(.1, .64), P(.9, .4)], fill=(150, 150, 156, 255), width=lw * 2)
        d.rectangle([P(.42, .46), P(.58, .62)], fill=(200, 170, 60, 255)); d.arc([P(.44, .36), P(.56, .5)], 180, 360, fill=(200, 170, 60, 255), width=lw)
    elif name == "emperor":               # busto stilizzato con corona d'alloro (schema)
        d.polygon([P(.25, .92), P(.75, .92), P(.68, .66), P(.32, .66)], fill=(170, 60, 60, 255))
        d.ellipse([P(.36, .26), P(.64, .62)], fill=(214, 186, 150, 255), outline=(150, 120, 90, 255), width=lw)
        for q in range(7):
            a = math.radians(200 + q * 23); d.ellipse([P(.5 + .16 * math.cos(a) - .04, .38 + .16 * math.sin(a) - .03), P(.5 + .16 * math.cos(a) + .04, .38 + .16 * math.sin(a) + .03)], fill=(90, 140, 70, 255))
    elif name == "pope_fig":              # sagoma con mitra (schema generico)
        d.polygon([P(.28, .94), P(.72, .94), P(.64, .5), P(.36, .5)], fill=(236, 232, 224, 255), outline=(150, 140, 120, 255))
        d.ellipse([P(.4, .3), P(.6, .5)], fill=(214, 186, 150, 255))
        d.polygon([P(.4, .32), P(.5, .1), P(.6, .32)], fill=(236, 232, 224, 255), outline=GOLD + (255,))
    elif name == "lateran":               # basilica/palazzo con facciata (schema)
        d.rectangle([P(.08, .4), P(.92, .9)], fill=(214, 204, 186, 255), outline=(140, 130, 116, 255), width=lw)
        d.polygon([P(.08, .4), P(.5, .16), P(.92, .4)], fill=(196, 186, 168, 255), outline=(140, 130, 116, 255))
        for c in range(6): d.rectangle([P(.14 + c * .13, .48), P(.2 + c * .13, .86)], fill=(170, 160, 144, 255))
    elif name == "church49":              # chiesa con campanile (schema generico)
        d.rectangle([P(.15, .45), P(.65, .9)], fill=(214, 204, 186, 255), outline=(140, 130, 116, 255), width=lw)
        d.polygon([P(.12, .45), P(.4, .25), P(.68, .45)], fill=(170, 90, 70, 255))
        d.rectangle([P(.68, .2), P(.86, .9)], fill=(200, 190, 172, 255), outline=(140, 130, 116, 255), width=lw)
        d.polygon([P(.66, .2), P(.77, .08), P(.88, .2)], fill=(170, 90, 70, 255))
        d.rectangle([P(.73, .28), P(.81, .38)], fill=(80, 70, 60, 255))
        d.pieslice([P(.32, .62), P(.48, .78)], 180, 360, fill=(90, 66, 44, 255)); d.rectangle([P(.32, .7), P(.48, .9)], fill=(90, 66, 44, 255))
        d.ellipse([P(.35, .5), P(.45, .58)], fill=(120, 150, 190, 255))
    elif name == "tomb_x":                # lapide rimossa
        d.rectangle([P(.2, .2), P(.8, .86)], outline=(160, 156, 150, 255), width=lw)
        for q in range(4): d.line([P(.28, .34 + q * .1), P(.72, .34 + q * .1)], fill=(120, 116, 110, 160), width=max(1, lw // 2))
        d.line([P(.15, .15), P(.85, .9)], fill=RED + (255,), width=lw * 2)
    elif name == "dante":                 # libro aperto con terzine (schema)
        d.polygon([P(.08, .25), P(.5, .3), P(.5, .85), P(.08, .8)], fill=PARCH, outline=PARCHD)
        d.polygon([P(.92, .25), P(.5, .3), P(.5, .85), P(.92, .8)], fill=PARCH, outline=PARCHD)
        for g in range(3):
            for q in range(3):
                y = .36 + g * .15 + q * .04
                d.line([P(.14, y), P(.44, y + .01)], fill=INK, width=max(1, lw // 2)); d.line([P(.56, y + .01), P(.86, y)], fill=INK, width=max(1, lw // 2))
        d.text(P(.5, .14), "XIX", font=font(SERIF, int(S * .1), 700), fill=GOLD + (255,), anchor="mm")
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c49[k] = m
    return m

_prev_icon_49 = fx.icon
def _icon_49(name, size, color=None):
    if isinstance(name, str):
        m = spic49(name, size)
        if m is not None: return m
    return _prev_icon_49(name, size, color)
fx.icon = _icon_49
import pon
pon.icon = _icon_49

def cover_folder49(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 49, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 049", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "IL FALSO\nSMASCHERATO\nDALLA GRAMMATICA", font=font(SERIF, int(w * 0.07), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "VIII SEC. · 1440 · 1517", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
