# Elementi grafici del caso 055 (i quattro cavalli di San Marco: Costantinopoli - Venezia 1204 - Parigi 1797 - Venezia 1815 - museo 1982).
# Tutto disegnato da codice: cavalli, basilica, navi, archi e persone sono SCHEMI stilizzati, non riproduzioni. Nessuna foto, nessun logo.
import math, os, sys, ast
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "054-nobile"))
from g54 import *
import g54, fx, pon, fi

# ---------------------------------------------------------------- mappa Europa-Mediterraneo (Natural Earth, equirettangolare: schema non in scala)
pon.WB.update(lon0=-12.0, lon1=46.0, lat0=28.0, lat1=58.0, K=40.0)
pon.WPAD = 900
_psrc = open(pon.__file__).read(); _tree = ast.parse(_psrc)
for _n in _tree.body:
    if isinstance(_n, ast.FunctionDef) and _n.name in ("world_base", "_world_raw"):
        _s = ast.get_source_segment(_psrc, _n).replace("world_base.png", "world_base_cav.png") \
            .replace('"Italy": (96, 78, 56)', '"Italy": (96, 78, 56), "Turkey": (78, 70, 60), "France": (70, 66, 60)')
        exec(_s, pon.__dict__)
pon._wb = None
WPL.update({"Venezia": (12.34, 45.44), "Costantinopoli": (28.98, 41.01), "Chio": (26.0, 38.37), "Zara": (15.23, 44.12), "Parigi": (2.35, 48.86),
            "Vienna": (16.37, 48.21), "Roma": (12.50, 41.90), "Milano": (9.19, 45.46), "Atene": (23.73, 37.98), "Londra": (-0.13, 51.5),
            "Waterloo": (4.40, 50.71), "Campo Formio": (13.16, 46.03), "Leoben": (15.09, 47.38)})
WorldMap = pon.WorldMap

_c55 = {}
INK = (40, 34, 30, 255); PAP = (236, 226, 204, 255); RED_ = (190, 44, 38, 255); GLD = (222, 178, 70, 255); GLD2 = (160, 118, 40, 255)
CU = (176, 104, 66, 255); STONE = (214, 200, 176, 255); STONE2 = (170, 156, 134, 255); SEA = (40, 70, 110, 255); WOOD = (150, 104, 60, 255)

def _horse(d, S, cx, cy, sc, col=GLD, lw=3, flip=False, dull=False):
    """cavallo stilizzato con zampa anteriore alzata (schema generico, non riproduzione)"""
    f = -1 if flip else 1
    Q = lambda a, b: ((cx + f * a * sc) * S, (cy + b * sc) * S)
    c2 = GLD2 if col == GLD else tuple(max(0, v - 50) for v in col[:3]) + (255,)
    if dull: col, c2 = (130, 120, 96, 255), (96, 88, 70, 255)
    # zampe posteriori
    for x0, x1 in ((-.26, -.3), (-.18, -.16)):
        d.line([Q(x0, .08), Q(x1, .36)], fill=c2, width=lw * 4)
    # zampe anteriori: una a terra, una alzata
    d.line([Q(.2, .08), Q(.22, .36)], fill=c2, width=lw * 4)
    d.line([Q(.26, .06), Q(.36, .14), Q(.32, .24)], fill=col, width=lw * 4)
    # corpo
    (ax, ay), (bx, by) = Q(-.34, -.1), Q(.3, .14)
    d.ellipse([min(ax, bx), ay, max(ax, bx), by], fill=col, outline=INK, width=lw)
    # collo e testa
    d.polygon([Q(.14, -.04), Q(.26, -.3), Q(.36, -.3), Q(.3, .04)], fill=col, outline=INK)
    d.polygon([Q(.26, -.34), Q(.44, -.22), Q(.42, -.16), Q(.3, -.2)], fill=col, outline=INK)
    d.polygon([Q(.27, -.34), Q(.3, -.42), Q(.32, -.33)], fill=c2)
    d.line([Q(.24, -.3), Q(.15, -.06)], fill=c2, width=lw * 2)       # criniera
    d.line([Q(.22, -.12), Q(.34, -.12)], fill=INK, width=lw)        # collare
    d.line([Q(-.34, -.02), Q(-.42, .2)], fill=c2, width=lw * 3)      # coda
    for x in (-.3, -.16, .22):
        (ax, ay), (bx, by) = Q(x - .02, .35), Q(x + .03, .38); d.rectangle([min(ax, bx), ay, max(ax, bx), by], fill=INK)

