import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from mor import *
import mor, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

REG = "Regione Siciliana (vicenda antiquaria)"; TC = "Trafficking Culture"; SM = "Smithsonian"; UG = "Univ. Ginevra (ArThemis)"; GT = "Getty (comunicato 2007)"; MO = "Museum of Looted Antiquities"
LS1 = "LiveSicilia (2011)"; BA = "Balarm"; PA = "Panorama (2014)"; RD = "Regione Siciliana (2021)"; WA = "Wikipedia (Museo di Aidone)"; MIC = "Ministero della Cultura"; BL = "Blitz quotidiano"
ES = "L'Espresso (2016)"; WM = "Wikipedia (Morgantina)"; WH = "Whitman College"; DU = "Duke University"; SNL = "Store norske leksikon"; CPI = "indice CPI USA (BLS)"; NOR = "Normattiva"
F = {0: "Fonti: " + " · ".join([REG, TC, SM, UG, LS1]),
     1: "Fonti: " + " · ".join([WM, WH, SNL, DU, LS1, REG]),
     2: "Fonti: " + " · ".join([SM, TC, MO, REG, LS1, BL, WA, UG, GT]),
     3: "Fonti: " + " · ".join([TC, MO, SM, UG, LS1]),
     4: "Fonti: " + " · ".join([REG, TC, UG, MO, SM, ES]),
     5: "Fonti: " + " · ".join([SM, MO, PA, TC, UG, REG, LS1]),
     6: "Fonti: " + " · ".join([TC, SM, UG, MO, REG, LS1, BL, CPI]),
     7: "Fonti: " + " · ".join([REG, TC, MO, SM, UG, RD]),
     8: "Fonti: " + " · ".join([SM, REG, GT, UG]),
     9: "Fonti: " + " · ".join([SM, UG, TC, MO, GT, REG]),
     10: "Fonti: " + " · ".join([TC, UG, SM, MO, REG, LS1, MIC, BL, WA, PA]),
     11: "Fonti: " + " · ".join([REG, WA, WM, ES, PA, RD, BL]),
     12: "Fonti: " + " · ".join([TC, UG, SM, MO, REG, GT]),
     13: "Fonti: " + " · ".join([NOR, "D.lgs. 42/2004", "L. 22/2022", "Carabinieri TPC"]),
     14: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "La città\n*perduta*", 2: "La *dea*", 3: "I *protagonisti*", 4: "Lo *scavo*", 5: "Il viaggio\na *nord*",
       6: "Malibu,\n*1988*", 7: "L'indagine\ndi *Enna*", 8: "La prova\nnella *pietra*", 9: "Il museo\nsotto *accusa*",
       10: "L'accordo e\nil *ritorno*", 11: "Aidone, dopo\nil *ritorno*", 12: "Le domande\n*aperte*", 13: "La *lezione*", 14: "Il *verdetto*"}
LASTCH = 14
FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("LA DEA", "statua greca · nome ignoto", "card"), ("I TOMBAROLI", "scavatori · senza nome", "person"), ("L'INTERMEDIARIO", "siciliano · senza nome", "person"),
         ("L'UOMO DI CHIASSO", "condanna prescritta", "person"), ("IL MERCANTE", "Londra · senza nome", "person"), ("IL MUSEO", "Malibu · compra nel 1988", "card"),
         ("LA CURATRICE", "processo prescritto · mai condannata", "person"), ("MAGISTRATI E CARABINIERI", "Enna · Roma", "person")]
