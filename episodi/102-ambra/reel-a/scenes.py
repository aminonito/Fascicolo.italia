import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "engine"))
from fi import *
from fx import *
for _d in ('096-whitney','095-leonardo','094-leprince','093-law','085-demara','084-christie','082-madoff','080-diari','079-hatton','081-corona','083-gand','042-cupido','086-codice','087-dome','088-humbert','089-goya','090-edalji','091-tiara','092-bakerstreet','078-gardner','073-urlo','097-bancorio','098-piltdown','099-breitwieser'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', _d))
_ME = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_ME, '..', '..', '100-horizon'))
sys.path.insert(0, os.path.join(_ME, '..'))
from g100 import *
import g100
sys.path.insert(0, os.path.join(_ME, '..', '..', '101-parretti'))
from g101 import *
import g101
sys.path.insert(0, os.path.join(_ME, '..', '..', '101-parretti'))
from g102 import *
import g102
from cup import follow_card
import fx
W, H = 1080, 1920
FY = 1300
SB = (40, 640, 1040, 1300)
MT = "mappa: schema non in scala"
FT = "Fonti: Smithsonian 2007 · GIA 2018 · TASS 2018 · Wikipedia · History.com · RFE/RL 1997"
V = {
 0: [("stanza", "Una stanza\n*d'ambra*", "room:4"), ("sei", "*6 tonnellate*\nd'ambra", "i:scale102|"), ("1941", "*1941*", "cal:SETTEMBRE|1941"), ("trentasei", "Smontata\nin *36 ore*", "big:36 ORE|PER SMONTARLA"), ("nessuno", "Mai più\n*vista*", "i:question102|")],
 1: [("Camera", "La Camera\n*d'ambra*", "i:panel102|"), ("nata", "", "i:carver102|"), ("Prussia", "Nata\nin *Prussia*", "i:berlin102|"), ("1716", "*1716*", "cal:IL DONO|1716"), ("Pietro", "Allo zar\n*Pietro il Grande*", "i:gift102|")],
 2: [("palazzo", "Il palazzo\n*di Caterina*", "i:palace102|"), ("San", "San\n*Pietroburgo*", "wmap:San Pietroburgo,Berlino|Berlino>San Pietroburgo"), ("specchi,", "Specchi\ne *oro*", "i:mirror102|"), ("mosaici", "Mosaici\n*italiani*", "i:mosaic102|")],
 3: [("1941", "*1941*", "i:tank102|"), ("smontano,", "La *smontano*", "room:6"), ("casse", "In *casse*\ndi legno", "i:crates102|"), ("Königsberg.", "*Königsberg*", "wmap:Königsberg,San Pietroburgo|San Pietroburgo>Königsberg")],
 4: [("1945", "*1945*", "i:ruins102|"), ("sparisce.", "*Sparita*", "room:10"), ("Bruciata,", "*Bruciata?*", "i:castle102|"), ("nascosta,", "*Nascosta?*", "i:mine102|"), ("affondata?", "*Affondata?*", "i:wreck102|"), ("versioni", "Versioni\n*diverse*", "stamp:NON COINCIDONO")],
 5: [("1997", "*1997*", "cal:BREMA|1997"), ("polizia", "La *polizia*", "i:police102|"), ("quattro", "1 mosaico\n*su 4*", "i:mosaic102|"), ("2003", "*2003*", "room:13"), ("copia.", "Una\n*copia*", "i:workshop102|")],
 6: [("storia", "", "follow")],
}
def stage(sc, cmd, t0, t1, i):
    k, _, arg = cmd.partition(":"); p = arg.split("|") if arg else []
    if k == "i":
        sc.add(Icon(p[0], (540, 930), t0, t1, size=560, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    elif k == "ii":
        for j in range(2):
            sc.add(Icon(p[2 * j], (300 + 480 * j, 930), t0 + 0.35 * j, t1, size=440, label=(p[2 * j + 1] or None)), "pop")
    elif k == "fig":
        sc.add(Figure([(t0, 540, FY)], t0, t1, kind=p[0], s=1.6, label=(p[1] or None)), "pop")
    elif k == "cal":
        sc.add(Calendar((540, 920), 420, [(t0, p[0], p[1])], t0, t1), "paper")
    elif k == "big":
        sc.add(Big(p[0], (540, 900), t0, t1, size=(420 if len(p[0]) <= 3 else (170 if len(p[0]) < 9 else 130)), color=GOLD, sub=p[1]))
    elif k == "stamp":
        sc.add(Stamp(arg, (540, 1240), t0, t1, size=min(90, int(90 * 11 / max(11, len(arg)))), rot=-8))
    elif k == "map":
        pts = arg.split(">")
        sc.add(Img(lmap_img(pts, pts, 1000, 760), (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "wmap2":
        pts = arg.split(",")
        sc.add(Img(lmap_img(pts, [], 1000, 760), (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "wmap":
        pins = p[0].split(","); route = p[1].split(">") if len(p) > 1 and p[1] else []
        sc.add(Img(atl_img(pins, route, 1000, 760), (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "doc":
        sc.add(Img(doc_typed(820, 620, p[0], p[1:], seed=i), (540, 930), t0, t1, anim="drop", rot=-2), "paper")
    elif k == "tl_r":
        sc.add(Icon("obelisk_rome", (540, 930), t0, t1, size=560, label="1956 · 1992 · 1997 · ANCORA A ROMA"), "pop")
    elif k == "clock":
        sc.add(ClockFace((540, 930), 300, t0, t1, start=int(p[0]) - 0.3, speed=0.08, label=""), "pop")
    elif k == "fp":
        sc.add(Fingerprint((540, 930), 460, t0, t1) if False else Img(fingerprint_img(520, seed=5, color=(200, 60, 40)), (540, 930), t0, t1, anim="pop"), "pop")
    elif k == "pit":
        pi = pit98_img(int(arg)); pi = pi.resize((1000, int(pi.height * 1000 / pi.width)), Image.LANCZOS)
        sc.add(Img(pi, (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "room":
        pi = room102_img(int(arg)); pi = pi.resize((1000, int(pi.height * 1000 / pi.width)), Image.LANCZOS)
        sc.add(Img(pi, (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "mus":
        pi = mus99_img(int(arg)); pi = pi.resize((1000, int(pi.height * 1000 / pi.width)), Image.LANCZOS)
        sc.add(Img(pi, (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "pl":
        pi = plan98_img(int(arg)); pi = pi.resize((1000, int(pi.height * 1000 / pi.width)), Image.LANCZOS)
        sc.add(Img(pi, (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "sec":
        pi = sec92_img(int(arg)); pi = pi.resize((1000, int(pi.height * 1000 / pi.width)), Image.LANCZOS)
        sc.add(Img(pi, (540, 930), t0, t1, anim="drop", rot=0), "paper")
    elif k == "follow":
        sc.add(Img(follow_card(940), (540, 900), t0, t1, anim="pop", shadow=False), "hit")
    elif k == "logo":
        sc.add(Img(wordmark(110), (540, 900), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("SU YOUTUBE · FASCICOLO ITALIA", (540, 1120), t0 + 0.3, t1, size=52, accent=True))

def lmap_img(pins, route, W_=1400, H_=620):
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    los = [WPL[q][0] for q in pins]; las = [WPL[q][1] for q in pins]
    cx, cy = (min(los) + max(los)) / 2, (min(las) + max(las)) / 2
    k = math.cos(math.radians(cy))
    span_x = max(0.5, (max(los) - min(los)) * k + 0.35); span_y = max(0.3, max(las) - min(las) + 0.25)
    sc_ = min((W_ - 200) / span_x, (H_ - 160) / span_y)
    def P(q):
        lo, la = WPL[q]; return (W_ / 2 + (lo - cx) * k * sc_, H_ / 2 - (la - cy) * sc_)
    for gx in range(0, W_, 70): d.line([(gx, 0), (gx, H_)], fill=(38, 43, 50, 255))
    for gy in range(0, H_, 70): d.line([(0, gy), (W_, gy)], fill=(38, 43, 50, 255))
    km = 10 if span_x * 111 < 80 else (50 if span_x * 111 < 600 else (500 if span_x * 111 < 3000 else 1000)); px = km / 111 * sc_
    d.line([(40, H_ - 40), (40 + px, H_ - 40)], fill=(200, 190, 170, 255), width=4)
    d.text((40, H_ - 48), f"{km} km circa", font=font(COURR, 22), fill=(200, 190, 170, 255), anchor="ls")
    f = font(OSW, 34, 700); fs = font(COURR, 22)
    if len(route) > 1:
        for a_, b_ in zip(route, route[1:]):
            d.line([P(a_), P(b_)], fill=RED + (255,), width=6)
    placed = []
    for j, q in enumerate(pins):
        x, y = P(q)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=((200, 50, 40, 255) if j == 0 else (230, 190, 60, 255)), outline=(20, 18, 16, 255), width=3)
        lab = q.upper(); tw = d.textlength(lab, font=f)
        cands = [(x + 18, y - 20), (x - 18 - tw, y - 20), (x + 18, y - 58), (x - 18 - tw, y - 58), (x + 18, y + 14), (x - 18 - tw, y + 14)]
        for (lx, ly) in cands:
            box = (lx - 4, ly, lx + tw + 4, ly + 40)
            if all(box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3] for b in placed) and 0 < lx and lx + tw < W_: break
        placed.append(box)
        d.rectangle(box, fill=(20, 18, 16, 220)); d.text((lx, ly + 2), lab, font=f, fill=WHITE + (255,))
    d.text((W_ - 20, H_ - 16), "schema di posizione · non in scala · luoghi approssimati", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    d.text((20, 16), "SCHEMA", font=font(OSW, 30, 700), fill=GOLD + (255,), anchor="la")
    return im


def build(i, dur, a, words):
    used = {}
    def T(p):
        cs = lambda s: re.sub(r"[^\w']", "", s.lower())
        hits = [w for w in words if cs(w[0]) == cs(p)] or [w for w in words if cs(w[0]).startswith(cs(p))]
        n = used.get(p, 0); used[p] = n + 1
        return a + hits[min(n, len(hits) - 1)][1] if hits else a + 0.5
    sc = Scene(dur)
    beats = sorted([(max(a, T(w) - 0.25), tt, cmd) for w, tt, cmd in V[i]])
    beats[0] = (a, beats[0][1], beats[0][2])
    main = [b for b in beats if not b[2].startswith("stamp")]
    for j, (t, tt, cmd) in enumerate(beats):
        nx = [b[0] for b in beats if b[0] > t and b[1]]
        t1 = nx[0] - 0.05 if nx else None
        if tt: sc.add(Text(tt, (540, 300), t, t1, size=100 if len(tt) < 22 else 88, anchor="ma", align="m"))
        nm = [b[0] for b in main if b[0] > t]
        stage(sc, cmd, t, (nm[0] - 0.05 if nm else None), i)
    sc.footer = FT
    return sc
