import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g57 import *
import g57, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

EN = "Wikipedia (Michele Sindona)"; FR = "Wikipedia (Franklin National Bank)"; AM = "Wikipedia (Giorgio Ambrosoli)"; IP = "Il Post (2014)"; BR = "Britannica"
TI = "TIME (2014)"; DS = "Domani (sentenza Corte d'Assise di Milano, 2024)"; DB = "Domani (A. Bolzoni, 2022)"; DC = "Domani (il crac, 2024)"; FQ = "Il Fatto Quotidiano (2026)"
F = {0: "Fonti: " + " · ".join([DS, DB, TI, IP, EN]),
     1: "Fonti: ricostruzione divulgativa del contesto · " + " · ".join([IP, DC]),
     2: "Fonti: " + " · ".join([EN, BR, IP]),
     3: "Fonti: " + " · ".join([IP, DC, EN, BR]),
     4: "Fonti: " + " · ".join([EN, BR, FR, TI, IP, DB]),
     5: "Fonti: " + " · ".join([EN, IP, FR, TI, DC, AM]),
     6: "Fonti: " + " · ".join([IP, AM, EN, BR, DC]),
     7: "Fonti: " + " · ".join([DS, DB, TI, DC]),
     8: "Fonti: " + " · ".join([DS, DB, TI]),
     9: "Fonti: " + " · ".join([DS, DB, IP]),
     10: "Fonti: " + " · ".join([DS, DB, TI, IP]),
     11: "Fonti: " + " · ".join([EN, BR, TI, IP, DC, FQ]),
     12: "Fonti: " + " · ".join([EN, BR, IP, FQ, FR]),
     13: "Fonti: " + " · ".join([DS, DB, EN, BR, IP, FQ, FR, TI]),
     14: "Fonti: ricostruzione divulgativa · Direttiva UE 2014/49 (garanzia dei depositi)",
     15: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "L'Italia del\n*boom*", 2: "Da Patti\na *Milano*", 3: "Le *banche*", 4: "L'*America*", 5: "Il *crollo*", 6: "Il *liquidatore*",
       7: "New York,\n*1979*", 8: "La *sparizione*", 9: "Il *viaggio*", 10: "Il *ritorno*", 11: "I *processi*", 12: "*Voghera*", 13: "Le domande\n*aperte*", 14: "La *lezione*", 15: "Il *verdetto*"}