BXY = [(330, 400), (750, 400), (1170, 400), (1590, 400), (330, 720), (750, 720), (1170, 720), (1590, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (0, 7)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=220)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"handshake": "shake", "court": "court", "bag": "bundle34", "basilica": "court", "ear": "eye", "meeting": "openbook", "shield": "shield_ok", "tuxedo": "coat", "plates2": "dish", "money": "coin", "policecar": "eye"}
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
        n = int(p[0]); items = ["Statua greca di ~2.400 anni: marmo e calcare", "Scavata di nascosto, divisa in tre pezzi", "Getty 1988: 18 milioni di dollari", "La prova: il calcare siciliano", "2011: di nuovo ad Aidone"]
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
        sc.add(Img(cover_folder36(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 036", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "mor":
        mor_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("ISCRIVITI · OGNI GIORNO UN NUOVO CASO", (960, 700), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fig":
        sc.add(Figure(walk([(330, FY), (430, FY)], t0, 300), t0, t1, kind=p[0], s=1.0, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    else:
        raise ValueError(cmd)

def mor_el(sc, n, t0, t1):
    """SCENOGRAFIA PRINCIPALE: il crinale di Morgantina e la dea. 0 Cittadella e Siculi; 1 la città greca con teatro e agorà; 2 il sito saccheggiato;
    3 la dea al centro di un ambiente sacro; 4 la dea ricomposta a Malibu; 5 la dea rimontata ad Aidone; 6 la sala di Aidone con argenti e acroliti"""
    if n <= 2:
        sc.add(Pill("MORGANTINA · SERRA ORLANDO E CITTADELLA", (960, 250), t0, t1, size=40))
        sc.add(Icon("ridge", (960, 560), t0, t1, size=620), "pop")
        if n == 0:
            sc.add(Icon("house", (1420, 470), t0 + 0.3, t1, size=170, label="I SICULI"), "pop")
            sc.add(Figure(walk([(420, FY), (720, FY)], t0, 200), t0, t1, kind="man", s=0.8), "pop")
        elif n == 1:
            sc.add(Icon("theatre", (620, 520), t0 + 0.3, t1, size=230, label="TEATRO"), "pop")
            sc.add(Icon("temple", (960, 470), t0 + 0.5, t1, size=200, label="AGORÀ"), "pop")
            sc.add(Icon("wheat", (1300, 520), t0 + 0.7, t1, size=200, label="SANTUARI"), "pop")
        else:
            for j, x in enumerate((560, 900, 1260)):
                sc.add(Icon("hole", (x, 640), t0 + 0.3 + 0.3 * j, t1, size=150), "pop")
            sc.add(Figure(walk([(1700, FY), (1450, FY)], t0, 200), t0, t1, kind="worker", s=0.85, flip=-1, label="TOMBAROLI"), "pop")
            sc.add(Icon("spade", (1600, 470), t0 + 0.6, t1, size=150), "pop")
    elif n == 3:
        sc.add(Pill("UN AMBIENTE SACRO? · IPOTESI", (960, 250), t0, t1, size=40))
        for x in (520, 1400):
            sc.add(Icon("column", (x, 540), t0, t1, size=360), "pop")
        sc.add(Icon("goddess", (960, 560), t0 + 0.3, t1, size=420, label="AL CENTRO"), "pop")
        sc.add(Arrow((700, 760), (820, 700), t0 + 0.6, t1, color=RED)); sc.add(Arrow((1220, 760), (1100, 700), t0 + 0.6, t1, color=RED))
    elif n == 4:
        sc.add(Pill("MALIBU · CALIFORNIA", (960, 250), t0, t1, size=40))
        sc.add(Icon("seavilla", (560, 560), t0, t1, size=380), "pop")
        sc.add(Icon("goddess", (1180, 540), t0 + 0.3, t1, size=400, label="«AFRODITE»"), "pop")
        sc.add(Pill("$ 18 MLN · 1988", (1560, 420), t0 + 0.6, t1, size=40, accent=True))
    elif n == 5:
        sc.add(Pill("AIDONE · MUSEO ARCHEOLOGICO", (960, 250), t0, t1, size=40))
        sc.add(Icon("convent", (560, 560), t0, t1, size=360), "pop")
        sc.add(Icon("seisbase", (1240, 560), t0 + 0.3, t1, size=420, label="RIMONTATA · SCHEMA"), "pop")
        sc.add(Figure(walk([(1700, FY), (1550, FY)], t0, 200), t0, t1, kind="worker", s=0.8, flip=-1), "pop")
    else:
        sc.add(Pill("AIDONE · LE OPERE TORNATE", (960, 250), t0, t1, size=40))
        sc.add(Icon("goddess", (560, 560), t0, t1, size=380, label="LA DEA · 2011"), "pop")
        sc.add(Icon("vase", (1000, 580), t0 + 0.3, t1, size=260, label="ARGENTI · 2010"), "pop")
        sc.add(Icon("marble", (1400, 580), t0 + 0.6, t1, size=240, label="ACROLITI"), "pop")
    sc.add(Text("schema · luoghi, opere e sagome stilizzati, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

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
    sc.footer = F[h] + (" · documenti e schemi ricostruiti" if h not in (13, 14) else "")
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(36).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("La dea\nin *3 pezzi*", SERIF, 190, color=WHITE, lh=1.0)
    place(lay, im, (90, 170), "la")
    f2 = font(OSW, 250, 700)
    d.text((1430, 300), "$18 MLN", font=f2, fill=GOLD + (255,), anchor="mm", stroke_width=12, stroke_fill=(20, 18, 16, 255))
    place(lay, fx.icon("goddess3", 420), (1430, 690), "mm")
    st2 = stamp_img("CASO 036", size=60, rot=-8); place(lay, st2, (1760, 990), "mm")
    f = font(OSW, 60, 700); s_ = "MORGANTINA · MALIBU 1988"; tw = tl(d, s_, f)
    d.rectangle([90, 760, 90 + tw + 60, 880], fill=(230, 190, 40, 255))
    d.text((120, 820), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
