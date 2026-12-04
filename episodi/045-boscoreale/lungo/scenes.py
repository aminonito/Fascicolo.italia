import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from bos import *
import bos, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WIT = "Wikipedia (IT)"; WEN = "Wikipedia (EN)"; BAR = "Louvre · F. Baratte (catalogo, INHA)"; ASC = "G. C. Ascione (carte d'archivio)"; ROM = "romanoimpero.com"
OPU = "Antiquarium di Boscoreale (opuscolo)"; PAP = "Parco archeologico di Pompei"; PIP = "Pompeii in Pictures"; MET = "Metropolitan Museum"; THN = "Thomas Numismatics"
IMR = "Imperium Romanum"; HH = "History Hit"; WHE = "World History Edu"; NOR = "Normattiva"
F = {0: "Fonti: " + " · ".join([WIT, WEN, BAR, ASC, ROM, PAP]),
     1: "Fonti: " + " · ".join([MET, PAP, HH, PIP, WEN]),
     2: "Fonti: " + " · ".join([WIT, ROM, PAP, PIP, BAR, WEN, HH]),
     3: "Fonti: " + " · ".join([ASC, ROM, WIT, BAR, THN, OPU]),
     4: "Fonti: " + " · ".join([WIT, ASC, ROM, OPU, PIP]),
     5: "Fonti: " + " · ".join([WIT, WEN, ASC, ROM, OPU, BAR, PIP, WHE]),
     6: "Fonti: " + " · ".join([PAP, WIT, WEN, BAR, PIP, THN, IMR, WHE, ROM]),
     7: "Fonti: " + " · ".join([ASC, ROM, OPU, THN, BAR]),
     8: "Fonti: " + " · ".join([BAR, WIT, WEN, ROM, PAP, IMR, PIP, HH, "INHA (2021)"]),
     9: "Fonti: " + " · ".join([ASC, ROM, OPU, WEN]),
     10: "Fonti: " + " · ".join([ASC, ROM, OPU, WIT, PIP]),
     11: "Fonti: " + " · ".join([MET, ROM, OPU, PAP]),
     12: "Fonti: " + " · ".join([ASC, WEN, NOR, "L. 364/1909", "D.lgs. 42/2004"]),
     13: "Fonti: " + " · ".join([ASC, ROM, WIT, WEN, PAP, BAR]),
     14: "Fonti: ricostruzione divulgativa · " + " · ".join(["D.lgs. 42/2004 (artt. 90-92)", ASC]),
     15: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "Il Vesuvio\n*e le ville*", 2: "La *Pisanella*", 3: "I *protagonisti*", 4: "Gli scavi\n*dei De Prisco*", 5: "La *scoperta*", 6: "Che cosa\n*c'era*", 7: "La fuga\n*a Parigi*",
       8: "Il barone\n*e il Louvre*", 9: "Lo *scandalo*", 10: "Come\n*finisce*", 11: "Gli *affreschi*", 12: "La *legge*", 13: "Le domande\n*aperte*", 14: "La *lezione*", 15: "Il *verdetto*"}
LASTCH = 15

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("VINCENZO DE PRISCO", "lo scavo privato", "person"), ("MICHELE FINELLI", "il capomastro", "person"),
         ("ERCOLE CANESSA", "l'antiquario", "person"), ("EDMOND DE ROTHSCHILD", "il compratore", "person"),
         ("GIULIO DE PETRA", "il museo di Napoli", "person")]
