# Elementi grafici del caso 075 (l'evasione da Alcatraz dell'11-12 giugno 1962).
# Tutto disegnato da codice: luoghi, oggetti e persone sono SCHEMI stilizzati. Nessuna foto, nessun documento originale.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "074-poyais"))
sys.path.insert(0, os.path.join(HERE, "..", "073-urlo"))
sys.path.insert(0, os.path.join(HERE, "..", "042-cupido"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from g74 import *
import g74, g73, g72, g71, g70, g69, g68, fx, fi
from cup import follow_card

WPL.update({"San Francisco": (-122.42, 37.775), "Alcatraz": (-122.423, 37.827), "Angel Island": (-122.432, 37.861), "Golden Gate": (-122.478, 37.819),
            "Cronkhite Beach": (-122.54, 37.832), "Sausalito": (-122.485, 37.859), "Fort Point": (-122.477, 37.8106), "Marina Green": (-122.44, 37.806),
            "Horseshoe Bay": (-122.478, 37.832), "Tiburon": (-122.456, 37.873),
            "Washington": (-77.04, 38.9), "Atlanta": (-84.39, 33.75), "Leavenworth": (-94.92, 39.31), "Columbia (Alabama)": (-85.16, 31.29),
            "Ruskin": (-82.43, 27.72), "Donalsonville": (-84.88, 31.04), "Brasile": (-47.9, -15.8), "Rio de Janeiro": (-43.2, -22.9), "Marion": (-88.93, 37.73)})

_c75 = {}
INK = (24, 22, 20, 255); RD = (200, 50, 40, 255); GD = (226, 182, 60, 255); PAP = (236, 226, 200, 255); GRY = (120, 120, 126, 255)
SEA = (40, 80, 130, 255); SEAD = (26, 52, 92, 255); ROCK = (120, 108, 92, 255); CONC = (190, 184, 170, 255); YEL = (214, 176, 60, 255)
SKIN = (214, 178, 150, 255); HAIR = (70, 50, 36, 255); NIGHT = (22, 28, 48, 255)

def _cellhouse(d, P, lw, x0, y0, x1, y1):
    d.rectangle([P(x0, y0), P(x1, y1)], fill=CONC, outline=INK, width=lw)
    n = 7
    for j in range(n):
        x = x0 + (x1 - x0) * (j + .5) / n
        d.rectangle([P(x - .012, y0 + .03), P(x + .012, y1 - .03)], fill=(70, 80, 96, 255))

def spic75(name, size):
    k = (name, size)
    if k in _c75: return _c75[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 90)
    f = lambda r, w=700: font(OSW, int(S * r), w)
    ft = lambda r: font(TYPE, int(S * r))
    fs = lambda r: font(SERIF, int(S * r), 700)
    lab = None
    if name in ("rock75", "rock75_nl", "rock75_night"):   # l'isola: scogliera, edificio delle celle, faro, acqua
        night = name == "rock75_night"
        if night: d.rectangle([P(.02, .06), P(.98, .86)], fill=NIGHT)
        d.rectangle([P(.02, .66), P(.98, .86)], fill=(SEAD if night else SEA))
        for j in range(6): d.line([P(.06 + j * .15, .76), P(.14 + j * .15, .76)], fill=(120, 150, 190, 255), width=lw)
        d.polygon([P(.08, .68), P(.2, .5), P(.4, .44), P(.7, .44), P(.86, .52), P(.94, .68)], fill=ROCK, outline=INK)
        _cellhouse(d, P, lw, .3, .3, .7, .46)
        d.rectangle([P(.76, .2), P(.8, .46)], fill=PAP, outline=INK, width=lw)
        d.polygon([P(.75, .2), P(.78, .14), P(.81, .2)], fill=INK)
        d.ellipse([P(.765, .16), P(.795, .2)], fill=GD)
        d.rectangle([P(.16, .42), P(.26, .52)], fill=(160, 150, 130, 255), outline=INK, width=lw)
        if night:
            d.polygon([P(.78, .17), P(.2, .06), P(.2, .14)], fill=(240, 230, 160, 80))
            d.ellipse([P(.86, .1), P(.92, .16)], fill=PAP)
        if name == "rock75": lab = "ALCATRAZ · SCHEMA"
        elif night: lab = "LA NOTTE · SCHEMA"
    elif name == "cell75":                                   # la cella: letto, lavandino, griglia di ventilazione
        d.rectangle([P(.1, .08), P(.9, .82)], fill=(150, 148, 140, 255), outline=INK, width=lw)
        d.rectangle([P(.12, .5), P(.6, .62)], fill=(120, 100, 80, 255), outline=INK, width=lw)
        d.rectangle([P(.14, .46), P(.26, .52)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.66, .44), P(.84, .52)], fill=PAP, outline=INK, width=lw)
        d.rectangle([P(.68, .6), P(.82, .74)], fill=(90, 90, 96, 255), outline=INK, width=lw)
        for j in range(5): d.line([P(.69, .62 + j * .025), P(.81, .62 + j * .025)], fill=(40, 40, 44, 255), width=lw)
        for j in range(8): d.line([P(.1 + j * .114, .08), P(.1 + j * .114, .82)], fill=(60, 64, 72, 200), width=lw * 2) if j in (0, 7) else None
        d.text(P(.75, .79), "GRIGLIA", font=f(.04), fill=PAP, anchor="mm")
        lab = "LA CELLA · SCHEMA"
    elif name in ("dummy75", "dummy75_nl"):                  # la testa finta nel letto
        d.rectangle([P(.06, .5), P(.94, .74)], fill=(120, 100, 80, 255), outline=INK, width=lw)
        d.polygon([P(.36, .5), P(.92, .5), P(.92, .64), P(.36, .66)], fill=(110, 116, 130, 255), outline=INK)
        d.rectangle([P(.1, .44), P(.34, .54)], fill=PAP, outline=INK, width=lw)
        d.ellipse([P(.13, .26), P(.33, .5)], fill=SKIN, outline=INK, width=lw)
        d.chord([P(.12, .22), P(.34, .44)], 180, 360, fill=HAIR)
        d.line([P(.18, .4), P(.22, .4)], fill=INK, width=lw)
        if name == "dummy75": lab = "LA TESTA FINTA · SCHEMA"
    elif name == "vent75":                                   # griglia con fori ravvicinati intorno
        d.rectangle([P(.12, .12), P(.88, .78)], fill=(150, 148, 140, 255), outline=INK, width=lw)
        d.rectangle([P(.3, .28), P(.7, .62)], fill=(90, 90, 96, 255), outline=INK, width=lw)
        for j in range(6): d.line([P(.32, .31 + j * .055), P(.68, .31 + j * .055)], fill=(40, 40, 44, 255), width=lw)
        for t in range(40):
            u = t / 40
            if u < .25: x, y = .26 + u * 4 * .48, .24
            elif u < .5: x, y = .74, .24 + (u - .25) * 4 * .42
            elif u < .75: x, y = .74 - (u - .5) * 4 * .48, .66
            else: x, y = .26, .66 - (u - .75) * 4 * .42
            d.ellipse([P(x - .008, y - .008), P(x + .008, y + .008)], fill=INK)
        lab = "I FORI INTORNO ALLA GRIGLIA · SCHEMA"
    elif name == "spoon75":                                  # cucchiaio
        d.ellipse([P(.36, .12), P(.64, .42)], fill=(190, 194, 200, 255), outline=INK, width=lw)
        d.polygon([P(.48, .4), P(.52, .4), P(.55, .88), P(.45, .88)], fill=(190, 194, 200, 255), outline=INK)
        lab = "CUCCHIAI DELLA MENSA"
    elif name == "raincoat75":                               # impermeabile
        d.polygon([P(.36, .14), P(.64, .14), P(.8, .3), P(.86, .7), P(.72, .72), P(.7, .88), P(.3, .88), P(.28, .72), P(.14, .7), P(.2, .3)], fill=YEL, outline=INK)
        d.line([P(.5, .2), P(.5, .88)], fill=INK, width=lw)
        for y in (.36, .5, .64, .78): d.ellipse([P(.53, y - .012), P(.555, y + .012)], fill=INK)
        lab = "IMPERMEABILI · OLTRE 50"
    elif name in ("raft75", "raft75_nl"):                    # zattera di impermeabili
        d.rectangle([P(.02, .6), P(.98, .86)], fill=SEA)
        d.rounded_rectangle([P(.1, .42), P(.9, .66)], radius=int(S * .1), fill=YEL, outline=INK, width=lw * 2)
        d.rounded_rectangle([P(.18, .48), P(.82, .6)], radius=int(S * .05), fill=(180, 146, 50, 255), outline=INK, width=lw)
        for x in (.32, .5, .68): d.line([P(x, .43), P(x, .65)], fill=INK, width=lw)
        d.line([P(.6, .3), P(.78, .62)], fill=(150, 110, 70, 255), width=lw * 3)
        d.ellipse([P(.74, .56), P(.84, .68)], fill=(150, 110, 70, 255))
        if name == "raft75": lab = "LA ZATTERA · 1,8 x 4,3 m · SCHEMA"
    elif name == "vest75":                                   # giubbotto di salvataggio fatto a mano
        d.polygon([P(.28, .16), P(.44, .16), P(.5, .3), P(.56, .16), P(.72, .16), P(.76, .84), P(.24, .84)], fill=YEL, outline=INK)
        for y in (.4, .55, .7): d.line([P(.26, y), P(.74, y)], fill=INK, width=lw)
        lab = "GIUBBOTTO · RICOSTRUZIONE"
    elif name == "paddle75":                                 # pagaia di legno
        d.line([P(.2, .2), P(.66, .66)], fill=(150, 110, 70, 255), width=lw * 4)
        d.polygon([P(.6, .6), P(.74, .56), P(.86, .74), P(.82, .86), P(.64, .8)], fill=(150, 110, 70, 255), outline=INK)
        for x, y in ((.3, .3), (.4, .4)): d.ellipse([P(x - .015, y - .015), P(x + .015, y + .015)], fill=GD)
        lab = "PAGAIA · BULLONI IN OTTONE"
    elif name == "concertina75":                             # piccola fisarmonica
        d.rectangle([P(.12, .34), P(.28, .7)], fill=(120, 40, 40, 255), outline=INK, width=lw)
        d.rectangle([P(.72, .34), P(.88, .7)], fill=(120, 40, 40, 255), outline=INK, width=lw)
        for j in range(9):
            x = .28 + j * .049
            d.polygon([P(x, .34), P(x + .025, .3), P(x + .049, .34), P(x + .049, .7), P(x + .025, .74), P(x, .7)], fill=(220, 210, 190, 255), outline=INK)
        lab = "LA FISARMONICA"
    elif name == "roof75":                                   # il tetto e il ventilatore
        d.rectangle([P(.02, .06), P(.98, .86)], fill=NIGHT)
        d.rectangle([P(.06, .56), P(.94, .7)], fill=CONC, outline=INK, width=lw)
        d.rectangle([P(.4, .38), P(.6, .56)], fill=(110, 110, 116, 255), outline=INK, width=lw)
        d.polygon([P(.36, .38), P(.5, .28), P(.64, .38)], fill=(90, 90, 96, 255), outline=INK)
        d.ellipse([P(.8, .12), P(.88, .2)], fill=PAP)
        d.line([P(.9, .56), P(.9, .86)], fill=(90, 90, 96, 255), width=lw * 3)
        lab = "IL TETTO · IL VENTILATORE · SCHEMA"
    elif name == "letters75":                                # pacchetto di lettere sigillato nella gomma
        d.rounded_rectangle([P(.16, .26), P(.84, .72)], radius=int(S * .05), fill=(60, 60, 64, 255), outline=INK, width=lw)
        for j in range(3): d.rectangle([P(.24 + j * .03, .34 + j * .03), P(.66 + j * .03, .56 + j * .03)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .82), "LETTERE · SIGILLATE", font=f(.055), fill=PAP, anchor="mm")
        lab = None
    elif name == "wanted75":                                 # avviso di ricerca con sagome (nessun volto reale)
        d.rectangle([P(.12, .06), P(.88, .86)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .15), "RICERCATI", font=f(.09), fill=RD, anchor="mm")
        for j in range(3):
            x = .26 + j * .24
            d.ellipse([P(x - .06, .28), P(x + .06, .42)], fill=GRY)
            d.pieslice([P(x - .1, .42), P(x + .1, .62)], 180, 360, fill=GRY)
        for j in range(3): d.line([P(.2, .68 + j * .05), P(.8, .68 + j * .05)], fill=GRY, width=lw)
        lab = "AVVISO · SAGOME · RICOSTRUZIONE"
    elif name == "photo75":                                  # fotografia con due sagome (contestata)
        d.rectangle([P(.12, .14), P(.88, .76)], fill=(250, 246, 236, 255), outline=INK, width=lw)
        d.rectangle([P(.17, .19), P(.83, .66)], fill=(150, 140, 120, 255))
        for x in (.38, .62):
            d.ellipse([P(x - .06, .28), P(x + .06, .42)], fill=(80, 70, 60, 255))
            d.pieslice([P(x - .11, .42), P(x + .11, .7)], 180, 360, fill=(80, 70, 60, 255))
        d.text(P(.5, .71), "«1975»?", font=ft(.045), fill=INK, anchor="mm")
        d.text(P(.5, .5), "?", font=f(.2), fill=RD, anchor="mm")
        lab = "LA FOTO CONTESTATA · SAGOME"
    elif name == "letter2013_75":                            # lettera del 2013 (ricostruzione, testo non originale)
        d.rectangle([P(.2, .08), P(.8, .84)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .17), "«MI CHIAMO", font=ft(.05), fill=INK, anchor="mm")
        d.text(P(.5, .24), "JOHN ANGLIN»", font=ft(.05), fill=INK, anchor="mm")
        for j in range(8): d.line([P(.28, .34 + j * .055), P(.72 - (j % 3) * .05, .34 + j * .055)], fill=GRY, width=lw)
        d.text(P(.5, .93), "LETTERA DEL 2013 · RICOSTRUZIONE", font=f(.05), fill=PAP, anchor="mm")
    elif name == "boat75":                                   # barca bianca senza luci, di notte
        d.rectangle([P(.02, .1), P(.98, .86)], fill=NIGHT)
        d.rectangle([P(.02, .6), P(.98, .86)], fill=SEAD)
        d.polygon([P(.24, .52), P(.78, .52), P(.7, .64), P(.3, .64)], fill=PAP, outline=INK)
        d.rectangle([P(.42, .42), P(.6, .52)], fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .3), "?", font=f(.14), fill=GD, anchor="mm")
        lab = "UNA BARCA SENZA LUCI · SCHEMA"
    elif name == "counts75":                                 # le conte: 12 al giorno
        d.ellipse([P(.1, .14), P(.58, .62)], fill=PAP, outline=INK, width=lw * 2)
        d.line([P(.34, .38), P(.34, .2)], fill=INK, width=lw * 2); d.line([P(.34, .38), P(.48, .42)], fill=INK, width=lw * 2)
        d.rectangle([P(.6, .2), P(.92, .8)], fill=PAP, outline=INK, width=lw)
        for j in range(6):
            y = .28 + j * .085
            d.line([P(.64, y), P(.68, y + .03), P(.74, y - .03)], fill=(40, 120, 60, 255), width=lw)
            d.line([P(.77, y), P(.88, y)], fill=GRY, width=lw)
        d.text(P(.34, .76), "12", font=f(.16), fill=RD, anchor="mm")
        lab = "LE CONTE · 12 AL GIORNO"
    elif name == "barber75":                                 # forbici e capelli
        for a in (-25, 25):
            r = math.radians(a)
            d.line([P(.5, .5), P(.5 + .36 * math.cos(r - math.pi / 2), .5 + .36 * math.sin(r - math.pi / 2))], fill=(170, 174, 180, 255), width=lw * 3)
        for x in (.36, .64): d.ellipse([P(x - .08, .56), P(x + .08, .72)], outline=INK, width=lw * 2)
        for j in range(7): d.arc([P(.1 + j * .1, .78), P(.2 + j * .1, .9)], 180, 330, fill=HAIR, width=lw)
        lab = "CAPELLI DAL BARBIERE"
    elif name == "fence75":                                  # recinzione con filo spinato
        d.rectangle([P(.02, .78), P(.98, .86)], fill=ROCK)
        for j in range(6): d.line([P(.08 + j * .17, .2), P(.08 + j * .17, .8)], fill=(90, 90, 96, 255), width=lw * 2)
        for y in (.3, .45, .6, .74): d.line([P(.06, y), P(.94, y)], fill=(130, 130, 136, 255), width=lw)
        for j in range(18): d.line([P(.06 + j * .05, .2), P(.09 + j * .05, .24)], fill=INK, width=lw)
        lab = "LE RECINZIONI · SCHEMA"
    elif name == "cost75":                                   # costo giornaliero per detenuto, 1959
        d.rectangle([P(.12, .5), P(.38, .82)], fill=(90, 110, 160, 255), outline=INK, width=lw)
        d.rectangle([P(.56, .14), P(.82, .82)], fill=RD, outline=INK, width=lw)
        d.text(P(.25, .42), "$3,00", font=f(.08), fill=PAP, anchor="mm"); d.text(P(.69, .07), "$10,10", font=f(.08), fill=PAP, anchor="mm")
        d.text(P(.25, .9), "ATLANTA", font=f(.05), fill=PAP, anchor="mm"); d.text(P(.69, .9), "ALCATRAZ", font=f(.05), fill=PAP, anchor="mm")
    elif name == "clapper75":                                # ciak
        d.rectangle([P(.14, .36), P(.86, .82)], fill=(30, 30, 34, 255), outline=PAP, width=lw)
        d.polygon([P(.14, .2), P(.84, .1), P(.86, .26), P(.16, .36)], fill=(30, 30, 34, 255), outline=PAP)
        for j in range(5): d.line([P(.22 + j * .13, .2 - j * .02), P(.3 + j * .13, .32 - j * .02)], fill=PAP, width=lw * 2)
        d.text(P(.5, .58), "1979", font=f(.12), fill=PAP, anchor="mm")
        lab = "IL FILM DEL 1979"
    elif name == "ferry75":                                  # traghetto dei visitatori
        d.rectangle([P(.02, .62), P(.98, .86)], fill=SEA)
        d.polygon([P(.12, .52), P(.88, .52), P(.8, .66), P(.2, .66)], fill=PAP, outline=INK)
        d.rectangle([P(.3, .4), P(.7, .52)], fill=(200, 200, 206, 255), outline=INK, width=lw)
        for j in range(6): d.ellipse([P(.33 + j * .062, .43), P(.37 + j * .062, .48)], fill=SEA)
        lab = "OGGI: I VISITATORI"
    elif name == "tide75":                                   # correnti di marea (schema)
        d.rectangle([P(.04, .1), P(.96, .84)], fill=SEA, outline=INK, width=lw)
        for r in range(4):
            for c in range(5):
                x, y = .12 + c * .18, .2 + r * .17
                d.line([P(x, y), P(x + .12, y + .03)], fill=PAP, width=lw * 2)
                d.polygon([P(x + .12, y + .03), P(x + .09, y), P(x + .085, y + .05)], fill=PAP)
        d.ellipse([P(.44, .4), P(.56, .52)], fill=ROCK, outline=INK, width=lw)
        lab = "LE CORRENTI · SCHEMA"
    elif name == "thermo75":                                 # termometro acqua fredda
        d.rounded_rectangle([P(.42, .08), P(.58, .74)], radius=int(S * .08), fill=PAP, outline=INK, width=lw)
        d.ellipse([P(.36, .66), P(.64, .92)], fill=(60, 110, 190, 255), outline=INK, width=lw)
        d.rectangle([P(.47, .44), P(.53, .74)], fill=(60, 110, 190, 255))
        d.text(P(.76, .44), "10-13 °C", font=f(.07), fill=PAP, anchor="mm")
        lab = "L'ACQUA DELLA BAIA"
    elif name == "magazine75":                               # rivista
        d.rectangle([P(.22, .1), P(.78, .84)], fill=(200, 60, 50, 255), outline=INK, width=lw)
        d.text(P(.5, .2), "MAGAZINE", font=f(.07), fill=PAP, anchor="mm")
        d.rectangle([P(.3, .3), P(.7, .62)], fill=PAP)
        for j in range(3): d.line([P(.3, .7 + j * .04), P(.7, .7 + j * .04)], fill=PAP, width=lw)
        lab = "LE RIVISTE"
    elif name == "saw75":                                    # lame di seghetto
        for j in range(3):
            y = .3 + j * .18
            d.rectangle([P(.14, y), P(.86, y + .07)], fill=(170, 174, 180, 255), outline=INK, width=lw)
            for k_ in range(14): d.polygon([P(.15 + k_ * .05, y + .07), P(.175 + k_ * .05, y + .11), P(.2 + k_ * .05, y + .07)], fill=(150, 154, 160, 255))
        lab = "LAME DI SEGHETTO"
    elif name == "siren75":                                  # sirena d'allarme
        d.rectangle([P(.3, .66), P(.7, .76)], fill=(90, 90, 96, 255), outline=INK, width=lw)
        d.chord([P(.34, .3), P(.66, .9)], 180, 360, fill=RD, outline=INK, width=lw)
        d.ellipse([P(.44, .4), P(.52, .48)], fill=(250, 200, 200, 255))
        for r in (.26, .34):
            d.arc([P(.5 - r, .6 - r), P(.5 + r, .6 + r)], 200, 250, fill=GD, width=lw * 2)
            d.arc([P(.5 - r, .6 - r), P(.5 + r, .6 + r)], 290, 340, fill=GD, width=lw * 2)
        lab = "L'ALLARME"
    elif name == "question75":
        d.ellipse([P(.18, .12), P(.82, .76)], fill=(40, 44, 54, 255), outline=GD, width=lw * 3)
        d.text(P(.5, .46), "?", font=f(.4), fill=GD, anchor="mm")
    else:
        return None
    if lab: d.text(P(.5, .95), lab, font=f(.05 if len(lab) < 26 else .04), fill=PAP, anchor="mm")
    out = im.resize((size, size), Image.LANCZOS)
    _c75[k] = out
    return out

_prev_icon_75 = fx.icon
def _icon_75(name, size, color=None):
    if isinstance(name, str):
        m = spic75(name, size)
        if m is not None: return m
    return _prev_icon_75(name, size, color)
fx.icon = _icon_75
for _m in (g74, g73, g72, g71, g70, g69, g68):
    try: _m.fx.icon = _icon_75
    except Exception: pass

def cover_folder75(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 75, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 075", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "SPARITI DA\nALCATRAZ", font=font(SERIF, int(w * 0.08), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "SAN FRANCISCO · 1962", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
