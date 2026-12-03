import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from gal import *
import gal, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

MG = "Museo Galileo"; BR = "Britannica"; HC = "History.com"; PBS = "PBS NewsHour (2022)"; SH = "Univ. di St Andrews (MacTutor)"
OSU = "Ohio State Univ. (Origins, 2016)"; AST = "Astronomy (2025)"; SA = "Scientific American (M. Livio)"; CT = "Christianity Today"; AL = "Aleteia (2024)"
MPG = "Max Planck Gesellschaft"; WH = "World History Encyclopedia"; EB = "EBSCO Research Starters"
F = {0: "Fonti: " + " · ".join([MG, BR, PBS, AST, SA]),
     1: "Fonti: " + " · ".join([BR, HC, OSU, SH]),
     2: "Fonti: " + " · ".join([MG, MPG, WH, EB, BR]),
     3: "Fonti: " + " · ".join([PBS, OSU, MG, MPG, WH, EB, SH]),
     4: "Fonti: " + " · ".join([OSU, PBS, HC, SH, MG, BR]),
     5: "Fonti: " + " · ".join([PBS, BR, SH, OSU, MG, WH, HC]),
     6: "Fonti: " + " · ".join([PBS, OSU, MG, MPG, BR, SH]),
     7: "Fonti: " + " · ".join([BR, SH, MG, HC, AST]),
     8: "Fonti: " + " · ".join([MG, MPG, SH, BR, HC, OSU, PBS, AST]),
     9: "Fonti: " + " · ".join([MG, SH, HC, PBS, AST, BR, MPG, EB]),
     10: "Fonti: " + " · ".join([MG, BR, EB, WH, MPG, HC, PBS]),
     11: "Fonti: " + " · ".join([SA, BR]),
     12: "Fonti: " + " · ".join([OSU, MPG, EB, AL, CT, AST, SH]),
     13: "Fonti: " + " · ".join([BR, AST, MPG, MG, EB, SA]),
     14: "Fonti: ricostruzione divulgativa · " + " · ".join([CT, AL]),
     15: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "Il cielo\n*di allora*", 2: "Il *professore*", 3: "Il *cannocchiale*", 4: "I *protagonisti*", 5: "Il primo\n*avvertimento*", 6: "Il papa\n*amico*", 7: "Il *libro*",
       8: "Il *processo*", 9: "La *sentenza*", 10: "*Arcetri*", 11: "Eppur\n*si muove*", 12: "*359* anni", 13: "Le domande\n*aperte*", 14: "La *lezione*", 15: "Il *verdetto*"}
