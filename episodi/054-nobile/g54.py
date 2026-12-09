# Elementi grafici del caso 054 (Umberto Nobile e il dirigibile Italia, 1928 - inchiesta 1929 - riabilitazione 1945).
# Tutto disegnato da codice: dirigibili, aerei, navi, persone e luoghi sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys, inspect
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "053-violino"))
from g53 import *
import g53, fx, pon, fi

# ---------------------------------------------------------------- mappa artica (Natural Earth, equirettangolare: schema non in scala)
pon.WB.update(lon0=-30.0, lon1=70.0, lat0=30.0, lat1=84.0, K=28.0)
pon.WPAD = 900
_src = inspect.getsource(pon.world_base).replace("world_base.png", "world_base_nob.png")
exec(_src, pon.__dict__)
_src = inspect.getsource(pon._world_raw).replace("range(-100, 51, 10)", "range(-30, 71, 10)").replace("range(-30, 61, 10)", "range(30, 85, 10)") \
    .replace('"Italy": (96, 78, 56)', '"Italy": (96, 78, 56), "Norway": (78, 70, 60)')
exec(_src, pon.__dict__)
pon._wb = None
WPL.update({"Milano": (9.19, 45.46), "Roma": (12.50, 41.90), "Stolp": (16.99, 54.46), "Stoccolma": (18.07, 59.33), "Vadsø": (29.75, 70.07),
            "Ny-Ålesund": (11.92, 78.92), "Tenda rossa": (26.0, 81.2), "Leningrado": (30.3, 59.94), "Vokhma": (45.9, 58.93), "Arcangelo": (40.5, 64.54),
            "Bjørnøya": (19.0, 74.43), "Tromsø": (18.96, 69.65), "Lauro": (14.63, 40.88), "Napoli": (14.27, 40.85), "Oslo": (10.75, 59.91),
            "Mosca": (37.62, 55.75), "Pulham": (1.23, 52.43), "Svalbard": (17.0, 78.5), "Nordaustlandet": (22.5, 79.8)})
WorldMap = pon.WorldMap