BXY = [(420, 420), (960, 400), (1500, 420), (700, 720), (1240, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=300)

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
    h = SCENES_H[i][0]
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
        n = int(p[0]); items = ["Le regole contano", "Se trovi qualcosa, non toccarlo", "Tutelare costa", "Carte e racconti non sono la stessa cosa", "Chi compra chieda la provenienza"]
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
        sc.add(Img(cover_folder45(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 045", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "plan":
        sc.add(Icon("villaplan" + arg, (960, 560), t0, t1, size=600, label="VILLA DELLA PISANELLA · PIANTA SEMPLIFICATA · NON IN SCALA"), "paper")
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("OGNI GIORNO UN NUOVO CASO", (960, 640), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fig":
        lab_ = (p[1] if len(p) > 1 and p[1] else None); fx_ = max(200, 13 * len(lab_ or "") + 30)
        sc.add(Figure(walk([(fx_ - 60, FY), (fx_, FY)], t0, 300), t0, t1, kind=p[0], s=1.0, label=lab_), "pop")
    else:
        raise ValueError(cmd)

SETS = {
 0: ("IL VESUVIO · 79 D.C. · SCHEMA", [("vesuvio", 560, 320, "IL VULCANO"), ("facade", 1000, 280, "POMPEI"), ("villa45", 1420, 260, "LE VILLE")], "man"),
 1: ("BOSCOREALE · CONTRADA PISANELLA · SCHEMA", [("villa45", 560, 320, "LA VILLA"), ("dolia", 1000, 280, "LA CANTINA"), ("hole", 1420, 240, "LO SCAVO")], "worker"),
 2: ("LA BACHECA · 1895 · SCHEMA", [("shovel_dig", 560, 280, "LO SCAVO"), ("museum", 1000, 280, "I MUSEI"), ("franchi", 1420, 260, "IL MERCATO")], "expert"),
 3: ("BOSCOREALE · 1894 · SCHEMA", [("shovel_dig", 560, 300, "GLI SCAVI"), ("lawbook", 1000, 280, "LE LEGGI"), ("goddess", 1420, 240, "I PRIMI REPERTI")], "worker"),
 4: ("LA CANTINA · APRILE 1895 · SCHEMA", [("dolia", 560, 300, "LA CANTINA"), ("lantern", 1000, 280, "LA NOTTE?"), ("cistern", 1420, 260, "IL TESORO")], "worker"),
 5: ("IL TESORO · SCHEMA · NON LE OPERE", [("silverset", 560, 320, "GLI ARGENTI"), ("aurei", 1000, 280, "LE MONETE"), ("cupskel", 1420, 260, "LE COPPE")], "expert"),
 6: ("VERSO PARIGI · 1895 · SCHEMA", [("crate45", 560, 300, "LA CASSA"), ("train", 1000, 280, "IL VIAGGIO"), ("museum", 1420, 260, "IL LOUVRE")], "suit"),
 7: ("PARIGI · 1895 · SCHEMA", [("franchi", 560, 300, "IL PREZZO"), ("td:DONO/1895", 1000, 290, "IL DONO"), ("vitrine45", 1420, 260, "IL MUSEO")], "suit"),
 8: ("NAPOLI E ROMA · 1895 · SCHEMA", [("newspaper", 560, 300, "I GIORNALI"), ("capitol", 1000, 290, "IL PARLAMENTO"), ("museum", 1420, 250, "IL MUSEO")], "expert"),
 9: ("LA GIUSTIZIA · 1895-1896 · SCHEMA", [("court", 560, 320, "IL TRIBUNALE"), ("td:ACCORDO/1896", 1000, 290, "L'ACCORDO"), ("shovel_dig", 1420, 250, "GLI SCAVI")], "judge"),
 10: ("LA VILLA DIPINTA · SCHEMA", [("fresco45", 560, 320, "LE PARETI"), ("crate45", 1000, 280, "LA VENDITA"), ("museum", 1420, 250, "NEW YORK")], "expert"),
 11: ("LA LEGGE · 1902 · SCHEMA", [("law1902", 560, 320, "1902"), ("lawbook", 1000, 280, "1909"), ("capitol", 1420, 250, "LO STATO")], "man"),
 12: ("IL FASCICOLO APERTO · SCHEMA", [("question", 560, 300, "LE DOMANDE"), ("silverset", 1000, 300, "IL TESORO"), ("folder", 1420, 250, "LE FONTI")], "expert"),
 13: ("LA LEZIONE · SCHEMA", [("lawbook", 560, 300, "LE REGOLE"), ("magnifier", 1000, 290, "I DOCUMENTI"), ("shield_ok", 1420, 250, "LA TUTELA")], "man"),
}
def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI (13)"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
        sc.add(Icon(IC(ic), (x, 560), t0 + 0.3 * k, t1, size=sz, label=(lab or None)), "pop"); k += 1
    if fig == "judge":
        sc.add(Figure([(t0, 1720, FY)], t0 + 0.3, t1, kind="judge", s=0.8, flip=-1), "pop")
    else:
        sc.add(Figure(walk([(1800, FY), (1660, FY)], t0, 160), t0, t1, kind=fig, s=0.8, flip=-1), "pop")
    sc.add(Text("schema · luoghi, oggetti e persone come sagome stilizzate, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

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
            sc.add(Stamp(arg, (1440, 345), t, t1, size=(96 if len(arg) <= 16 else int(96 * 16 / len(arg))), rot=-9))
        elif k == "fig":
            stage(sc, cmd, t, t1, a, dur, i)
    for w in words:
        if w[0].lower().startswith("iscrivit"):
            sc.add(SubBell((1480, 835), a + w[1] - 0.1, 4.0), "pop"); break
    sc.footer = F[h] + (" · documenti e schemi ricostruiti" if h not in (14, 15) else "")
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(45).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Tesoro\nal *Louvre*", SERIF, 230, color=WHITE, lh=1.0)
    place(lay, im, (90, 120), "la")
    place(lay, fx.icon("cupskel", 470), (1440, 330), "mm")
    f2 = font(OSW, 230, 700)
    d.text((1440, 790), "500.000", font=f2, fill=GOLD + (255,), anchor="mm", stroke_width=14, stroke_fill=(20, 18, 16, 255))
    d.text((1440, 965), "FRANCHI", font=font(OSW, 80, 700), fill=WHITE + (255,), anchor="mm", stroke_width=8, stroke_fill=(20, 18, 16, 255))
    st2 = stamp_img("CASO 045", size=60, rot=-8); place(lay, st2, (1760, 110), "mm")
    f = font(OSW, 96, 700); s_ = "DA POMPEI"; tw = tl(d, s_, f)
    d.rectangle([90, 760, 90 + tw + 60, 895], fill=(230, 190, 40, 255))
    d.text((120, 828), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
