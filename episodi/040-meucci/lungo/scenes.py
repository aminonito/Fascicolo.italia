import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from mcc import *
import mcc, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WIK = "Wikipedia (Antonio Meucci)"; IEE = "IEEE-USA InSight (F. Nebeker, 2008)"; CN = "Comitato nazionale bicentenario (MiC)"; FOC = "Focus (2023)"; AGI = "AGI (2026)"
HR = "Camera USA, H.Res. 269 (2002)"; HNN = "History News Network (2002)"; CBS = "CBS New York (2016)"; PT = "Physics Today (R. Molteni, 2012)"; CAT = "dichiarazioni giurate 1880-1886 (NARA, trascr. B. Catania)"
F = {0: "Fonti: " + " · ".join([HR, AGI, WIK, IEE]),
     1: "Fonti: " + " · ".join([WIK, IEE, CN, FOC, AGI]),
     2: "Fonti: " + " · ".join([WIK, FOC, AGI, IEE, CN, CBS]),
     3: "Fonti: " + " · ".join([WIK, FOC, AGI, IEE, CBS, CN]),
     4: "Fonti: " + " · ".join([HR, IEE, WIK, PT, CN, FOC]),
     5: "Fonti: " + " · ".join([WIK, FOC, AGI, HR, IEE, PT, CAT]),
     6: "Fonti: " + " · ".join([WIK, AGI, IEE, CN, HR, CAT]),
     7: "Fonti: " + " · ".join([WIK, AGI, FOC, CN, HR]),
     8: "Fonti: " + " · ".join([AGI, WIK, HR, IEE, HNN, FOC, CAT]),
     9: "Fonti: " + " · ".join([AGI, WIK, FOC, CN, HR, CAT]),
     10: "Fonti: " + " · ".join([WIK, IEE, CN, HR, AGI]),
     11: "Fonti: " + " · ".join([HR, HNN, WIK, FOC, CN]),
     12: "Fonti: " + " · ".join([WIK, CN, HNN, IEE, CAT]),
     13: "Fonti: ricostruzione divulgativa · " + " · ".join([HR, WIK]),
     14: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "Firenze e\nil *teatro*", 2: "*L'Avana*", 3: "*Staten Island*", 4: "La voce\nnel *filo*", 5: "La *povertà*",
       6: "Il *caveat*", 7: "I documenti\n*spariti*", 8: "Il brevetto\ndi *Bell*", 9: "Il *processo*", 10: "La *fine*",
       11: "Il *2002*", 12: "Le domande\n*aperte*", 13: "La *lezione*", 14: "Il *verdetto*"}
LASTCH = 14

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("ANTONIO MEUCCI", "inventore · 1808-1889", "person"), ("ESTER MOCHI", "la moglie", "person"), ("A. BERTOLINO", "l'amico · i rinnovi", "person"),
         ("EDWARD B. GRANT", "American District Telegraph", "person"), ("A. G. BELL", "brevetto 1876", "person"), ("SETH BECKWITH", "Globe Telephone", "person"),
         ("W. J. WALLACE", "il giudice · 1887", "person"), ("H.RES. 269", "Camera USA · 2002", "card")]
