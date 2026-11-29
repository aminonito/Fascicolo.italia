import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from snc import *
import snc, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

FSA = "Finestre sull'Arte"; IT = "italia.it"; SNC = "St Nicholas Center"; FO = "Fordham Medieval Sourcebook (Niceforo)"; OCA = "OCA"; USC = "USC Dornsife"
EVG = "evangelisch.de"; WT = "Wikipedia (Translation of the Relics)"; WSN = "Wikipedia (Saint Nicholas)"; WB = "Wikipedia (Basilica Bari)"; BG = "Bargrad"
WV = "Wikipedia (Venetian expedition 1099-1100)"; VL = "visitlido"; OX = "Università di Oxford"; SM = "Smithsonian"; MED = "Medievalists.net"; MT = "Moscow Times"
AP = "AP (HeraldNet)"; NPR = "NPR"; TEL = "Telegraph"; TI = "TIME"; BR = "Britannica"; HI = "History.com"; NY = "NYPL"
F = {0: "Fonti: " + " · ".join([FSA, IT, EVG, USC, SNC, WSN]),
     1: "Fonti: " + " · ".join([WSN, FSA, USC, TI, EVG, WB, FO]),
     2: "Fonti: " + " · ".join([FSA, IT, SNC, FO, OCA, BG]),
     3: "Fonti: " + " · ".join([FSA, EVG, WSN, USC, TEL, HI, TI]),
     4: "Fonti: " + " · ".join([FO, USC, EVG, FSA, OCA, SNC]),
     5: "Fonti: " + " · ".join([FO, OCA, USC, FSA, BG, SNC, WSN]),
     6: "Fonti: " + " · ".join([FO, SNC, FSA, OCA, WT]),
     7: "Fonti: " + " · ".join([FO, FSA, BG, EVG, USC, OCA]),
     8: "Fonti: " + " · ".join([FSA, BG, WB, WSN, USC, EVG, WT]),
     9: "Fonti: " + " · ".join([WV, SNC, FSA, VL, WSN, SM]),
     10: "Fonti: " + " · ".join([SNC, USC, OX, SM, MED, MT, AP, NPR, TEL]),
     11: "Fonti: " + " · ".join([IT, USC, BR, SNC, TI, HI, NY, EVG]),
     12: "Fonti: " + " · ".join([USC, SM, OX, SNC, FSA, WSN]),
     13: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "L'epoca\ne i *luoghi*", 2: "I *protagonisti*", 3: "Chi era\n*Nicola*", 4: "Il *piano*", 5: "Il giorno\ndi *Myra*",
       6: "Il *ritorno*", 7: "L'arrivo e\nla *contesa*", 8: "La basilica\ne il *papa*", 9: "Venezia\narriva *tardi*",
       10: "Le ossa\nsotto *esame*", 11: "Da Nicola\na *Santa Claus*", 12: "Le domande\n*aperte*", 13: "Il *verdetto*"}
LASTCH = 13
FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("NICOLA DI MYRA", "vescovo · IV secolo", "person"), ("I MARINAI DI BARI", "62 nell'elenco", "person"), ("DUE SACERDOTI", "tra loro Lupo", "person"),
         ("MATTEO", "marinaio", "person"), ("I MONACI DI MYRA", "i custodi · senza nome", "person"), ("ELIA", "abate di San Benedetto", "person"),
         ("URSONE", "arcivescovo di Bari", "person"), ("I VENEZIANI", "i rivali", "card")]
BXY = [(330, 400), (750, 400), (1170, 400), (1590, 400), (330, 720), (750, 720), (1170, 720), (1590, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (1, 2), (1, 3), (0, 4), (1, 5), (5, 6), (0, 7)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=220)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"court": "court", "bag": "bundle34", "basilica": "court", "ear": "eye", "meeting": "openbook", "shield": "shield_ok", "tuxedo": "coat", "plates2": "dish", "money": "coin", "policecar": "eye"}
def IC(n): return ALIAS.get(n, n)