LASTCH = 15

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("GALILEO GALILEI", "lo scienziato", "person"), ("ROBERTO BELLARMINO", "il cardinale del 1616", "person"),
         ("URBANO VIII", "il papa amico", "person"), ("VINCENZO MACULANO", "l'inquisitore", "person"),
         ("SUOR MARIA CELESTE", "la figlia", "person")]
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
        n = int(p[0]); items = ["Un tribunale giudica fatti, non teorie", "Distinguere un testo dalla sua interpretazione", "La scienza si corregge con le prove", "Prove documentali e diritto di difesa", "Riconoscere un errore conta, anche tardi"]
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
        sc.add(Img(cover_folder43(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 043", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("OGNI GIORNO UN NUOVO CASO", (960, 640), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fig":
        sc.add(Figure(walk([(330, FY), (430, FY)], t0, 300), t0, t1, kind=p[0], s=1.0, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    else:
        raise ValueError(cmd)

SETS = {
 0: ("IL CIELO DEL CINQUECENTO · SCHEMA", [("geocen", 560, 330, "LA TERRA AL CENTRO"), ("helio", 1000, 330, "IL SOLE AL CENTRO?"), ("oldbook", 1420, 240, "LE AUTORITÀ")], "man"),
 1: ("PISA E PADOVA · SCHEMA", [("institute", 560, 300, "L'UNIVERSITÀ"), ("calc", 1000, 280, "LA MATEMATICA"), ("inclined", 1420, 250, "IL MOTO")], "expert"),
 2: ("IL CANNOCCHIALE · 1609-1610 · SCHEMA", [("telescope", 560, 330, "LO STRUMENTO"), ("moonmount", 1000, 300, "LA LUNA"), ("jupiter", 1420, 260, "GIOVE")], "expert"),
 3: ("FIRENZE E ROMA · 1613-1616 · SCHEMA", [("envelope", 560, 280, "LE LETTERE"), ("court", 1000, 320, "IL SANT'UFFIZIO"), ("cardinal", 1420, 260, "BELLARMINO")], "man"),
 4: ("ROMA · IL NUOVO PAPA · 1623 · SCHEMA", [("cardinal", 560, 300, "URBANO VIII"), ("oldbook", 1000, 280, "IL SAGGIATORE"), ("tide", 1420, 250, "LE MAREE")], "expert"),
 5: ("FIRENZE · IL DIALOGO · 1632 · SCHEMA", [("dialogue", 560, 320, "IL LIBRO"), ("certificate", 1000, 280, "IL PERMESSO"), ("helio", 1420, 260, "COPERNICO")], "man"),
 6: ("ROMA · IL PROCESSO · 1633 · SCHEMA", [("court", 560, 320, "IL TRIBUNALE"), ("scroll", 1000, 290, "IL FOGLIO DEL 1616"), ("dialogue", 1420, 250, "IL LIBRO")], "judge"),
 7: ("ROMA · 22 GIUGNO 1633 · SCHEMA", [("scroll", 560, 300, "LA SENTENZA"), ("kneel", 1000, 320, "L'ABIURA"), ("bars", 1420, 250, "LA PENA")], "judge"),
 8: ("ARCETRI · 1633-1642 · SCHEMA", [("villa43", 560, 320, "IL GIOIELLO"), ("convent", 1000, 280, "SAN MATTEO"), ("oldbook", 1420, 240, "L'ULTIMO LIBRO")], "expert"),
 9: ("LA LEGGENDA · SCHEMA", [("question", 560, 300, "LA FRASE"), ("frame_empty", 1000, 300, "IL DIPINTO"), ("oldbook", 1420, 240, "BARETTI 1757")], "man"),
 10: ("DAL 1633 AL 1992 · SCHEMA", [("hourglass", 560, 300, "IL TEMPO"), ("oldbook", 1000, 280, "L'INDICE"), ("openbook", 1420, 250, "IL DISCORSO")], "expert"),
 11: ("IL FASCICOLO APERTO · SCHEMA", [("question", 560, 300, "LE DOMANDE"), ("scroll", 1000, 290, "IL 1616"), ("folder", 1420, 250, "LE FONTI")], "expert"),
 12: ("LA LEZIONE · SCHEMA", [("court", 560, 300, "I FATTI"), ("magnifier", 1000, 290, "LE PROVE"), ("shield_ok", 1420, 250, "LE GARANZIE")], "man"),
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
    bg = make_bg(43).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("La Terra\n*gira*", SERIF, 230, color=WHITE, lh=1.0)
    place(lay, im, (90, 120), "la")
    place(lay, fx.icon("helio", 440), (1430, 340), "mm")
    f2 = font(OSW, 250, 700)
    d.text((1430, 790), "359 ANNI", font=f2, fill=GOLD + (255,), anchor="mm", stroke_width=14, stroke_fill=(20, 18, 16, 255))
    st2 = stamp_img("CASO 043", size=60, rot=-8); place(lay, st2, (1760, 110), "mm")
    f = font(OSW, 96, 700); s_ = "CONDANNATO"; tw = tl(d, s_, f)
    d.rectangle([90, 760, 90 + tw + 60, 895], fill=(230, 190, 40, 255))
    d.text((120, 828), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