BXY = [(330, 400), (750, 400), (1170, 400), (1590, 400), (330, 720), (750, 720), (1170, 720), (1590, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (0, 2), (0, 3), (3, 4), (0, 5), (5, 6), (6, 7)]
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
        n = int(p[0]); items = (["Le scadenze contano", "Tenere copia di tutto", "Descrivere l'idea in modo chiaro", "Farsi aiutare da chi conosce le regole", "Distinguere i fatti dagli slogan"] if h == 13 else (["Un'idea portata avanti da anni", "Un caveat che la protegge", "Copia consegnata a una società"] if h == 7 else (["Riconoscere la vita e i risultati", "Riconoscere il suo lavoro sul telefono"] if h == 11 else ["1871: il caveat del telettrofono", "1874: scade per 10 dollari", "1876: il brevetto di Bell", "1887: la sentenza dà ragione alla Bell", "1897: causa del governo ritirata"])))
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
        sc.add(Img(cover_folder40(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 040", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("ISCRIVITI · OGNI GIORNO UN NUOVO CASO", (960, 700), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fig":
        sc.add(Figure(walk([(330, FY), (430, FY)], t0, 300), t0, t1, kind=p[0], s=1.0, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    else:
        raise ValueError(cmd)

SETS = {
 0: ("FIRENZE · IL TEATRO DELLA PERGOLA · SCHEMA", [("theatre", 560, 360, "IL TEATRO"), ("tubes", 1020, 300, "TUBI ACUSTICI"), ("crown", 1420, 240, "IL GRANDUCATO")], "worker"),
 1: ("FIRENZE · LA POLITICA · SCHEMA", [("prison", 560, 340, "IL CARCERE"), ("crown", 1000, 280, "IL GRANDUCA"), ("folder", 1420, 260, "I PRECEDENTI")], "police"),
 2: ("L'AVANA · TEATRO E LABORATORIO · SCHEMA", [("theatre", 560, 340, "TEATRO TACÓN"), ("battery", 1010, 300, "LE PILE"), ("spark", 1420, 240, "LA SCARICA")], "worker"),
 3: ("STATEN ISLAND · LA CASA DI CLIFTON · SCHEMA", [("house", 560, 360, "LA CASA"), ("candle", 1010, 300, "LE CANDELE"), ("redshirt", 1420, 240, "GLI ESULI")], "man"),
 4: ("IL LABORATORIO E LA CAMERA DI ESTER · SCHEMA", [("lab", 520, 320, "IL LABORATORIO"), ("cable", 900, 260, "IL FILO"), ("telettrofono", 1220, 260, "SCHEMA"), ("bed", 1560, 240, "LA CAMERA")], "expert"),
 5: ("LA POVERTÀ · CLIFTON · SCHEMA", [("factory_x", 560, 330, "LA FABBRICA CHIUSA"), ("poorbox", 1010, 300, "L'AIUTO"), ("ferry", 1420, 260, "IL TRAGHETTO")], "man"),
 6: ("L'UFFICIO BREVETTI · SCHEMA", [("caveat", 560, 340, "IL CAVEAT"), ("dollar", 1010, 300, "$ 10 L'ANNO"), ("hourglass", 1420, 260, "LA SCADENZA")], "suit"),
 7: ("LA SOCIETÀ TELEGRAFICA · NEW YORK · SCHEMA", [("telegram", 560, 330, "LE LINEE"), ("folder", 1010, 300, "I DOCUMENTI"), ("emptyfolder", 1420, 260, "PERSI?")], "suit"),
 8: ("IL BREVETTO DEL 1876 · SCHEMA", [("patentdoc", 560, 340, "IL BREVETTO"), ("bulbtelephone", 1010, 300, "IL TELEFONO"), ("calc", 1420, 240, "LE DATE")], "expert"),
 9: ("IN TRIBUNALE · SCHEMA", [("court", 560, 340, "IL TRIBUNALE"), ("scales", 1000, 300, "CHI HA RAGIONE?"), ("lawbook", 1410, 260, "LE CAUSE")], "judge"),
 10: ("WASHINGTON · LA CAMERA · SCHEMA", [("capitol", 560, 360, "LA CAMERA USA"), ("doc_placeholder", 0, 0, ""), ("question", 1420, 240, "CHE COSA DICE?")], "suit"),
 11: ("IL FASCICOLO APERTO · SCHEMA", [("telettrofono", 560, 330, "IL TELETTROFONO"), ("question", 1000, 280, "LE DOMANDE"), ("bulbtelephone", 1420, 280, "IL TELEFONO")], "expert"),
 12: ("LA LEZIONE · SCHEMA", [("caveat", 560, 330, "UN'IDEA"), ("hourglass", 1000, 280, "UNA SCADENZA"), ("folder", 1420, 260, "LE COPIE")], "man"),
}
def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI: 0 teatro di Firenze; 1 la politica; 2 L'Avana; 3 la casa di Clifton; 4 laboratorio e camera; 5 la povertà; 6 l'ufficio brevetti;
    7 la società telegrafica; 8 il brevetto di Bell; 9 il tribunale; 10 la Camera USA; 11 le domande; 12 la lezione"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
        if ic == "doc_placeholder":
            sc.add(Img(doc_typed(380, 300, "H. RES. 269", ["11 giugno 2002", "Camera USA"], seed=n), (1000, 560), t0 + 0.3, t1, anim="drop", rot=-2), "paper"); k += 1; continue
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
            sc.add(Stamp(arg, (1420, 300), t, t1, size=(96 if len(arg) <= 16 else int(96 * 16 / len(arg))), rot=-9))
        elif k == "fig":
            stage(sc, cmd, t, t1, a, dur, i)
    sc.footer = F[h] + (" · documenti e schemi ricostruiti" if h not in (13, 14) else "")
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(40).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("L'inventore\n*povero*", SERIF, 180, color=WHITE, lh=1.0)
    place(lay, im, (90, 190), "la")
    f2 = font(OSW, 400, 700)
    d.text((1430, 360), "$10", font=f2, fill=GOLD + (255,), anchor="mm", stroke_width=16, stroke_fill=(20, 18, 16, 255))
    place(lay, fx.icon("telettrofono", 330), (1450, 790), "mm")
    st2 = stamp_img("CASO 040", size=60, rot=-8); place(lay, st2, (1730, 985), "mm")
    f = font(OSW, 66, 700); s_ = "IL TELEFONO?"; tw = tl(d, s_, f)
    d.rectangle([90, 700, 90 + tw + 60, 830], fill=(230, 190, 40, 255))
    d.text((120, 765), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
