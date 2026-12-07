# Elementi grafici del caso 050 (le navi di Nemi: Caligola, 1446-1932, l'incendio del 1944, il mosaico del 2017).
# Tutto disegnato da codice: navi, persone, luoghi e oggetti sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "049-donazione"))
from g49 import *
import g49, fx

WPL.update({"Nemi": (12.716, 41.720), "Roma": (12.50, 41.90), "Genzano": (12.69, 41.706), "Napoli": (14.27, 40.85),
            "New York": (-74.0, 40.71), "Castellammare": (14.48, 40.70), "Ariccia": (12.67, 41.72), "Albano": (12.66, 41.73),
            "Siracusa": (15.29, 37.07), "Alessandria": (29.92, 31.20), "Milano": (9.19, 45.46), "Anzio": (12.63, 41.45)})
WOOD = (120, 80, 48, 255); WOODD = (80, 52, 30, 255); BRONZE = (176, 128, 60, 255); BRONZED = (110, 76, 34, 255)
LAKE = (60, 110, 150, 255); LEAD = (130, 134, 140, 255)
_c50 = {}

def _hull(d, P, x0, x1, y, h, lw):
    d.polygon([P(x0, y), P(x1, y), P(x1 - .06, y + h), P(x0 + .06, y + h)], fill=WOOD, outline=WOODD)
    d.rectangle([P(x0 + .02, y + h * .55), P(x1 - .02, y + h * .62)], fill=LEAD)

