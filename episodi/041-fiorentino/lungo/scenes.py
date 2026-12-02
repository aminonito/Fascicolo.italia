import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from fio import *
import fio, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

IP = "Il Post (7/11/2025)"; SM = "Smithsonian (2025)"; EN = "Euronews (6/11/2025)"; FP = "Fanpage (2025)"; S24 = "Il Sole 24 Ore (13/11/2025)"
LN = "La Nazione (2025)"; IG = "Il Giornale (18/11/2025)"; MI = "Money.it (2025)"; DB = "Daily Beast (2025)"; PA = "Panorama (2025)"
BR = "Britannica (Florentine Diamond)"; LA = "Lang Antiques"; MD = "Museum Diamonds"; BRK = "Britannica (Carlo I)"; WK = "Wikipedia (Carlo I d'Austria)"; HB = "habsburger.net"
FA = "Finestre sull'Arte"; MB = "michelangelobuonarrotietornato (2021)"; HOI = "historyofinformation.com"
F = {0: "Fonti: " + " · ".join([SM, FP, IP, EN]),
     1: "Fonti: " + " · ".join([IP, SM, EN, FP, LN, LA, BR, PA, IG, MI]),
     2: "Fonti: " + " · ".join([BR, LN, FP, EN, LA]),
     3: "Fonti: " + " · ".join([IP, SM, LN, MI, LA, MD, FP]),
     4: "Fonti: " + " · ".join([FA, IG, MI, MB, HOI, S24, LN]),
     5: "Fonti: " + " · ".join([BR, SM, S24, LA, FP, IG, PA, MI, LN]),
     6: "Fonti: " + " · ".join([BRK, WK, HB, S24, MI, LN, IG]),
     7: "Fonti: " + " · ".join([WK, HB, BRK, S24, IG, IP]),
     8: "Fonti: " + " · ".join([IP, SM, EN, IG, MI, LA, HB, FP]),
     9: "Fonti: " + " · ".join([BRK, IP, EN, FP, IG, PA, SM, MI, S24]),
     10: "Fonti: " + " · ".join([SM, IG, DB, PA, S24, MI]),
     11: "Fonti: " + " · ".join([IP, IG, EN, SM, FP, PA, S24, MI, DB, LN]),
     12: "Fonti: " + " · ".join([IP, S24, SM, IG, MI]),
     13: "Fonti: " + " · ".join([LN, LA, FP, S24, IP, SM, IG, MI]),
     14: "Fonti: ricostruzione divulgativa · " + " · ".join([S24, PA, IG]),
     15: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "La *pietra*", 2: "Le *leggende*", 3: "I *Medici*", 4: "Il patto\ndel *1737*", 5: "*Vienna*", 6: "Il *1918*", 7: "L'*esilio*",
       8: "La *sparizione*", 9: "La fuga\ndi *Zita*", 10: "Il *segreto*", 11: "La *rivelazione*", 12: "Di chi *è?*",
       13: "Le domande\n*aperte*", 14: "La *lezione*", 15: "Il *verdetto*"}
LASTCH = 15

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("ZITA", "ex imperatrice · 1892-1989", "person"), ("ROBERTO", "figlio · conosce il segreto", "person"), ("RODOLFO", "figlio · conosce il segreto", "person"),
         ("KARL VON HABSBURG", "nipote · informato nel 2024", "person"), ("LORENZ", "figlio di Roberto", "person"), ("SIMEON", "figlio di Rodolfo", "person"),
         ("C. KÖCHERT", "gioielliere · perizia", "person"), ("IL FIORENTINO", "137 carati", "card")]