def stage(sc, cmd, t0, t1, a, dur, i):
    k, _, arg = cmd.partition(":"); p = arg.split("|") if arg else []
    if k == "h":
        sc.add(Text(arg, (960, 430), t0, t1, size=104, anchor="ma", align="m"))
    elif k == "big":
        sc.add(Big(p[0], (960, 520), t0, t1, size=150 if len(p[0]) < 14 else 96, sub=(p[1] if len(p) > 1 and p[1] else None)))
    elif k == "i":
        sc.add(Icon(IC(p[0]), (960, 560), t0, t1, size=360, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    elif k in ("ii", "iii"):
        n = len(p) // 2; xs = [660, 1260] if n == 2 else [520, 960, 1400]
        for j in range(n):
            sc.add(Icon(IC(p[2 * j]), (xs[j], 560), t0 + j * 0.35, t1, size=300 if n == 2 else 260, label=(p[2 * j + 1] or None)), "pop")
    elif k == "cal":
        if len(p[1]) <= 6:
            sc.add(Calendar((960, 560), 320, [(t0, p[0], p[1])], t0, t1), "paper")
        else:
            sc.add(Pill(p[0], (960, 400), t0, t1, size=44, accent=True))
            sc.add(Big(p[1], (960, 560), t0 + 0.2, t1, size=(130 if len(p[1]) <= 14 else 100)))
    elif k == "clock":
        hh = int(p[0])
        sc.add(ClockFace((960, 520), 220, t0, t1, start=hh - 0.4, speed=0.08, label=(p[1] if len(p) > 1 else "")), "pop")
    elif k == "card":
        sc.add(Img(label_card(p[1:], 860, title=p[0], seed=i), (960, 570), t0, t1, anim="drop", rot=-2 + (i % 3)), "paper")
    elif k == "doc":
        sc.add(Img(doc_typed(760, 540, p[0], p[1:], seed=i), (960, 570), t0, t1, anim="drop", rot=-2), "paper")
    elif k == "news":
        sc.add(Img(newspaper(720, 600, p[0], p[1], p[2], p[3], seed=i), (960, 580), t0, t1, anim="drop", rot=-3), "paper")
    elif k == "map":
        cen, ppd = p[0], min(200.0, float(p[1]) * 4); pins = p[2].split(",") if len(p) > 2 and p[2] else [cen]
        if len(pins) > 1:
            ll = [WPL[q] for q in pins]; lo0, lo1 = min(x for x, y in ll), max(x for x, y in ll); la0, la1 = min(y for x, y in ll), max(y for x, y in ll)
            cen = ((lo0 + lo1) / 2, (la0 + la1) / 2); ppd = min(ppd, 1100 / max(0.3, lo1 - lo0), 420 / max(0.3, la1 - la0))
        routes = []
        if len(p) > 3:
            pts = p[3].split(">")
            ic_ = p[4] if len(p) > 4 else "person"
            routes = [dict(pts=[pts[j], pts[j + 1]], t=t0 + 0.6 + 0.8 * j, d=1.0, icon=ic_, color=RED) for j in range(len(pts) - 1)]
        sc.add(WorldMap(MAPB, [(t0, cen, ppd * 0.8), (t1 or a + dur, cen, ppd)], t0, t1,
                        pins=[dict(at=q, label=q.upper(), t=t0 + 0.3 + 0.2 * j, side=("l" if j % 2 else "r"), color=(RED if j == 0 else GOLD)) for j, q in enumerate(pins)],
                        routes=routes, title=MT))
    elif k == "check":
        n = int(p[0]); items = ["Tre navi, 62 marinai: Myra-Bari, 1087", "Oro rifiutato, tomba aperta: traslazione o furto", "1089 la cripta, 1197 la basilica", "Venezia e il Lido: ossa che si completano", "La scienza: non esclusa, non provata"]
        sc.add(Check([(t0 - 5 if j < n - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(n)], (500, 300), t0, t1, size=40, width=920))
    elif k == "board":
        sc.add(board_el(int(p[0]), t0, t1))
    elif k == "crowd":
        sc.add(Crowd((200, 420, 1720, 860), 26, t0, t1, s=0.42, seed=i))
    elif k == "tl":
        evs = [e.split("|") for e in arg.split(";")]
        sc.add(Timeline(300, 1620, 600, [dict(top=e[0], bottom=e[1], t=t0 + 0.3 + 0.6 * j, hl=(j == len(evs) - 1)) for j, e in enumerate(evs)], t0, t1, size=46))
    elif k == "court":
        sc.add(Icon("court", (960, 470), t0, t1, size=380, label=arg), "pop")
        sc.add(Figure([(t0, 1420, FY)], t0 + 0.3, t1, kind="judge", s=0.9, flip=-1), "pop")
    elif k == "bars":
        vals = [(p[2 * j], float(p[2 * j + 1])) for j in range(len(p) // 2)]; mx = max(v for _, v in vals)
        gap = 150 if len(vals) <= 3 else 120
        for j, (lab, v) in enumerate(vals):
            y = 420 + j * gap
            sc.add(Text(lab, (300, y - 40), t0 + 0.2 * j, t1, size=40, fnt=OSW, color=GOLD))
            sc.add(Bar(300, y + 20, 1300, 60, [(t0 + 0.2 * j, 0.0), (t0 + 0.2 * j + 0.8, v / mx)], t0 + 0.2 * j, t1, color=(RED if j == len(vals) - 1 else (90, 110, 160))))
        sc.add(Text("schema semplificato · proporzioni indicative", (960, 860), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))
    elif k == "flow":
        q = arg.split(">")
        if len(q) == 2:
            sc.add(Pill(q[0], (520, 560), t0, t1, size=44))
            sc.add(Arrow((880, 560), (1040, 560), t0 + 0.3, t1, color=RED))
            sc.add(Pill(q[1], (1400, 560), t0 + 0.7, t1, size=44, accent=True))
        else:
            for j, x in enumerate((420, 960, 1500)):
                sc.add(Pill(q[j], (x, 560), t0 + 0.6 * j, t1, size=44, accent=(j == 2)))
            for j, x in enumerate((600, 1140)):
                sc.add(Arrow((x, 560), (x + 180, 560), t0 + 0.3 + 0.6 * j, t1, color=RED))
    elif k == "cover":
        sc.add(Img(cover_folder35(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 035", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "myra":
        myra_el(sc, int(arg), t0, t1)
    elif k == "bari":
        bari_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("ISCRIVITI · OGNI GIORNO UN NUOVO CASO", (960, 700), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fig":
        sc.add(Figure(walk([(330, FY), (430, FY)], t0, 300), t0, t1, kind=p[0], s=1.0, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    else:
        raise ValueError(cmd)

def myra_el(sc, n, t0, t1):
    """SCENOGRAFIA PRINCIPALE: la chiesa di Myra che si arricchisce. 0 chiesa e tomba; 1 monaci; 2 marinai e lastra; 3 le ossa; 4 verso le navi; 5 i veneziani"""
    sc.add(Pill("MYRA · LA CHIESA DI NICOLA", (960, 250), t0, t1, size=40))
    sc.add(Icon("church35", (420, 520), t0, t1, size=360), "pop")
    sc.add(Icon("slab" if n >= 2 else "sarcoph", (960, 600), t0 + 0.2, t1, size=300, label=("LA TOMBA" if n < 2 else "LA LASTRA SPEZZATA")), "pop")
    if n == 0:
        sc.add(Icon("vial", (1480, 560), t0 + 0.5, t1, size=260, label="LA MANNA"), "pop")
    elif n == 1:
        for j, x in enumerate((1360, 1560)):
            sc.add(Figure([(t0, x, FY)], t0 + 0.3 + 0.2 * j, t1, kind="man", s=0.85, flip=-1, label=("I MONACI" if j == 0 else None)), "pop")
        sc.add(Figure(walk([(-60, FY), (700, FY)], t0, 300), t0, t1, kind="worker", s=0.85), "pop")
    elif n == 2:
        sc.add(Figure(walk([(1700, FY), (1300, FY)], t0, 260), t0, t1, kind="worker", s=0.9, flip=-1, label="I MARINAI"), "pop")
        sc.add(Icon("hammer", (1480, 420), t0 + 0.6, t1, size=170), "pop")
    elif n == 3:
        sc.add(Icon("reliquary", (1460, 560), t0 + 0.4, t1, size=280, label="LE OSSA"), "pop")
        sc.add(Arrow((1110, 600), (1300, 600), t0 + 0.3, t1, color=RED))
    elif n == 4:
        sc.add(Figure(walk([(1000, FY), (1300, FY)], t0, 200), t0, t1, kind="worker", s=0.8), "pop")
        sc.add(Icon("medship", (1580, 560), t0 + 0.4, t1, size=260, label="VERSO IL PORTO"), "pop")
    else:
        sc.add(Icon("venflag", (1480, 520), t0 + 0.4, t1, size=280, label="I VENEZIANI · 1099-1100"), "pop")
        sc.add(Icon("shards", (960, 360), t0 + 0.6, t1, size=160), "pop")
    sc.add(Text("schema · ambienti e sagome stilizzati, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

def bari_el(sc, n, t0, t1):
    """SCENOGRAFIA 2: Bari. 0 arrivo delle navi; 1 le reliquie in città; 2 la corte del governatore; 3 il cantiere; 4 la cripta e il sepolcro; 5 la basilica finita"""
    sc.add(Pill("BARI", (960, 250), t0, t1, size=40))
    if n == 0:
        sc.add(Icon("medship", (700, 560), t0, t1, size=360, label="LE TRE NAVI"), "pop")
        sc.add(Icon("reliquary", (1260, 560), t0 + 0.4, t1, size=300, label="LE RELIQUIE"), "pop")
    elif n == 1:
        sc.add(Icon("reliquary", (960, 470), t0, t1, size=280, label="IN UNA CHIESA DELLA CITTÀ"), "pop")
        sc.add(Crowd((200, 730, 1720, 880), 16, t0 + 0.3, t1, s=0.32, seed=5))
    elif n == 2:
        sc.add(Icon("court", (700, 560), t0, t1, size=330, label="LA CORTE BIZANTINA"), "pop")
        sc.add(Arrow((900, 560), (1080, 560), t0 + 0.4, t1, color=RED))
        sc.add(Icon("church35", (1280, 560), t0 + 0.7, t1, size=330, label="LA NUOVA CHIESA"), "pop")
    elif n == 3:
        sc.add(Icon("crane", (700, 540), t0, t1, size=330, label="IL CANTIERE"), "pop")
        sc.add(Icon("column", (1240, 560), t0 + 0.4, t1, size=300, label="LA CRIPTA"), "pop")
        sc.add(Figure(walk([(1500, FY), (1700, FY)], t0, 200), t0, t1, kind="worker", s=0.8), "pop")
    elif n == 4:
        for j, x in enumerate((560, 960, 1360)):
            sc.add(Icon("column", (x, 470), t0 + 0.1 * j, t1, size=220), "pop")
        sc.add(Icon("sarcoph", (960, 720), t0 + 0.4, t1, size=230, label="IL SEPOLCRO SOTTO L'ALTARE"), "pop")
    else:
        sc.add(Icon("church35", (960, 540), t0, t1, size=440, label="LA BASILICA · CONSACRATA NEL 1197"), "pop")
    sc.add(Text("schema · edifici e sagome stilizzati, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

def build(i, dur, a, words):
    used = {}
    def T(p, n=None):
        cs = lambda s: re.sub(r"[^\w']", "", s.lower())
        hits = [w for w in words if cs(w[0]) == cs(p)] or [w for w in words if cs(w[0]).startswith(cs(p))]
        if n is None:
            n = used.get(p, 0); used[p] = n + 1
        if hits: return a + hits[min(n, len(hits) - 1)][1]
        return None
    sc = Scene(dur)
    h = SCENES_H[i][0]
    start = a
    if FIRST.get(h) == i and h > 0:
        num = f"{h:02d}" if h < LASTCH else None
        sc.add(Chapter(num, CHT[h], a, a + 2.4)); start = a + 2.5
    beats = []
    for w, cmd in V.get(i, []):
        t = T(w); t = (a + 0.5 if t is None else t - 0.25)
        beats.append((max(start, t), cmd))
    beats.sort(key=lambda b: b[0])
    st = [b for b in beats if b[1].split(":")[0] not in ("t", "stamp", "fig")]
    if st and st[0][0] > start:
        st[0] = (start, st[0][1])
    for j, (t, cmd) in enumerate(st):
        t1 = st[j + 1][0] - 0.05 if j + 1 < len(st) else None
        stage(sc, cmd, t, t1, a, dur, i)
    for t, cmd in beats:
        k, _, arg = cmd.partition(":")
        nxt = [b for b in st if b[0] > t + 0.3]
        t1 = nxt[0][0] - 0.05 if nxt else None
        if k == "t":
            nt = [b[0] for b in beats if b[1].startswith("t:") and b[0] > t]
            sc.add(Pill(arg, (960, 205), t, (nt[0] if nt else None), size=42, accent=True))
        elif k == "stamp":
            sc.add(Stamp(arg, (1420, 300), t, t1, size=(96 if len(arg) <= 16 else int(96 * 16 / len(arg))), rot=-9))
        elif k == "fig":
            stage(sc, cmd, t, t1, a, dur, i)
    sc.footer = F[h] + (" · documenti e schemi ricostruiti" if h not in (12,) else "")
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(35).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Rubarono\nil *santo*", SERIF, 190, color=WHITE, lh=1.0)
    place(lay, im, (90, 170), "la")
    f2 = font(OSW, 330, 700)
    d.text((1420, 340), "62", font=f2, fill=GOLD + (255,), anchor="mm", stroke_width=12, stroke_fill=(20, 18, 16, 255))
    d.text((1420, 560), "MARINAI", font=font(OSW, 96, 700), fill=WHITE + (255,), anchor="mm")
    place(lay, fx.icon("redcap", 300), (1420, 790), "mm")
    st2 = stamp_img("CASO 035", size=60, rot=-8); place(lay, st2, (1760, 970), "mm")
    f = font(OSW, 64, 700); s_ = "SAN NICOLA · BARI 1087"; tw = tl(d, s_, f)
    d.rectangle([90, 760, 90 + tw + 60, 880], fill=(230, 190, 40, 255))
    d.text((120, 820), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