def spic50(name, size):
    k = (name, size)
    if k in _c50: return _c50[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    if name in ("rship", "rship_t"):         # nave romana a fondo piatto con edifici sul ponte (schema)
        d.rectangle([P(0, .78), P(1, .9)], fill=LAKE)
        _hull(d, P, .04, .96, .6, .2, lw)
        if name == "rship":
            d.rectangle([P(.14, .4), P(.46, .6)], fill=(226, 214, 190, 255), outline=(150, 130, 100, 255), width=lw)
            d.polygon([P(.12, .4), P(.3, .3), P(.48, .4)], fill=(190, 90, 60, 255))
            d.rectangle([P(.54, .46), P(.86, .6)], fill=(226, 214, 190, 255), outline=(150, 130, 100, 255), width=lw)
            for c in range(4): d.rectangle([P(.58 + c * .07, .49), P(.61 + c * .07, .58)], fill=(150, 130, 100, 255))
            d.polygon([P(.52, .46), P(.7, .38), P(.88, .46)], fill=(214, 170, 70, 255))
        else:                                   # con un tempietto (ipotesi)
            d.rectangle([P(.3, .32), P(.7, .6)], fill=(232, 224, 206, 255))
            d.polygon([P(.26, .32), P(.5, .18), P(.74, .32)], fill=(214, 170, 70, 255))
            for c in range(5): d.rectangle([P(.33 + c * .08, .35), P(.37 + c * .08, .58)], fill=(180, 170, 150, 255))
        for q in range(5): d.line([P(.1 + q * .2, .7), P(.04 + q * .2, .86)], fill=WOODD, width=lw)
    elif name == "wreck":                     # scafo sul fondo del lago
        d.rectangle([P(0, .05), P(1, .95)], fill=(40, 80, 112, 255))
        for q in range(4): d.arc([P(.05 + q * .22, .1), P(.25 + q * .22, .2)], 200, 340, fill=(120, 170, 210, 255), width=lw)
        d.rectangle([P(0, .8), P(1, .95)], fill=(90, 74, 52, 255))
        d.polygon([P(.1, .8), P(.9, .78), P(.82, .66), P(.16, .7)], fill=(70, 52, 36, 255), outline=(40, 30, 20, 255))
        for q in range(8): d.line([P(.18 + q * .09, .7), P(.16 + q * .09, .8)], fill=(40, 30, 20, 255), width=lw)
        d.text(P(.92, .45), "~20 m", font=font(OSW, int(S * .09), 700), fill=(220, 230, 240, 255), anchor="rm")
    elif name in ("lake", "lake_low"):        # lago nel cratere visto dall'alto (schema)
        d.ellipse([P(.04, .1), P(.96, .9)], fill=(110, 130, 80, 255), outline=(70, 90, 50, 255), width=lw)
        r = .36 if name == "lake" else .2
        d.ellipse([P(.5 - r, .5 - r * .86), P(.5 + r, .5 + r * .86)], fill=LAKE)
        if name == "lake_low":
            d.ellipse([P(.14, .2), P(.86, .8)], outline=(150, 130, 90, 255), width=lw)
            d.rectangle([P(.47, .38), P(.53, .52)], fill=WHITE + (255,)); d.polygon([P(.42, .52), P(.58, .52), P(.5, .62)], fill=WHITE + (255,))
    elif name == "crater":                    # sezione del cratere con il lago
        d.polygon([P(0, .9), P(.15, .35), P(.3, .3), P(.4, .55), P(.6, .55), P(.7, .3), P(.85, .35), P(1, .9)], fill=(100, 116, 76, 255))
        d.polygon([P(.38, .5), P(.62, .5), P(.6, .6), P(.4, .6)], fill=LAKE)
        d.rectangle([P(.1, .28), P(.2, .35)], fill=(214, 200, 176, 255)); d.rectangle([P(.78, .28), P(.88, .35)], fill=(214, 200, 176, 255))
    elif name == "pump":                      # pompa elettrica con tubo (schema)
        d.rectangle([P(.1, .5), P(.55, .85)], fill=(90, 110, 140, 255), outline=(50, 60, 80, 255), width=lw)
        d.ellipse([P(.18, .56), P(.42, .8)], fill=(140, 160, 190, 255), outline=(50, 60, 80, 255), width=lw)
        d.rectangle([P(.55, .58), P(.92, .68)], fill=(110, 110, 116, 255)); d.rectangle([P(.82, .3), P(.92, .68)], fill=(110, 110, 116, 255))
        d.polygon([P(.3, .3), P(.4, .3), P(.33, .42), P(.42, .42), P(.26, .56), P(.31, .44), P(.24, .44)], fill=(240, 200, 60, 255))
        for q in range(3): d.arc([P(.84 + q * .02, .14 + q * .03), P(.98, .3)], 180, 300, fill=(120, 170, 220, 255), width=lw)
    elif name == "diver":                     # elmo da palombaro antico (schema)
        d.ellipse([P(.2, .15), P(.8, .78)], fill=(160, 130, 80, 255), outline=(100, 80, 40, 255), width=lw * 2)
        d.ellipse([P(.36, .32), P(.64, .58)], fill=(150, 190, 210, 255), outline=(100, 80, 40, 255), width=lw * 2)
        d.rectangle([P(.25, .76), P(.75, .88)], fill=(120, 96, 56, 255))
        d.line([P(.78, .3), P(.95, .1)], fill=(80, 80, 80, 255), width=lw * 2)
        for q in range(3): d.ellipse([P(.88 - q * .05, .02 + q * .07), P(.93 - q * .05, .07 + q * .07)], outline=(150, 200, 230, 255), width=lw)
    elif name == "hook":                      # rampino con corda
        d.line([P(.5, .02), P(.5, .62)], fill=(180, 150, 100, 255), width=lw * 2)
        d.line([P(.5, .5), P(.5, .82)], fill=(120, 120, 126, 255), width=lw * 3)
        for a in (-1, 1): d.arc([P(.5 - .2 + (a < 0) * 0, .62), P(.5 + .2, .92)], 0 if a > 0 else 90, 90 if a > 0 else 180, fill=(120, 120, 126, 255), width=lw * 3)
        d.arc([P(.3, .62), P(.7, .92)], 0, 180, fill=(120, 120, 126, 255), width=lw * 3)
    elif name == "raft":                      # piattaforma galleggiante
        d.rectangle([P(0, .7), P(1, .9)], fill=LAKE)
        d.rectangle([P(.1, .6), P(.9, .7)], fill=WOOD, outline=WOODD, width=lw)
        for x in (.2, .8): d.line([P(x, .6), P(x, .25)], fill=WOODD, width=lw * 2)
        d.line([P(.2, .25), P(.8, .25)], fill=WOODD, width=lw * 2); d.line([P(.5, .25), P(.5, .8)], fill=(200, 180, 140, 255), width=lw)
    elif name == "barrels":                   # botti di vino
        for q in range(3):
            x = .08 + q * .3
            d.ellipse([P(x, .4), P(x + .26, .85)], fill=WOOD, outline=WOODD, width=lw)
            for y in (.5, .62, .74): d.line([P(x + .02, y), P(x + .24, y)], fill=(60, 60, 60, 255), width=lw)
    elif name == "lionhead":                  # protome di leone in bronzo con anello (schema)
        d.ellipse([P(.15, .12), P(.85, .82)], fill=BRONZED)
        for q in range(14):
            a = math.radians(q * 360 / 14); d.ellipse([P(.5 + .33 * math.cos(a) - .06, .47 + .33 * math.sin(a) - .06), P(.5 + .33 * math.cos(a) + .06, .47 + .33 * math.sin(a) + .06)], fill=BRONZED)
        d.ellipse([P(.27, .22), P(.73, .7)], fill=BRONZE)
        d.ellipse([P(.36, .36), P(.44, .42)], fill=(40, 30, 20, 255)); d.ellipse([P(.56, .36), P(.64, .42)], fill=(40, 30, 20, 255))
        d.polygon([P(.46, .48), P(.54, .48), P(.5, .54)], fill=(60, 40, 20, 255))
        d.ellipse([P(.38, .6), P(.62, .9)], outline=(150, 110, 50, 255), width=lw * 3)
    elif name == "wolfhead":                  # testa di lupo in bronzo (schema)
        d.polygon([P(.2, .3), P(.32, .08), P(.42, .28), P(.58, .28), P(.68, .08), P(.8, .3), P(.78, .62), P(.5, .92), P(.22, .62)], fill=BRONZE, outline=BRONZED)
        d.ellipse([P(.34, .4), P(.42, .46)], fill=(40, 30, 20, 255)); d.ellipse([P(.58, .4), P(.66, .46)], fill=(40, 30, 20, 255))
        d.polygon([P(.44, .7), P(.56, .7), P(.5, .78)], fill=(60, 40, 20, 255))
    elif name == "leadpipe":                  # tubo di piombo con bollo (schema, scritta non riprodotta)
        d.rectangle([P(.04, .42), P(.96, .58)], fill=LEAD, outline=(80, 84, 90, 255), width=lw)
        d.rectangle([P(.28, .38), P(.72, .62)], fill=(150, 154, 160, 255), outline=(80, 84, 90, 255), width=lw)
        for q in range(9): d.rectangle([P(.31 + q * .045, .46), P(.34 + q * .045, .54)], fill=(70, 74, 80, 255))
        d.ellipse([P(.02, .4), P(.08, .6)], fill=(90, 94, 100, 255))
    elif name == "bearing":                   # piattaforma su sfere di bronzo (schema)
        d.rectangle([P(.1, .3), P(.9, .4)], fill=WOOD, outline=WOODD, width=lw)
        for q in range(7): d.ellipse([P(.13 + q * .11, .42), P(.21 + q * .11, .5)], fill=BRONZE, outline=BRONZED)
        d.rectangle([P(.1, .52), P(.9, .62)], fill=WOOD, outline=WOODD, width=lw)
        d.polygon([P(.4, .3), P(.6, .3), P(.55, .12), P(.45, .12)], fill=(200, 196, 186, 255))
    elif name == "anchor50":                  # ancora antica (schema)
        d.line([P(.5, .12), P(.5, .82)], fill=(90, 90, 96, 255), width=lw * 4)
        d.rectangle([P(.24, .16), P(.76, .24)], fill=WOOD)
        d.arc([P(.18, .5), P(.82, .9)], 0, 180, fill=(90, 90, 96, 255), width=lw * 4)
        d.polygon([P(.14, .66), P(.24, .64), P(.2, .74)], fill=(90, 90, 96, 255)); d.polygon([P(.86, .66), P(.76, .64), P(.8, .74)], fill=(90, 90, 96, 255))
        d.ellipse([P(.44, .04), P(.56, .14)], outline=(90, 90, 96, 255), width=lw * 2)
    elif name == "tunnel":                    # emissario: galleria nella roccia
        d.rectangle([P(0, .1), P(1, .9)], fill=(110, 96, 80, 255))
        d.pieslice([P(.3, .3), P(.7, .7)], 180, 360, fill=(30, 26, 22, 255)); d.rectangle([P(.3, .5), P(.7, .8)], fill=(30, 26, 22, 255))
        d.rectangle([P(.3, .72), P(.7, .8)], fill=LAKE)
        for q in range(6): d.line([P(.05 + q * .16, .15), P(.12 + q * .16, .25)], fill=(90, 78, 64, 255), width=lw)
    elif name == "hangar":                    # museo con due grandi sale ad arco (schema)
        d.rectangle([P(.02, .82), P(.98, .88)], fill=(120, 110, 96, 255))
        for x in (.04, .52):
            d.rectangle([P(x, .4), P(x + .44, .82)], fill=(226, 218, 200, 255), outline=(150, 140, 120, 255), width=lw)
            d.pieslice([P(x, .2), P(x + .44, .6)], 180, 360, fill=(200, 190, 170, 255), outline=(150, 140, 120, 255))
            for c in range(4): d.rectangle([P(x + .05 + c * .1, .52), P(x + .09 + c * .1, .7)], fill=(120, 150, 180, 255))
    elif name == "hangar_fire":               # museo in fiamme (schema)
        m = spic50("hangar", size); im.paste(m.resize((S, S)), (0, 0), m.resize((S, S)))
        for q in range(7):
            x = .08 + q * .13
            d.polygon([P(x, .45), P(x + .05, .12 + (q % 3) * .06), P(x + .1, .45)], fill=(240, 120, 30, 230))
            d.polygon([P(x + .02, .45), P(x + .05, .25 + (q % 2) * .06), P(x + .08, .45)], fill=(250, 210, 60, 240))
    elif name == "rship_fire":                # nave in fiamme (schema)
        m = spic50("rship", size).resize((S, S)); im.paste(m, (0, 0), m)
        for q in range(8):
            x = .08 + q * .11
            d.polygon([P(x, .62), P(x + .05, .2 + (q % 3) * .07), P(x + .1, .62)], fill=(240, 120, 30, 235))
            d.polygon([P(x + .02, .62), P(x + .05, .34 + (q % 2) * .06), P(x + .08, .62)], fill=(250, 210, 60, 245))
    elif name == "ash":                       # scafo carbonizzato (schema)
        d.rectangle([P(0, .78), P(1, .84)], fill=(130, 120, 104, 255))
        d.polygon([P(.08, .62), P(.92, .62), P(.84, .78), P(.16, .78)], fill=(96, 84, 74, 255), outline=(150, 140, 126, 255))
        for q in range(9): d.line([P(.14 + q * .08, .62), P(.12 + q * .08 + (q % 2) * .03, .46 + (q % 3) * .04)], fill=(110, 96, 84, 255), width=lw * 2)
        for q in range(4): d.ellipse([P(.18 + q * .08, .66), P(.24 + q * .08, .7)], fill=(220, 110, 40, 220))
        for q in range(6): d.ellipse([P(.2 + q * .11, .3 - (q % 2) * .06), P(.3 + q * .11, .4 - (q % 2) * .06)], fill=(170, 170, 170, 160))
    elif name == "shell":                     # esplosione lontana (nessuna arma disegnata)
        d.rectangle([P(0, .75), P(1, .85)], fill=(110, 100, 80, 255))
        for q, r in enumerate((.22, .16, .12)):
            d.ellipse([P(.5 - r, .55 - r - q * .1), P(.5 + r, .55 + r - q * .1)], fill=(150, 146, 140, 220))
        d.polygon([P(.38, .72), P(.5, .5), P(.62, .72)], fill=(240, 150, 40, 255))
    elif name == "mosaic":                    # pannello di marmi colorati (schema generico, non l'originale)
        d.rectangle([P(.08, .08), P(.92, .92)], fill=(214, 200, 180, 255), outline=(120, 60, 60, 255), width=lw * 2)
        d.ellipse([P(.28, .28), P(.72, .72)], fill=(130, 40, 60, 255), outline=(60, 90, 60, 255), width=lw * 2)
        d.ellipse([P(.4, .4), P(.6, .6)], fill=(60, 100, 70, 255))
        for (x, y) in ((.18, .18), (.82, .18), (.18, .82), (.82, .82)):
            d.ellipse([P(x - .07, y - .07), P(x + .07, y + .07)], fill=(60, 100, 70, 255))
        for q in range(8):
            a = math.radians(q * 45); d.ellipse([P(.5 + .3 * math.cos(a) - .025, .5 + .3 * math.sin(a) - .025), P(.5 + .3 * math.cos(a) + .025, .5 + .3 * math.sin(a) + .025)], fill=GOLD + (255,))
    elif name == "mtable":                    # il pannello usato come tavolino
        m = spic50("mosaic", size).resize((int(S * .7), int(S * .7)))
        m2 = m.transform(m.size, Image.AFFINE, (1, .35, -S * .12, 0, 1.6, 0), resample=Image.BICUBIC)
        d.rectangle([P(.2, .55), P(.26, .9)], fill=(60, 50, 44, 255)); d.rectangle([P(.74, .55), P(.8, .9)], fill=(60, 50, 44, 255))
        d.polygon([P(.08, .42), P(.92, .42), P(.98, .56), P(.02, .56)], fill=(130, 40, 60, 255), outline=(220, 210, 190, 255))
        d.polygon([P(.24, .44), P(.76, .44), P(.8, .54), P(.2, .54)], fill=(60, 100, 70, 255))
        d.ellipse([P(.42, .46), P(.58, .52)], fill=GOLD + (255,))
        d.rectangle([P(.3, .3), P(.38, .42)], fill=(240, 240, 236, 255)); d.ellipse([P(.6, .36), P(.72, .42)], fill=(200, 200, 196, 255))
    elif name == "model":                     # modello in scala 1:5 su cavalletti
        d.rectangle([P(.15, .7), P(.2, .9)], fill=WOODD); d.rectangle([P(.8, .7), P(.85, .9)], fill=WOODD)
        d.polygon([P(.06, .5), P(.94, .5), P(.86, .7), P(.14, .7)], fill=WOOD, outline=WOODD)
        d.rectangle([P(.3, .4), P(.7, .5)], fill=(226, 214, 190, 255))
        d.text(P(.5, .2), "1:5", font=font(OSW, int(S * .16), 700), fill=GOLD + (255,), anchor="mm")
    elif name == "frag":                      # frammenti salvati in vetrina
        d.rectangle([P(.08, .2), P(.92, .86)], fill=(200, 220, 230, 60), outline=(180, 190, 200, 255), width=lw)
        m = spic50("lionhead", size).resize((int(S * .3), int(S * .3))); im.paste(m, (int(S * .14), int(S * .4)), m)
        m = spic50("wolfhead", size).resize((int(S * .3), int(S * .3))); im.paste(m, (int(S * .54), int(S * .4)), m)
        d.rectangle([P(.08, .86), P(.92, .92)], fill=(90, 70, 50, 255))
    elif name == "sidebook":                  # libro (studio recente), copertina generica
        d.rectangle([P(.22, .1), P(.78, .9)], fill=(50, 60, 80, 255), outline=(30, 36, 50, 255), width=lw)
        d.rectangle([P(.22, .1), P(.3, .9)], fill=(36, 44, 60, 255))
        m = spic50("rship", size).resize((int(S * .4), int(S * .4))); im.paste(m, (int(S * .33), int(S * .28)), m)
        d.text(P(.54, .78), "2023", font=font(OSW, int(S * .09), 700), fill=GOLD + (255,), anchor="mm")
    elif name == "rudder":                    # timone/remo con protome
        d.line([P(.2, .9), P(.7, .2)], fill=WOOD, width=lw * 4)
        d.polygon([P(.14, .98), P(.36, .74), P(.28, .68), P(.06, .92)], fill=WOOD)
        m = spic50("lionhead", size).resize((int(S * .3), int(S * .3))); im.paste(m, (int(S * .6), int(S * .04)), m)
    elif name == "mudslide":                  # frana di fango sul fondo
        d.rectangle([P(0, .2), P(1, .9)], fill=(120, 140, 110, 255))
        d.polygon([P(0, .55), P(.3, .45), P(.6, .6), P(1, .5), P(1, .9), P(0, .9)], fill=(100, 80, 56, 255))
        for q in range(5): d.ellipse([P(.1 + q * .17, .6), P(.2 + q * .17, .68)], fill=(80, 64, 44, 255))
        d.line([P(.45, .2), P(.4, .45)], fill=(60, 50, 40, 255), width=lw * 2); d.line([P(.4, .45), P(.48, .55)], fill=(60, 50, 40, 255), width=lw * 2)
    elif name == "rope50":                    # argani e funi che tirano su lo scafo
        d.rectangle([P(0, .76), P(1, .86)], fill=(100, 84, 60, 255))
        d.polygon([P(.3, .62), P(.95, .62), P(.88, .76), P(.36, .76)], fill=WOOD, outline=WOODD)
        for q in range(3): d.rectangle([P(.04 + q * .03, .7 - q * .1), P(.2, .72 - q * .1)], fill=(110, 110, 116, 255))
        d.ellipse([P(.04, .4), P(.2, .56)], outline=(90, 90, 96, 255), width=lw * 2)
        d.line([P(.18, .5), P(.36, .66)], fill=(200, 180, 140, 255), width=lw)
    elif name == "custodian":                 # guardiano con lanterna lasciato fuori (sagoma)
        d.ellipse([P(.38, .1), P(.58, .3)], fill=(214, 186, 150, 255)); d.rectangle([P(.34, .3), P(.62, .74)], fill=(60, 70, 90, 255))
        d.rectangle([P(.36, .74), P(.46, .94)], fill=(40, 44, 56, 255)); d.rectangle([P(.5, .74), P(.6, .94)], fill=(40, 44, 56, 255))
        d.rectangle([P(.68, .48), P(.8, .64)], fill=(250, 200, 80, 255), outline=(80, 70, 50, 255), width=lw)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c50[k] = m
    return m

_prev_icon_50 = fx.icon
def _icon_50(name, size, color=None):
    if isinstance(name, str):
        m = spic50(name, size)
        if m is not None: return m
    return _prev_icon_50(name, size, color)
fx.icon = _icon_50
import pon
pon.icon = _icon_50

def cover_folder50(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 50, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 050", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LE NAVI\nDEL LAGO\nDI NEMI", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "41 · 1446 · 1932 · 1944", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