BXY = [(330, 400), (750, 400), (1170, 400), (1590, 400), (330, 720), (750, 720), (1170, 720), (1590, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (0, 2), (1, 4), (2, 5), (0, 3), (3, 6), (6, 7)]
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
        n = int(p[0]); items = ["Una leggenda non è una prova", "Documentare: foto e descrizioni", "Tenere gli inventari", "Un bene ha anche una storia legale", "Provenienza dubbia: Carabinieri TPC"]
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
        sc.add(Img(cover_folder41(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 041", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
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
 0: ("LA PIETRA · SCHEMA", [("florentiner", 560, 360, "IL FIORENTINO"), ("scaleweigh", 1010, 300, "IL PESO"), ("magnifier", 1420, 260, "LE FACCETTE")], "expert"),
 1: ("LE LEGGENDE · SCHEMA", [("helmet", 560, 330, "BORGOGNA"), ("mitre", 1000, 290, "ROMA"), ("ship", 1420, 260, "GOA")], "man"),
 2: ("FIRENZE · LA CORTE DEI MEDICI · SCHEMA", [("crown", 560, 340, "I GRANDUCHI"), ("florentiner", 1000, 300, "LA PIETRA"), ("frame_empty", 1420, 260, "LE COLLEZIONI")], "suit"),
 3: ("FIRENZE · 1737 · SCHEMA", [("pact", 560, 360, "IL PATTO"), ("museum", 1000, 300, "LE GALLERIE"), ("signature", 1420, 250, "LA FIRMA")], "man"),
 4: ("VIENNA · LA CAMERA DEL TESORO · SCHEMA", [("vitrine", 560, 350, "LA VETRINA"), ("crown", 1000, 300, "LA CORONA"), ("spilla", 1420, 260, "LA SPILLA")], "guard"),
 5: ("VIENNA · NOVEMBRE 1918 · SCHEMA", [("crown", 560, 330, "L'IMPERO"), ("broken", 1000, 290, "LA FINE"), ("diamonds", 1420, 260, "I GIOIELLI")], "suit"),
 6: ("L'ESILIO · SVIZZERA E MADERA · SCHEMA", [("train", 560, 330, "IL TRENO"), ("swiss", 1000, 290, "LA SVIZZERA"), ("island", 1420, 260, "MADERA")], "suit"),
 7: ("LE TRACCE PERSE · SCHEMA", [("magnifier", 560, 330, "LE TRACCE"), ("mask", 1000, 290, "FURTO?"), ("scissors", 1420, 260, "TAGLIO?")], "police"),
 8: ("LA FUGA DEL 1940 · SCHEMA", [("cardsuitcase", 560, 340, "LA VALIGIA"), ("ship", 1000, 300, "L'OCEANO"), ("mapleleaf", 1420, 260, "IL CANADA")], "man"),
 9: ("QUÉBEC · IL CAVEAU · SCHEMA", [("vault", 560, 350, "IL CAVEAU"), ("lock", 1000, 290, "IL SEGRETO"), ("hourglass", 1420, 260, "100 ANNI")], "guard"),
 10: ("NOVEMBRE 2025 · SCHEMA", [("newspaper", 560, 330, "LA NOTIZIA"), ("florentiner", 1000, 300, "LA PIETRA"), ("camera", 1420, 260, "LE FOTO")], "expert"),
 11: ("DI CHI È? · SCHEMA", [("family", 560, 330, "LA FAMIGLIA"), ("capitol", 1000, 300, "L'AUSTRIA"), ("pact", 1420, 260, "IL PATTO")], "judge"),
 12: ("IL FASCICOLO APERTO · SCHEMA", [("question", 560, 330, "LE DOMANDE"), ("florentiner", 1000, 290, "LA PIETRA"), ("folder", 1420, 260, "LE FONTI")], "expert"),
 13: ("LA LEZIONE · SCHEMA", [("photo1918", 560, 330, "DOCUMENTARE"), ("folder", 1000, 290, "INVENTARI"), ("shield_ok", 1420, 260, "TUTELA")], "man"),
}
def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI: 0 la pietra; 1 le leggende; 2 i Medici; 3 il patto; 4 la camera del tesoro; 5 Vienna 1918; 6 l'esilio;
    7 le tracce; 8 la fuga; 9 il caveau; 10 la rivelazione; 11 di chi è; 12 le domande; 13 la lezione"""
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
            sc.add(Stamp(arg, (1420, 300), t, t1, size=(96 if len(arg) <= 16 else int(96 * 16 / len(arg))), rot=-9))
        elif k == "fig":
            stage(sc, cmd, t, t1, a, dur, i)
    sc.footer = F[h] + (" · documenti e schemi ricostruiti" if h not in (14, 15) else "")
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(41).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Diamante\n*sparito*", SERIF, 190, color=WHITE, lh=1.0)
    place(lay, im, (90, 170), "la")
    place(lay, fx.icon("florentiner", 430), (1430, 470), "mm")
    f2 = font(OSW, 180, 700)
    d.text((1430, 830), "137 CARATI", font=f2, fill=GOLD + (255,), anchor="mm", stroke_width=12, stroke_fill=(20, 18, 16, 255))
    st2 = stamp_img("CASO 041", size=60, rot=-8); place(lay, st2, (1760, 120), "mm")
    f = font(OSW, 90, 700); s_ = "100 ANNI"; tw = tl(d, s_, f)
    d.rectangle([90, 690, 90 + tw + 60, 820], fill=(230, 190, 40, 255))
    d.text((120, 755), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