def spic55(name, size):
    k = (name, size)
    if k in _c55: return _c55[k]
    S = size * 3; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda a, b: (a * S, b * S); lw = max(2, S // 60)
    def basil(horses=True, cop=False, empty_mark=False):
        d.rectangle([P(.02, .5), P(.98, .92)], fill=STONE, outline=INK, width=lw)
        for x in (.08, .26, .44, .62, .8):
            d.rectangle([P(x, .62), P(x + .12, .92)], fill=(120, 96, 70, 255), outline=INK, width=lw)
            d.pieslice([P(x, .56), P(x + .12, .68)], 180, 360, fill=(200, 160, 80, 255), outline=INK, width=lw)
        d.rectangle([P(.02, .48), P(.98, .52)], fill=STONE2)                       # loggia
        for x in (.2, .5, .8): d.pieslice([P(x - .12, .16), P(x + .12, .5)], 180, 360, fill=(200, 192, 176, 255), outline=INK, width=lw)
        for x in (.2, .5, .8): d.ellipse([P(x - .07, .06), P(x + .07, .2)], fill=(150, 160, 156, 255), outline=INK, width=lw)
        for x in (.2, .5, .8): d.line([P(x, .06), P(x, .0)], fill=GLD, width=lw)
        if horses:
            for j, x in enumerate((.3, .43, .57, .7)):
                _horse(d, S, x, .41, .15, lw=max(1, lw // 2), flip=(j >= 2), dull=cop and False)
        if empty_mark:
            d.text(P(.5, .4), "?", font=font(OSW, int(S * .14), 700), fill=RED_, anchor="mm")
    if name == "horse":
        _horse(d, S, .48, .5, 1.0, lw=lw)
    elif name == "horse_copper":
        _horse(d, S, .48, .5, 1.0, col=CU, lw=lw)
    elif name == "horse_dull":
        _horse(d, S, .48, .5, 1.0, lw=lw, dull=True)
        for (x, y) in ((.3, .4), (.5, .52), (.6, .3), (.4, .6)): d.ellipse([P(x, y), P(x + .04, y + .03)], fill=(70, 90, 60, 255))
    elif name == "quadriga":
        for j, x in enumerate((.17, .39, .61, .83)):
            _horse(d, S, x, .52, .36, lw=lw, flip=(j >= 2))
    elif name == "horsehead":                   # testa staccata e collare (schema)
        d.polygon([P(.3, .8), P(.38, .3), P(.58, .2), P(.84, .42), P(.8, .5), P(.6, .46), P(.56, .8)], fill=GLD, outline=INK, width=lw)
        d.rectangle([P(.26, .72), P(.6, .82)], fill=GLD2, outline=INK, width=lw)
        for x in (.32, .42, .52): d.ellipse([P(x, .74), P(x + .05, .8)], fill=GLD)
        d.line([P(.18, .9), P(.7, .9)], fill=RED_, width=lw * 2); d.line([P(.18, .86), P(.18, .94)], fill=RED_, width=lw * 2); d.line([P(.7, .86), P(.7, .94)], fill=RED_, width=lw * 2)
    elif name == "basilica":
        basil()
    elif name == "basilica_empty":
        basil(horses=False, empty_mark=True)
    elif name == "hippodrome":                  # ippodromo (schema)
        d.rounded_rectangle([P(.04, .3), P(.96, .82)], S // 4, fill=(190, 170, 130, 255), outline=INK, width=lw)
        d.rounded_rectangle([P(.24, .52), P(.76, .6)], S // 40, fill=STONE2, outline=INK, width=lw)
        d.polygon([P(.38, .56), P(.4, .3), P(.42, .56)], fill=STONE, outline=INK)
        d.rectangle([P(.86, .2), P(.98, .36)], fill=STONE, outline=INK, width=lw)
        for x in (.6, .7): d.ellipse([P(x, .64), P(x + .06, .7)], fill=RED_)
        _horse(d, S, .92, .14, .06, lw=max(1, lw // 2))
    elif name == "galley":                      # galea medievale (schema generico)
        d.rectangle([P(0, .7), P(1, 1)], fill=SEA)
        d.polygon([P(.06, .58), P(.94, .58), P(.84, .74), P(.16, .74)], fill=WOOD, outline=INK)
        d.line([P(.5, .58), P(.5, .14)], fill=INK, width=lw * 2)
        d.polygon([P(.5, .16), P(.82, .5), P(.5, .5)], fill=(236, 226, 204, 255), outline=INK)
        d.line([P(.5, .3), P(.6, .3)], fill=RED_, width=lw * 2)
        for x in (.2, .3, .4, .6, .7, .8): d.line([P(x, .7), P(x - .05, .84)], fill=INK, width=lw)
    elif name == "crusader":                    # scudo crociato (schema)
        d.polygon([P(.2, .14), P(.8, .14), P(.8, .5), P(.5, .9), P(.2, .5)], fill=(236, 230, 220, 255), outline=INK, width=lw)
        d.rectangle([P(.45, .2), P(.55, .72)], fill=RED_); d.rectangle([P(.26, .34), P(.74, .44)], fill=RED_)
    elif name == "walls":                       # mura di città (schema)
        d.rectangle([P(.04, .42), P(.96, .86)], fill=STONE, outline=INK, width=lw)
        for x in range(9): d.rectangle([P(.04 + x * .104, .34), P(.1 + x * .104, .42)], fill=STONE, outline=INK)
        for x in (.18, .5, .82): d.rectangle([P(x - .07, .22), P(x + .07, .86)], fill=STONE2, outline=INK, width=lw)
        d.pieslice([P(.44, .62), P(.56, .86)], 180, 360, fill=(60, 50, 40, 255))
    elif name == "arsenal":                     # arsenale (schema)
        d.rectangle([P(0, .78), P(1, 1)], fill=SEA)
        d.rectangle([P(.1, .36), P(.9, .78)], fill=(170, 110, 80, 255), outline=INK, width=lw)
        for x in (.18, .42, .66): d.pieslice([P(x, .5), P(x + .18, .9)], 180, 360, fill=(50, 40, 34, 255))
        d.polygon([P(.06, .36), P(.5, .16), P(.94, .36)], fill=(140, 90, 66, 255), outline=INK)
        d.text(P(.5, .3), "ARSENALE", font=font(OSW, int(S * .07), 700), fill=INK, anchor="mm")
    elif name == "arch":                        # arco di trionfo con cavalli (schema generico)
        d.rectangle([P(.12, .34), P(.88, .9)], fill=(226, 214, 200, 255), outline=INK, width=lw)
        d.pieslice([P(.38, .5), P(.62, .98)], 180, 360, fill=(60, 54, 48, 255)); d.rectangle([P(.38, .74), P(.62, .9)], fill=(60, 54, 48, 255))
        for x in (.16, .7): d.pieslice([P(x, .62), P(x + .14, .94)], 180, 360, fill=(60, 54, 48, 255)); d.rectangle([P(x, .78), P(x + .14, .9)], fill=(60, 54, 48, 255))
        for x in (.16, .34, .64, .82): d.rectangle([P(x, .38), P(x + .03, .9)], fill=(200, 120, 120, 255))
        d.rectangle([P(.1, .28), P(.9, .34)], fill=(200, 190, 176, 255), outline=INK)
        for j, x in enumerate((.3, .43, .57, .7)): _horse(d, S, x, .17, .15, lw=max(1, lw // 2), flip=(j >= 2))
    elif name == "arch_empty":
        d.rectangle([P(.12, .34), P(.88, .9)], fill=(226, 214, 200, 255), outline=INK, width=lw)
        d.pieslice([P(.38, .5), P(.62, .98)], 180, 360, fill=(60, 54, 48, 255)); d.rectangle([P(.38, .74), P(.62, .9)], fill=(60, 54, 48, 255))
        d.rectangle([P(.1, .28), P(.9, .34)], fill=(200, 190, 176, 255), outline=INK)
        d.text(P(.5, .18), "?", font=font(OSW, int(S * .16), 700), fill=RED_, anchor="mm")
    elif name == "crate":                       # cassa di legno (schema)
        d.rectangle([P(.12, .3), P(.88, .86)], fill=WOOD, outline=INK, width=lw)
        for y in (.44, .58, .72): d.line([P(.12, y), P(.88, y)], fill=(110, 76, 44, 255), width=lw)
        d.line([P(.12, .3), P(.88, .86)], fill=(110, 76, 44, 255), width=lw * 2)
        d.text(P(.5, .2), "FRAGILE", font=font(OSW, int(S * .09), 700), fill=RED_, anchor="mm")
    elif name == "cart":                        # carro trainato (schema)
        d.rectangle([P(0, .84), P(1, .88)], fill=(110, 100, 86, 255))
        d.rectangle([P(.3, .44), P(.9, .7)], fill=WOOD, outline=INK, width=lw)
        for x in (.4, .8): d.ellipse([P(x - .09, .64), P(x + .09, .84)], fill=(60, 50, 40, 255), outline=INK, width=lw)
        d.line([P(.3, .6), P(.14, .6)], fill=INK, width=lw * 2)
        _horse(d, S, .12, .58, .28, col=(120, 90, 60, 255), lw=max(1, lw // 2))
    elif name == "copper":                      # lingotto con percentuale (schema)
        d.polygon([P(.12, .6), P(.3, .4), P(.88, .4), P(.7, .6)], fill=(210, 140, 96, 255), outline=INK)
        d.polygon([P(.12, .6), P(.7, .6), P(.7, .8), P(.12, .8)], fill=CU, outline=INK)
        d.polygon([P(.7, .6), P(.88, .4), P(.88, .6), P(.7, .8)], fill=(140, 80, 50, 255), outline=INK)
        d.text(P(.41, .7), "Cu", font=font(OSW, int(S * .12), 700), fill=PAP, anchor="mm")
        d.text(P(.5, .22), "96,67%", font=font(OSW, int(S * .14), 700), fill=GLD, anchor="mm")
    elif name == "mercury":                     # doratura a mercurio (schema)
        d.ellipse([P(.3, .3), P(.7, .8)], fill=(190, 196, 206, 255), outline=INK, width=lw)
        d.polygon([P(.34, .44), P(.5, .1), P(.66, .44)], fill=(190, 196, 206, 255))
        d.text(P(.5, .58), "Hg", font=font(OSW, int(S * .14), 700), fill=INK, anchor="mm")
        d.rectangle([P(.1, .86), P(.9, .92)], fill=GLD)
    elif name == "furnace":                     # forno di fusione (schema)
        d.rectangle([P(.2, .36), P(.8, .9)], fill=(110, 80, 60, 255), outline=INK, width=lw)
        d.pieslice([P(.34, .56), P(.66, .96)], 180, 360, fill=(240, 140, 40, 255))
        d.rectangle([P(.42, .1), P(.58, .36)], fill=(90, 70, 56, 255), outline=INK, width=lw)
        d.text(P(.5, .5), "1200°", font=font(OSW, int(S * .1), 700), fill=GLD, anchor="mm")
    elif name == "lab":                         # analisi di laboratorio (schema)
        d.polygon([P(.4, .14), P(.6, .14), P(.6, .4), P(.8, .84), P(.2, .84), P(.4, .4)], fill=(210, 230, 236, 255), outline=INK)
        d.polygon([P(.3, .62), P(.7, .62), P(.8, .84), P(.2, .84)], fill=(90, 170, 130, 255))
        d.text(P(.5, .74), "C14", font=font(OSW, int(S * .1), 700), fill=INK, anchor="mm")
    elif name == "doge":                        # sagoma con corno ducale (schema generico)
        d.ellipse([P(.38, .28), P(.62, .5)], fill=(220, 200, 170, 255), outline=INK, width=lw)
        d.polygon([P(.36, .3), P(.42, .1), P(.6, .14), P(.64, .3)], fill=RED_, outline=INK)
        d.polygon([P(.24, .92), P(.32, .54), P(.68, .54), P(.76, .92)], fill=RED_, outline=INK)
        d.rectangle([P(.3, .54), P(.7, .6)], fill=GLD)
    elif name == "snuffbox":                    # tabacchiera d'oro (schema)
        d.rounded_rectangle([P(.16, .4), P(.84, .76)], S // 20, fill=GLD, outline=INK, width=lw)
        d.rounded_rectangle([P(.16, .34), P(.84, .46)], S // 30, fill=(240, 200, 90, 255), outline=INK, width=lw)
        for x in (.4, .5, .6): d.polygon([P(x, .36), P(x + .03, .4), P(x, .44), P(x - .03, .4)], fill=(220, 240, 255, 255))
    elif name == "smog":                        # inquinamento (schema)
        d.rectangle([P(.1, .5), P(.4, .9)], fill=(90, 90, 94, 255)); d.rectangle([P(.5, .4), P(.62, .9)], fill=(80, 80, 84, 255))
        for (x, y, r) in ((.56, .3, .1), (.66, .2, .12), (.8, .14, .14), (.3, .36, .1)): d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(130, 130, 120, 200))
        d.text(P(.78, .7), "SMOG", font=font(OSW, int(S * .1), 700), fill=GLD, anchor="mm")
    elif name == "sandbags":                    # protezione in tempo di guerra (schema)
        for r in range(4):
            for c in range(5 - r):
                x = .1 + c * .16 + r * .08; y = .8 - r * .14
                d.rounded_rectangle([P(x, y), P(x + .16, y + .13)], S // 30, fill=(190, 170, 120, 255), outline=INK, width=lw)
    elif name == "museumhorse":                 # sala del museo con cavallo (schema)
        d.rectangle([P(.04, .1), P(.96, .9)], fill=(60, 56, 52, 255), outline=INK, width=lw)
        d.rectangle([P(.04, .8), P(.96, .9)], fill=(110, 100, 86, 255))
        d.rectangle([P(.3, .66), P(.7, .8)], fill=STONE2, outline=INK, width=lw)
        _horse(d, S, .48, .5, .42, lw=lw)
        for x in (.2, .8): d.polygon([P(x, .1), P(x - .1, .8), P(x + .1, .8)], fill=(255, 250, 220, 30))
    elif name == "copyhorse":                   # copia in bronzo (schema)
        _horse(d, S, .48, .46, .9, lw=lw)
        d.rounded_rectangle([P(.24, .82), P(.76, .96)], S // 30, fill=PAP, outline=INK, width=lw)
        d.text(P(.5, .89), "COPIA", font=font(OSW, int(S * .09), 700), fill=RED_, anchor="mm")
    elif name == "tricolor_fr":                 # bandiera tricolore francese (generica)
        d.line([P(.2, .1), P(.2, .94)], fill=INK, width=lw * 2)
        for j, c in enumerate(((40, 60, 140, 255), (240, 240, 236, 255), (200, 40, 40, 255))): d.rectangle([P(.22 + j * .2, .14), P(.42 + j * .2, .56)], fill=c)
    elif name == "eagle_at":                    # bandiera bianco-rossa generica (Austria, schema)
        d.line([P(.2, .1), P(.2, .94)], fill=INK, width=lw * 2)
        for j, c in enumerate(((200, 40, 40, 255), (240, 240, 236, 255), (200, 40, 40, 255))): d.rectangle([P(.22, .14 + j * .14), P(.82, .28 + j * .14)], fill=c)
    elif name == "coin":                        # monete d'argento generiche (schema)
        for j, (x, y) in enumerate(((.38, .56), (.62, .5), (.5, .36))):
            d.ellipse([P(x - .2, y - .2), P(x + .2, y + .2)], fill=(200, 200, 204, 255), outline=INK, width=lw)
            d.ellipse([P(x - .14, y - .14), P(x + .14, y + .14)], outline=(140, 140, 146, 255), width=lw)
            d.line([P(x, y - .09), P(x, y + .09)], fill=(120, 120, 126, 255), width=lw); d.line([P(x - .09, y), P(x + .09, y)], fill=(120, 120, 126, 255), width=lw)
    elif name == "lion":                        # leone alato stilizzato (schema generico)
        d.ellipse([P(.2, .44), P(.76, .74)], fill=GLD, outline=INK, width=lw)
        d.ellipse([P(.6, .26), P(.88, .54)], fill=GLD2, outline=INK, width=lw)
        d.polygon([P(.3, .46), P(.2, .14), P(.5, .3), P(.56, .46)], fill=GLD, outline=INK)
        for x in (.28, .4, .58, .68): d.line([P(x, .7), P(x, .88)], fill=GLD2, width=lw * 3)
        d.rectangle([P(.66, .58), P(.86, .74)], fill=PAP, outline=INK, width=lw)
    else:
        return None
    m = im.resize((size, size), Image.LANCZOS); _c55[k] = m
    return m

_prev_icon_55 = fx.icon
def _icon_55(name, size, color=None):
    if isinstance(name, str):
        m = spic55(name, size)
        if m is not None: return m
    return _prev_icon_55(name, size, color)
fx.icon = _icon_55
pon.icon = _icon_55

def cover_folder55(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 55, 0.6); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.14), "FASCICOLO N. 055", font=font(TYPE, int(w * 0.05)), fill=(60, 40, 30), anchor="lm")
    d.text((w * 0.08, h * 0.3), "I CAVALLI\nDI SAN MARCO", font=font(SERIF, int(w * 0.09), 700), fill=(40, 30, 25), anchor="la", spacing=6)
    d.text((w * 0.08, h * 0.8), "1204 · 1797 · 1815 · 1982", font=font(TYPE, int(w * 0.04)), fill=(90, 50, 40), anchor="lm")
    recon_label(d, w, h)
    return im