_c54 = {}
def spic54(name, size):
    k = (name, size)
    if k in _c54: return _c54[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 50)
    INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (190, 44, 38, 255); GLD = (230, 190, 60, 255)
    ENV = (196, 196, 188, 255); ENV2 = (150, 150, 146, 255); ICE = (226, 236, 244, 255); ICE2 = (180, 200, 220, 255); SEA = (40, 70, 110, 255)
    def ship(cx, cy, sc_, broken=False, fire=False):
        Q = lambda a, b: ((cx + a * sc_) * S, (cy + b * sc_) * S)
        d.ellipse([Q(-.45, -.13), Q(.45, .13)], fill=ENV, outline=INK, width=lw)
        for x in (-.25, -.05, .15): d.arc([Q(x - .06, -.13), Q(x + .06, .13)], 270, 90, fill=ENV2, width=lw)
        d.polygon([Q(.36, -.06), Q(.52, -.16), Q(.52, -.04)], fill=ENV2, outline=INK)
        d.polygon([Q(.36, .06), Q(.52, .16), Q(.52, .04)], fill=ENV2, outline=INK)
        if not broken:
            d.rounded_rectangle([Q(-.2, .13), Q(.06, .21)], S // 60, fill=(90, 80, 70, 255), outline=INK, width=lw)
            for x in (-.16, -.09, -.02): d.rectangle([Q(x, .15), Q(x + .04, .18)], fill=(240, 220, 140, 255))
            d.line([Q(.12, .13), Q(.12, .18)], fill=INK, width=lw); d.ellipse([Q(.09, .17), Q(.15, .21)], fill=(70, 70, 70, 255))
    if name == "airship":                       # dirigibile semirigido (schema generico)
        ship(.5, .48, 1.0)
    elif name == "airship_small":
        ship(.5, .5, .7)
    elif name == "airship_ice":                 # dirigibile sopra il pack
        d.polygon([P(0, .8), P(.3, .72), P(.6, .78), P(1, .7), P(1, 1), P(0, 1)], fill=ICE)
        d.line([P(.2, .86), P(.4, .9)], fill=ICE2, width=lw); d.line([P(.6, .88), P(.85, .84)], fill=ICE2, width=lw)
        ship(.5, .36, .8)
    elif name == "airship_drift":               # involucro che si allontana senza cabina (schema)
        d.polygon([P(0, .82), P(.4, .76), P(1, .8), P(1, 1), P(0, 1)], fill=ICE)
        ship(.62, .3, .6, broken=True)
        d.rectangle([P(.12, .72), P(.3, .8)], fill=(90, 80, 70, 255), outline=INK, width=lw)
        for j in range(3): d.line([P(.55 + j * .06, .44), P(.5 + j * .06, .5)], fill=INK, width=lw)
        d.text(P(.62, .55), "?", font=font(OSW, int(S * .18), 700), fill=GLD, anchor="mm")
    elif name == "mast":                        # pilone d'ormeggio con dirigibile (schema)
        d.rectangle([P(0, .86), P(1, 1)], fill=(120, 110, 96, 255))
        d.polygon([P(.14, .86), P(.22, .3), P(.28, .3), P(.36, .86)], outline=INK, fill=(0, 0, 0, 0), width=lw)
        for y in (.45, .6, .75): d.line([P(.18, y), P(.32, y)], fill=INK, width=lw)
        ship(.62, .3, .7)
    elif name == "hangar54":                    # hangar per dirigibili (schema)
        d.rectangle([P(0, .86), P(1, 1)], fill=(120, 110, 96, 255))
        d.pieslice([P(.06, .3), P(.94, 1.4)], 180, 360, fill=(140, 140, 136, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .52), P(.7, .86)], fill=(30, 28, 26, 255))
    elif name == "redtent":                     # la tenda rossa sul pack (schema)
        d.polygon([P(0, .76), P(.35, .7), P(.7, .74), P(1, .68), P(1, 1), P(0, 1)], fill=ICE)
        d.polygon([P(.28, .74), P(.5, .34), P(.72, .74)], fill=RED_, outline=INK)
        d.polygon([P(.44, .74), P(.5, .5), P(.56, .74)], fill=(110, 20, 20, 255))
        for x in (.36, .44, .56, .64): d.line([P(x, .5 + abs(x - .5) * .2), P(x + .02, .74)], fill=(150, 30, 30, 255), width=lw)
        d.line([P(.78, .74), P(.82, .3)], fill=INK, width=lw); d.line([P(.82, .3), P(.5, .34)], fill=INK, width=max(1, lw // 2))
    elif name == "floe":                        # banchisa / pack (schema)
        d.rectangle([P(0, 0), P(1, 1)], fill=SEA)
        for (x, y, r) in ((.25, .35, .22), (.65, .3, .2), (.45, .7, .26), (.85, .72, .14)):
            pts = [P(x + r * math.cos(a) * (0.8 + 0.2 * math.sin(3 * a)), y + r * math.sin(a) * (0.7 + 0.2 * math.cos(2 * a))) for a in [i * math.pi / 6 for i in range(12)]]
            d.polygon(pts, fill=ICE, outline=ICE2)
    elif name == "icebreaker":                  # rompighiaccio (schema generico)
        d.rectangle([P(0, .66), P(1, 1)], fill=SEA)
        for x in (.05, .8): d.polygon([P(x, .66), P(x + .12, .6), P(x + .2, .66)], fill=ICE)
        d.polygon([P(.08, .5), P(.86, .5), P(.94, .38), P(.78, .7), P(.16, .7)], fill=(60, 60, 64, 255), outline=INK)
        d.rectangle([P(.3, .32), P(.62, .5)], fill=(230, 226, 214, 255), outline=INK, width=lw)
        for x in (.36, .5): d.rectangle([P(x, .14), P(x + .07, .32)], fill=(30, 28, 26, 255)); d.rectangle([P(x, .14), P(x + .07, .19)], fill=RED_)
        for x in (.34, .44, .54): d.rectangle([P(x, .37), P(x + .05, .42)], fill=(90, 130, 170, 255))
    elif name == "skiplane":                    # aereo leggero con pattini (schema generico, anni '20)
        d.polygon([P(.1, .5), P(.82, .44), P(.92, .5), P(.82, .56)], fill=(80, 90, 110, 255), outline=INK)
        d.rectangle([P(.3, .34), P(.62, .38)], fill=(110, 120, 140, 255), outline=INK)
        d.line([P(.85, .38), P(.85, .62)], fill=INK, width=lw * 2)
        d.polygon([P(.08, .42), P(.16, .42), P(.16, .52), P(.1, .52)], fill=(80, 90, 110, 255))
        for x in (.42, .62): d.line([P(x, .55), P(x - .03, .74)], fill=INK, width=lw)
        d.rounded_rectangle([P(.28, .73), P(.7, .77)], S // 80, fill=(200, 200, 200, 255), outline=INK)
        d.rectangle([P(.48, .44), P(.56, .48)], fill=(200, 220, 240, 255))
    elif name == "seaplane":                    # idrovolante (schema generico)
        d.rectangle([P(0, .78), P(1, 1)], fill=SEA)
        d.polygon([P(.12, .56), P(.84, .5), P(.92, .56), P(.84, .62)], fill=(150, 150, 140, 255), outline=INK)
        d.rectangle([P(.1, .38), P(.9, .43)], fill=(180, 180, 170, 255), outline=INK)
        for x in (.32, .62): d.ellipse([P(x - .05, .3), P(x + .05, .4)], fill=(70, 70, 70, 255))
        d.polygon([P(.2, .7), P(.7, .7), P(.66, .78), P(.24, .78)], fill=(120, 120, 110, 255), outline=INK)
        d.line([P(.4, .6), P(.4, .7)], fill=INK, width=lw)
    elif name == "sosradio":                    # radio da campo con segnale SOS (schema)
        d.rounded_rectangle([P(.16, .4), P(.84, .86)], S // 30, fill=(90, 70, 50, 255), outline=INK, width=lw)
        d.rectangle([P(.24, .48), P(.56, .62)], fill=(230, 220, 180, 255)); d.ellipse([P(.62, .5), P(.76, .64)], fill=(30, 28, 26, 255))
        d.line([P(.7, .4), P(.82, .08)], fill=INK, width=lw)
        for r in (.08, .14, .2): d.arc([P(.82 - r, .08 - r), P(.82 + r, .08 + r)], 200, 340, fill=GLD, width=lw)
        d.text(P(.4, .74), "SOS", font=font(OSW, int(S * .12), 700), fill=GLD, anchor="mm")
    elif name == "hamradio":                    # radioamatore in casa (schema)
        d.rectangle([P(.06, .62), P(.94, .68)], fill=(110, 70, 40, 255))
        d.rectangle([P(.12, .4), P(.5, .62)], fill=(70, 60, 50, 255), outline=INK, width=lw)
        for x in (.18, .28, .38): d.ellipse([P(x, .48), P(x + .07, .55)], fill=GLD)
        d.ellipse([P(.62, .2), P(.78, .36)], fill=(220, 200, 170, 255)); d.rectangle([P(.6, .36), P(.8, .62)], fill=(60, 80, 110, 255))
        d.arc([P(.58, .16), P(.82, .4)], 180, 360, fill=INK, width=lw * 2)
        d.text(P(.3, .3), "· · · — — — · · ·", font=font(OSW, int(S * .06), 700), fill=GLD, anchor="mm")
    elif name == "terrier":                     # cagnolina (sagoma generica)
        d.ellipse([P(.22, .42), P(.7, .66)], fill=(240, 236, 226, 255), outline=INK, width=lw)
        d.ellipse([P(.6, .28), P(.84, .5)], fill=(240, 236, 226, 255), outline=INK, width=lw)
        d.polygon([P(.64, .3), P(.66, .18), P(.72, .3)], fill=(90, 70, 50, 255)); d.polygon([P(.74, .3), P(.78, .18), P(.8, .32)], fill=(90, 70, 50, 255))
        d.ellipse([P(.74, .36), P(.77, .39)], fill=INK); d.ellipse([P(.82, .4), P(.86, .44)], fill=INK)
        d.ellipse([P(.3, .44), P(.44, .56)], fill=(90, 70, 50, 255))
        for x in (.28, .38, .54, .64): d.rectangle([P(x, .62), P(x + .05, .8)], fill=(240, 236, 226, 255), outline=INK)
        d.line([P(.23, .5), P(.12, .36)], fill=INK, width=lw * 2)
    elif name == "commission":                  # commissione d'inchiesta: tavolo con sagome (schema)
        for j in range(5):
            x = .14 + j * .18
            d.ellipse([P(x - .05, .24), P(x + .05, .36)], fill=(220, 200, 170, 255)); d.rectangle([P(x - .07, .36), P(x + .07, .56)], fill=(40, 44, 60, 255))
        d.rectangle([P(.02, .54), P(.98, .64)], fill=(110, 70, 40, 255), outline=INK, width=lw); d.rectangle([P(.06, .64), P(.94, .84)], fill=(90, 56, 32, 255))
        d.rectangle([P(.42, .48), P(.58, .55)], fill=PAP)
    elif name == "polecross":                   # croce di legno e bandiera generica sul pack (schema)
        d.polygon([P(0, .78), P(.5, .72), P(1, .78), P(1, 1), P(0, 1)], fill=ICE)
        d.rectangle([P(.46, .24), P(.52, .8)], fill=(130, 90, 50, 255)); d.rectangle([P(.34, .36), P(.64, .42)], fill=(130, 90, 50, 255))
        d.line([P(.76, .8), P(.76, .3)], fill=INK, width=lw); d.rectangle([P(.76, .3), P(.94, .42)], fill=(200, 200, 200, 255), outline=INK)
        d.text(P(.5, .9), "90° N", font=font(OSW, int(S * .09), 700), fill=(40, 60, 90, 255), anchor="mm")
    elif name == "pole":                        # schema del Polo Nord (cerchi di latitudine)
        d.ellipse([P(.06, .06), P(.94, .94)], fill=(30, 50, 80, 255), outline=ICE2, width=lw)
        for r in (.3, .18): d.ellipse([P(.5 - r, .5 - r), P(.5 + r, .5 + r)], outline=ICE2, width=lw)
        for a in range(0, 360, 45): d.line([P(.5, .5), P(.5 + .44 * math.cos(math.radians(a)), .5 + .44 * math.sin(math.radians(a)))], fill=(60, 80, 110, 255), width=lw)
        d.ellipse([P(.46, .46), P(.54, .54)], fill=RED_)
        d.text(P(.5, .62), "POLO", font=font(OSW, int(S * .08), 700), fill=ICE, anchor="mm")
    elif name == "hydrogen":                    # bombole di gas (schema)
        for j in range(5):
            x = .14 + j * .16
            d.rounded_rectangle([P(x, .3), P(x + .12, .86)], S // 30, fill=(70, 110, 90, 255), outline=INK, width=lw)
            d.rectangle([P(x + .04, .22), P(x + .08, .3)], fill=(150, 150, 150, 255))
        d.text(P(.5, .14), "H2", font=font(OSW, int(S * .1), 700), fill=GLD, anchor="mm")
    elif name == "uniform":                     # divisa con gradi (sagoma)
        d.ellipse([P(.38, .08), P(.62, .32)], fill=(220, 200, 170, 255))
        d.polygon([P(.2, .4), P(.8, .4), P(.86, .94), P(.14, .94)], fill=(50, 56, 70, 255), outline=INK)
        d.rectangle([P(.2, .36), P(.36, .42)], fill=GLD); d.rectangle([P(.64, .36), P(.8, .42)], fill=GLD)
        d.ellipse([P(.6, .5), P(.68, .58)], fill=GLD)
        d.polygon([P(.34, .1), P(.66, .1), P(.7, .02), P(.3, .02)], fill=(50, 56, 70, 255))
    elif name == "uniform_x":                   # gradi tolti: dimissioni
        d.ellipse([P(.38, .08), P(.62, .32)], fill=(220, 200, 170, 255))
        d.polygon([P(.2, .4), P(.8, .4), P(.86, .94), P(.14, .94)], fill=(80, 80, 84, 255), outline=INK)
        d.rectangle([P(.2, .36), P(.36, .42)], outline=GLD, width=lw); d.rectangle([P(.64, .36), P(.8, .42)], outline=GLD, width=lw)
        d.line([P(.1, .1), P(.9, .9)], fill=RED_, width=lw * 3)
    elif name == "sledgeman":                   # tre sagome che camminano sul ghiaccio (schema)
        d.polygon([P(0, .78), P(.5, .74), P(1, .8), P(1, 1), P(0, 1)], fill=ICE)
        for j, x in enumerate((.25, .5, .75)):
            d.ellipse([P(x - .05, .36), P(x + .05, .46)], fill=(60, 60, 64, 255)); d.polygon([P(x - .07, .46), P(x + .07, .46), P(x + .05, .66), P(x - .05, .66)], fill=(60, 60, 64, 255))
            d.line([P(x - .03, .66), P(x - .06, .78)], fill=(60, 60, 64, 255), width=lw * 2); d.line([P(x + .03, .66), P(x + .06, .78)], fill=(60, 60, 64, 255), width=lw * 2)
        d.line([P(.05, .9), P(.95, .9)], fill=ICE2, width=lw)
    elif name == "lifebuoy":                    # soccorsi (salvagente generico)
        d.ellipse([P(.12, .12), P(.88, .88)], fill=(240, 240, 236, 255), outline=INK, width=lw)
        d.ellipse([P(.32, .32), P(.68, .68)], fill=(0, 0, 0, 0), outline=INK, width=lw)
        for a in (45, 135, 225, 315): d.pieslice([P(.12, .12), P(.88, .88)], a - 15, a + 15, fill=RED_)
        d.ellipse([P(.32, .32), P(.68, .68)], fill=(0, 0, 0, 0))
    elif name == "parachute":                   # paracadute (schema)
        d.pieslice([P(.1, .08), P(.9, .7)], 180, 360, fill=(220, 220, 214, 255), outline=INK, width=lw)
        for x in (.1, .3, .5, .7, .9): d.line([P(x, .39), P(.5, .8)], fill=INK, width=max(1, lw // 2))
        d.rectangle([P(.46, .78), P(.54, .9)], fill=(60, 60, 64, 255))
    elif name == "rail":                        # ferrovie (locomotiva schema anni '10)
        d.rectangle([P(0, .82), P(1, .86)], fill=(90, 90, 90, 255))
        d.rectangle([P(.14, .44), P(.66, .74)], fill=(110, 110, 120, 255)); d.rectangle([P(.62, .3), P(.86, .74)], fill=(150, 60, 50, 255))
        d.rectangle([P(.2, .3), P(.28, .44)], fill=(110, 110, 120, 255))
        for x in (.24, .44, .7): d.ellipse([P(x - .07, .7), P(x + .07, .84)], fill=(20, 20, 20, 255), outline=(150, 150, 150, 255), width=lw)
    elif name == "constitution":                # documento della Costituente (ricostruzione generica)
        d.rectangle([P(.2, .08), P(.8, .92)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .2), "ASSEMBLEA", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
        d.text(P(.5, .3), "COSTITUENTE", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
        for r in range(6): d.line([P(.28, .42 + r * .07), P(.72, .42 + r * .07)], fill=(150, 140, 120, 255), width=lw)
        d.text(P(.5, .86), "1946-1948", font=font(OSW, int(S * .06), 700), fill=RED_, anchor="mm")
    elif name == "report30":                    # relazione della commissione (ricostruzione generica)
        d.rectangle([P(.18, .06), P(.82, .94)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "RELAZIONE", font=font(OSW, int(S * .08), 700), fill=INK, anchor="mm")
        for r in range(7): d.line([P(.26, .3 + r * .07), P(.74, .3 + r * .07)], fill=(150, 140, 120, 255), width=lw)
        d.ellipse([P(.54, .76), P(.76, .92)], outline=RED_, width=lw * 2)
    elif name == "report45":                    # nuova commissione 1945 (ricostruzione generica)
        d.rectangle([P(.18, .06), P(.82, .94)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "1945", font=font(OSW, int(S * .1), 700), fill=INK, anchor="mm")
        for r in range(5): d.line([P(.26, .32 + r * .07), P(.74, .32 + r * .07)], fill=(150, 140, 120, 255), width=lw)
        d.line([P(.34, .78), P(.46, .88), P(.7, .66)], fill=(40, 140, 60, 255), width=lw * 3)
    elif name == "scale54":                     # bilancia della giustizia (schema)
        d.line([P(.5, .14), P(.5, .86)], fill=GLD, width=lw * 2); d.line([P(.16, .3), P(.84, .3)], fill=GLD, width=lw * 2)
        for x in (.2, .8):
            d.line([P(x, .3), P(x - .1, .56)], fill=GLD, width=lw); d.line([P(x, .3), P(x + .1, .56)], fill=GLD, width=lw)
            d.chord([P(x - .14, .46), P(x + .14, .66)], 0, 180, fill=GLD)
        d.rectangle([P(.34, .86), P(.66, .92)], fill=GLD)
    elif name == "sleepbag":                    # sacco a pelo (schema)
        d.polygon([P(0, .8), P(1, .76), P(1, 1), P(0, 1)], fill=ICE)
        d.rounded_rectangle([P(.12, .54), P(.88, .78)], S // 10, fill=(70, 90, 60, 255), outline=INK, width=lw)
        d.ellipse([P(.12, .52), P(.3, .74)], fill=(220, 200, 170, 255))
    elif name == "food":                        # razioni (schema)
        for j in range(3):
            x = .14 + j * .26
            d.rectangle([P(x, .44), P(x + .2, .78)], fill=(170, 130, 70, 255), outline=INK, width=lw)
            d.rectangle([P(x, .44), P(x + .2, .52)], fill=(120, 90, 50, 255))
        d.text(P(.5, .3), "300 g", font=font(OSW, int(S * .12), 700), fill=GLD, anchor="mm")
    elif name == "film54":                      # bobina di un film (schema)
        d.ellipse([P(.12, .12), P(.88, .88)], fill=(40, 40, 44, 255), outline=(150, 150, 150, 255), width=lw)
        for a in range(0, 360, 60): d.ellipse([P(.5 + .22 * math.cos(math.radians(a)) - .08, .5 + .22 * math.sin(math.radians(a)) - .08), P(.5 + .22 * math.cos(math.radians(a)) + .08, .5 + .22 * math.sin(math.radians(a)) + .08)], fill=(14, 14, 16, 255))
        d.ellipse([P(.45, .45), P(.55, .55)], fill=(180, 180, 180, 255))
    elif name == "university":                  # università (schema)
        d.polygon([P(.06, .34), P(.5, .1), P(.94, .34)], fill=(200, 190, 170, 255))
        for k_ in range(5): d.rectangle([P(.14 + k_ * .16, .36), P(.22 + k_ * .16, .82)], fill=(220, 212, 194, 255))
        d.rectangle([P(.04, .82), P(.96, .92)], fill=(200, 190, 170, 255))
        d.text(P(.5, .27), "UNIVERSITÀ", font=font(OSW, int(S * .06), 700), fill=INK, anchor="mm")
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c54[k] = m
    return m

_prev_icon_54 = fx.icon
def _icon_54(name, size, color=None):
    if isinstance(name, str):
        m = spic54(name, size)
        if m is not None: return m
    return _prev_icon_54(name, size, color)
fx.icon = _icon_54
pon.icon = _icon_54

def cover_folder54(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 54, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 054", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "LA TENDA\nROSSA", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "25.5.1928 · 1929 · 1945", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