LASTCH = 15

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("M. SINDONA", "finanziere · imputato", "x"), ("G. AMBROSOLI", "commissario liquidatore", "x"), ("J. BONAMICO", "il nome falso", "x"), ("J. MICELI CRIMI", "medico · complice", "x"), ("FRANKLIN N. B.", "banca USA · fallita 1974", "x"), ("BANCA PRIV. ITALIANA", "Milano · liquidata 1974", "x")]
BXY = [(420, 410), (960, 400), (1500, 410), (420, 715), (960, 725), (1500, 715)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=250)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"cog": "gear52", "man": "person51", "suit": "person51b", "chalk": "chalk51", "medal": "medal0", "register": "calc", "scale_t": "scalesok", "church": "church49", "door_x": "lock", "handshake": "shake", "court": "court", "bag": "bundle34", "ear": "eye", "meeting": "openbook", "shield": "shield_ok", "tuxedo": "coat", "plates2": "dish", "money": "coin"}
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
    elif k == "map" and len(p) > 2 and len(p[2].split(",")) > 1 and (lambda qs: max(WPL[q][0] for q in qs) - min(WPL[q][0] for q in qs) < 2.5 and max(WPL[q][1] for q in qs) - min(WPL[q][1] for q in qs) < 2.5)((p[2].split(",") if len(p) > 2 and p[2] else [p[0]])):
        pins = p[2].split(",") if len(p) > 2 and p[2] else [p[0]]
        route = p[3].split(">") if len(p) > 3 else []
        sc.add(Img(lmap_img(pins, route), (960, 560), t0, t1, anim="drop", rot=0), "paper")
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
        n = int(p[0]); items = ["Da Patti a Milano: l'impero", "1974: il crac in Italia e in USA", "Ambrosoli liquidatore · 1979", "2/8-16/10/1979: rapimento finto", "1980: 25 anni negli USA", "1985-86: condanne e morte"]
        sc.add(Check([(t0 - 5 if j < n - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(max(1, n))], (300, 300), t0, t1, size=40, width=860))
        ics = ["cbank", "bankx", "counts", "fakepass", "ballot65", "cell"]
        sc.add(Icon(ics[n - 1], (1460, 560), t0 + 0.5, t1, size=340, label=items[n - 1].upper()), "pop")
    elif k == "certi":
        items = ["Il crac del 1974", "La liquidazione e Ambrosoli", "Il finto rapimento, 1979", "I 25 anni negli USA", "Ergastolo e morte, 1986"]
        sc.add(Pill("I PUNTI CERTI", (960, 250), t0, t1, size=40, accent=True))
        sc.add(Check([(t0 + 0.4 * j, f"{j + 1}. {items[j]}") for j in range(5)], (300, 330), t0, t1, size=42, width=820))
        sc.add(Icon("folder", (1460, 560), t0 + 0.6, t1, size=320, label="NEI DOCUMENTI"), "pop")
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
        sc.add(Img(cover_folder57(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 057", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "route":
        n = int(arg); stops = ["Vienna", "Atene", "Puglia", "Palermo"]
        pts = stops[:max(1, n)]
        cen, ppd = (17.0, 42.8), 52.0
        routes = [dict(pts=[pts[j], pts[j + 1]], t=(t0 - 5 if j + 1 < n - 1 else t0 + 0.6), d=1.0, icon="person", color=RED) for j in range(len(pts) - 1)]
        sc.add(WorldMap(MAPB, [(t0, cen, ppd * 0.92), (t1 or a + dur, cen, ppd)], t0, t1,
                        pins=[dict(at=q, label=q.upper(), t=(t0 + 0.3 if j == len(pts) - 1 else t0 - 5), side=("l" if j % 2 else "r"), color=(RED if j == len(pts) - 1 else GOLD)) for j, q in enumerate(pts)] if n > 0 else [],
                        routes=routes, title="IL VIAGGIO DEL FINTO RAPITO · 1979 · " + MT))
        sc.add(Pill("DA NEW YORK A VIENNA, IN AEREO" if n <= 1 else ["", "", "DA VIENNA AD ATENE", "DALLA GRECIA ALLA PUGLIA, IN TRAGHETTO", "DALLA PUGLIA ALLA SICILIA, IN AUTO"][n], (960, 205), t0, t1, size=36, accent=True))
    elif k == "aula":
        aula(sc, int(arg), t0, t1, i)
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("OGNI GIORNO UN NUOVO CASO", (960, 640), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fig":
        lab_ = (p[1] if len(p) > 1 and p[1] else None); fx_ = min(1720, 1900 - 13 * len(lab_ or "") - 30)
        sc.add(Figure(walk([(fx_ + 60, FY), (fx_, FY)], t0, 300), t0, t1, kind=p[0], s=1.0, label=lab_, flip=-1), "pop")
    else:
        raise ValueError(cmd)

def lmap_img(pins, route):
    W_, H_ = 1400, 620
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
    km = 10 if span_x * 111 < 80 else 50; px = km / 111 * sc_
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

SETS = {
 1: ("ITALIA · 1945-1970 · SCHEMA", [("skyline", 560, 280, "MILANO"), ("cbank", 1000, 280, "LE BANCHE"), ("chartdown", 1420, 260, "LA BORSA")], "suit"),
 2: ("PATTI · 1920 · SCHEMA", [("villa", 560, 260, "PATTI"), ("university", 1000, 260, "LA LEGGE"), ("desk", 1420, 260, "LO STUDIO")], "suit"),
 3: ("MILANO · ANNI SESSANTA · SCHEMA", [("filiale", 560, 280, "LA PRIMA BANCA"), ("drawer", 1000, 260, "LE SOCIETÀ"), ("safe", 1420, 260, "I DEPOSITI")], "suit"),
 4: ("NEW YORK · 1972 · SCHEMA", [("skyline", 560, 300, "NEW YORK"), ("fed", 1000, 280, "LA FRANKLIN"), ("dollar", 1420, 240, "I DOLLARI")], "suit"),
 5: ("1974 · SCHEMA", [("chartdown", 560, 280, "LA BORSA"), ("bankx", 1000, 300, "IL FALLIMENTO"), ("safe", 1420, 260, "I PRELIEVI")], "police"),
 6: ("MILANO · 1974-1979 · SCHEMA", [("report30", 560, 260, "LE CARTE"), ("counts", 1000, 260, "I CONTI"), ("shield_ok", 1420, 260, "IL DOVERE")], "expert"),
 7: ("NEW YORK · 1979 · SCHEMA", [("skyline", 560, 300, "NEW YORK"), ("ballot65", 1000, 260, "L'ACCUSA"), ("fakepass", 1420, 260, "IL PIANO")], "suit"),
 8: ("2 AGOSTO 1979 · SCHEMA", [("plane", 560, 280, "IL VOLO"), ("phone2", 1000, 260, "LE TELEFONATE"), ("letter57", 1420, 260, "LE LETTERE")], "police"),
 9: ("AGOSTO-OTTOBRE 1979 · SCHEMA", [("ferry", 560, 280, "IL TRAGHETTO"), ("palazzo", 1000, 260, "IL NASCONDIGLIO"), ("legwound", 1420, 260, "LA FERITA")], "expert"),
 10: ("16 OTTOBRE 1979 · SCHEMA", [("skyline", 560, 300, "NEW YORK"), ("magnifier", 1000, 260, "LE INDAGINI"), ("handcuffs", 1420, 260, "LA CUSTODIA")], "police"),
 11: ("1980-1986 · SCHEMA", [("court", 560, 280, "I TRIBUNALI"), ("ballot65", 1000, 260, "65 CAPI"), ("gavel", 1420, 260, "LE SENTENZE")], "judge"),
 12: ("VOGHERA · MARZO 1986 · SCHEMA", [("cell", 560, 260, "IL CARCERE"), ("hospital", 1000, 280, "L'OSPEDALE"), ("question", 1420, 250, "I DUBBI")], "man"),
 13: ("IL FASCICOLO APERTO · SCHEMA", [("question", 560, 260, "LE DOMANDE"), ("folder", 1000, 250, "LE FONTI"), ("scale_tilt", 1420, 260, "LE VERSIONI")], "expert"),
 14: ("LA LEZIONE · SCHEMA", [("magnifier", 560, 260, "GUARDARE I CONTI"), ("safe", 1000, 260, "I RISPARMI"), ("shield_ok", 1420, 260, "LE REGOLE")], "man"),
 15: ("IL VERDETTO · SCHEMA", [("bankx", 560, 280, "IL CRAC"), ("fakepass", 1000, 260, "IL FINTO RAPIMENTO"), ("question", 1420, 250, "LA TUA OPINIONE")], "man"),
}
AULA = {0: "NEW YORK · TRIBUNALE FEDERALE · SCHEMA", 1: "NEW YORK · LE ACCUSE · SCHEMA", 2: "L'AULA · L'ACCUSA · SCHEMA", 3: "L'AULA · IL GIURAMENTO · SCHEMA",
        4: "L'AULA · LA DIFESA · SCHEMA", 5: "1980 · LA CONDANNA · SCHEMA", 6: "1984 · L'ESTRADIZIONE · SCHEMA", 7: "MILANO · TRIBUNALE · 1985 · SCHEMA", 8: "MILANO · CORTE D'ASSISE · SCHEMA", 9: "18 MARZO 1986 · LA SENTENZA · SCHEMA"}
def aula(sc, n, t0, t1, i):
    """SCENOGRAFIA PRINCIPALE: l'aula, che si riempie e cambia scena dopo scena"""
    sc.add(Pill(AULA[n], (960, 210), t0, t1, size=34))
    sc.add(Icon("commission", (960, 430), t0, t1, size=(420 if n < 7 else 480), label=None), "pop")
    if n in (1, 2, 3, 4, 5, 6):
        sc.add(Crowd((240, 640, 760, 880), 9 + n, t0 + 0.3, t1, s=0.34, seed=i))
    if n in (0, 2, 3, 4, 5):
        sc.add(Figure(walk([(1640, FY), (1560, FY)], t0, 200), t0 + 0.2, t1, kind="man", s=0.85, label="IMPUTATO", flip=-1), "pop")
    if n == 2:
        sc.add(Figure([(t0, 1180, FY)], t0 + 0.5, t1, kind="suit", s=0.85, label="L'ACCUSA"), "pop")
    if n == 3:
        sc.add(Figure(walk([(1100, FY), (1180, FY)], t0 + 0.4, 160), t0 + 0.4, t1, kind="worker", s=0.85, label="TESTIMONE"), "pop")
    if n == 4:
        sc.add(Figure([(t0, 1180, FY)], t0 + 0.5, t1, kind="suit", s=0.85, label="LA DIFESA"), "pop")
    if n == 5:
        sc.add(Stamp("25 ANNI", (1460, 470), t0 + 0.6, t1, size=110, rot=-10))
    if n == 6:
        sc.add(Icon("plane", (1400, 640), t0 + 0.4, t1, size=300, label="DAGLI USA ALL'ITALIA"), "pop")
    if n == 7:
        sc.add(Icon("scale54", (1450, 640), t0 + 0.4, t1, size=280, label="LA BANCAROTTA"), "pop")
    if n == 8:
        sc.add(Icon("law", (1450, 640), t0 + 0.4, t1, size=280, label="IL PROCESSO AMBROSOLI"), "pop")
    if n == 9:
        sc.add(Icon("gavel", (1450, 640), t0 + 0.4, t1, size=300, label="ERGASTOLO · PRIMO GRADO"), "pop")
    sc.add(Text("schema · aula e persone come sagome stilizzate, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI (13)"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
        if ic == "crowd":
            sc.add(Crowd((1200, 420, 1640, 780), 10, t0 + 0.6, t1, s=0.4, seed=n)); continue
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
    sc.footer = F[h] + " · documenti e schemi ricostruiti"
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(57).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Il rapimento\n*finto*", SERIF, 170, color=WHITE, lh=1.0)
    place(lay, im, (90, 160), "la")
    f9 = font(SERIF, 520); d.text((1420, 500), "75", font=f9, fill=(230, 190, 40, 255), anchor="mm")
    d.text((1420, 820), "GIORNI", font=font(OSW, 130, 700), fill=WHITE + (255,), anchor="mm")
    place(lay, fx.icon("fakepass", 260), (1790, 330), "mm")
    st2 = stamp_img("CASO 057", size=60, rot=-8); place(lay, st2, (1760, 110), "mm")
    f = font(OSW, 100, 700); s_ = "1979"; tw = tl(d, s_, f)
    d.rectangle([90, 660, 90 + tw + 60, 785], fill=(230, 190, 40, 255))
    d.text((120, 722), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
