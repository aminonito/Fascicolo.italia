import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g63 import *
import g63, g62, g61, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WP = "Wikipedia (A. Spaggiari)"; AF = "AFP · TheJournal 2018"; RT = "RTBF 2018"; TO = "Tendance Ouest 2018"; RR = "Riviera Radio 2026"; LA = "Larousse, Journal de l'année 1977"; TI = "Today I Found Out"; BN = "Best of Nice"; VK = "Vikidia"; CE = "Canadian Consulting Engineer"; GR = "Grunge"; JM = "jesuismort.com"
F = {0: "Fonti: " + " · ".join([WP, AF, RR, LA, TI, BN]),
     1: "Fonti: " + " · ".join([BN, TI, VK, JM, CE, RR, AF]),
     2: "Fonti: " + " · ".join([WP, TI, GR, LA, AF, TO]),
     3: "Fonti: " + " · ".join([WP, TI, VK, JM, LA, GR]),
     4: "Fonti: " + " · ".join([WP, BN, TI, VK, CE, JM, LA, AF]),
     5: "Fonti: " + " · ".join([WP, AF, BN, TI, VK, CE, RR, JM]),
     6: "Fonti: " + " · ".join([WP, AF, BN, TI, VK, RR, CE, GR, JM, TO, RT]),
     7: "Fonti: " + " · ".join([TI, GR, AF, WP, RR]),
     8: "Fonti: " + " · ".join([LA, TI, WP, BN, GR, JM]),
     9: "Fonti: " + " · ".join([LA, WP, TI, GR, JM, RR]),
     10: "Fonti: " + " · ".join([LA, WP, TI, BN, VK, JM, RR, AF]),
     11: "Fonti: " + " · ".join([WP, TI, BN, JM, TO, RR, AF, VK, LA]),
     12: "Fonti: " + " · ".join([WP, AF, RT, TO, BN, TI, VK]),
     13: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "*Nizza*, 1976", 2: "I *protagonisti*", 3: "La vita\ndel *fotografo*", 4: "Il *piano*", 5: "Il cantiere\nsotto la *città*", 6: "Il weekend\nnel *caveau*", 7: "Lunedì\n*mattina*", 8: "L'*indagine*", 9: "L'arresto e la\n*confessione*", 10: "La finestra\ndel *giudice*", 11: "La latitanza\ne la *fine*", 12: "Domande aperte\ne *lezione*", 13: "Il *verdetto*"}
LASTCH = 13

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("A. SPAGGIARI", "fotografo · ex paracadutista", "x"), ("LA BANDA", "una ventina di uomini?", "x"), ("LA BANCA", "Société Générale · Nizza", "x"), ("IL GIUDICE", "giudice istruttore", "x"), ("LA POLIZIA", "polizia giudiziaria", "x"), ("I CLIENTI", "le cassette svuotate", "x"), ("LA MOGLIE", "infermiera", "x"), ("L'AUTORE DEL LIBRO", "2010 · la vera mente?", "x")]
BXY = [(330, 410), (760, 400), (1190, 410), (1600, 400), (330, 720), (760, 725), (1190, 715), (1600, 725)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 1), (3, 0), (4, 1), (5, 2), (6, 0), (7, 1)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=250)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"register": "notebook46", "man": "person51", "suit": "person51b", "medal": "medal0", "handshake": "shake", "money": "coin"}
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
        n = int(p[0])
        if n in (1, 3, 4):
            items = ["1932: nasce Albert Spaggiari", "Indocina, OAS: due condanne", "1968: fotografo a Nizza", "La sveglia nella cassetta", "Luglio 1976: il weekend nel caveau", "19 luglio: la scoperta", "Ottobre: l'arresto", "10 marzo 1977: la finestra", "1989: muore latitante"]
            k_ = {1: 4, 3: 6, 4: 9}[n]
            sc.add(Check([(t0 - 5 if j < k_ - 2 else t0 + 0.2 + 0.4 * (j - k_ + 2), f"{j + 1}. {items[j]}") for j in range(k_)], (240, 250 if k_ < 8 else 215), t0, t1, size=(38 if k_ < 8 else 34), width=960))
            sc.add(Icon(["camera", "sewer", "boxes_open", "motorbike"][{1: 0, 3: 2, 4: 3}[n]], (1540, 560), t0 + 0.5, t1, size=300, label=None), "pop")
        elif n == 6:
            items = ["Il bottino: 46 o 50 milioni di franchi?", "Le cassette: 371, 317 o quasi 200?", "Il tunnel: 8, 10 o 18 metri?", "Lo scavo: 2 o 3 mesi?", "I complici condannati: 1 o più di 12?"]
            sc.add(Pill("LE CIFRE CHE NON COINCIDONO", (960, 230), t0, t1, size=40, accent=True))
            sc.add(Check([(t0 + 0.5 * j, f"{j + 1}. {items[j]}") for j in range(5)], (240, 320), t0, t1, size=38, width=960))
            sc.add(Icon("question", (1540, 560), t0 + 0.5, t1, size=280, label=None), "pop")
        elif n == 9:
            items = ["Tengo un elenco di cosa c'è nella cassetta?", "Ho foto e documenti in un altro posto?", "So cosa copre l'assicurazione, e fino a quanto?"]
            sc.add(Check([(t0 + 0.8 * j, f"{j + 1}. {items[j]}") for j in range(3)], (240, 330), t0, t1, size=40, width=980))
            sc.add(Icon("boxes", (1560, 560), t0 + 0.5, t1, size=300, label="COME TUTELARSI"), "pop")
        else:
            k_ = n - 10
            items = ["Luglio 1976: dalle fogne al caveau", "Il bottino non è mai stato ritrovato", "Ottobre: arrestato, ammette", "10 marzo 1977: la finestra", "Ergastolo in contumacia, morto nel 1989", "2010: il libro, che non prova nulla"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (240, 270), t0, t1, size=38, width=960))
            ics = ["sewer", "boxes_open", "handcuffs", "window", "gavel", "openbook"]
            sc.add(Icon(ics[k_ - 1], (1560, 560), t0 + 0.5, t1, size=300, label=None), "pop")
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
            sc.add(Text(f"{v:g}", (1660, y + 20), t0 + 0.2 * j + 0.8, t1, size=56, fnt=OSW, color=WHITE, anchor="lm"))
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
        sc.add(Img(cover_folder63(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 063", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "book":
        im = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = lambda x, y: (x * 420, y * 420)
        g56._book(d, P, 4, (60, 50, 70, 255), (" ".join(p[0].split()[:(len(p[0].split()) + 1) // 2]) + "\n" + " ".join(p[0].split()[(len(p[0].split()) + 1) // 2:])) if len(p[0]) > 10 else p[0], "", 420)
        sc.add(Img(im, (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Pill(p[1] + " · COPERTINA NON ORIGINALE, SCHEMA", (960, 830), t0 + 0.3, t1, size=30))
    elif k == "path":
        rotta(sc, int(arg), t0, t1, i)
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

SETS = {
 1: ("NIZZA · ANNI SETTANTA · SCHEMA", [("hotel", 560, 280, "IL TURISMO"), ("filiale", 1000, 280, "LA BANCA"), ("sewer", 1420, 260, "LE FOGNE")], "man"),
 3: ("LA VITA DEL FOTOGRAFO · SCHEMA", [("parachute", 560, 260, "L'ESERCITO"), ("safe", 1000, 240, "LE CASSEFORTI"), ("camera", 1420, 260, "IL NEGOZIO")], "suit"),
 4: ("IL PIANO · SCHEMA", [("boxes", 560, 260, "LA CASSETTA"), ("alarmclock", 1000, 240, "LA SVEGLIA"), ("sewer", 1420, 260, "LA STRADA")], "suit"),
 5: ("IL CANTIERE · SCHEMA", [("tunnel", 560, 280, "IL TUNNEL"), ("lamppost", 1000, 260, "LA CORRENTE"), ("torch", 1420, 240, "LA FIAMMA")], "worker"),
 6: ("IL CAVEAU · LUGLIO 1976 · SCHEMA", [("vaultdoor", 560, 280, "IL CAVEAU"), ("boxes_open", 1000, 280, "LE CASSETTE"), ("wine", 1420, 240, "IL PICNIC")], "worker"),
 7: ("LUNEDÌ 19 LUGLIO · SCHEMA", [("vaultdoor", 560, 280, "LA PORTA"), ("jackhammer", 1000, 240, "IL MURO"), ("wallmsg", 1420, 260, "LA FRASE")], "police"),
 8: ("L'INDAGINE · SCHEMA", [("evidence", 560, 260, "I REPERTI"), ("gold", 1000, 240, "I LINGOTTI"), ("bonds", 1420, 260, "I TITOLI")], "police"),
 9: ("OTTOBRE 1976 · SCHEMA", [("plane", 560, 260, "IL RITORNO"), ("handcuffs", 1000, 240, "L'ARRESTO"), ("verbale", 1420, 260, "LA CONFESSIONE")], "police"),
 10: ("PALAZZO DI GIUSTIZIA · SCHEMA", [("scribble", 560, 260, "IL FOGLIO"), ("window", 1000, 280, "LA FINESTRA"), ("motorbike", 1420, 280, "LA MOTO")], "judge"),
 11: ("LA LATITANZA · 1977-1989 · SCHEMA", [("chalet", 560, 260, "IL NASCONDIGLIO"), ("openbook", 1000, 240, "I LIBRI"), ("gavel", 1420, 240, "L'ERGASTOLO")], "suit"),
 12: ("IL FASCICOLO APERTO · SCHEMA", [("openbook", 560, 260, "IL LIBRO DEL 2010"), ("question", 1000, 250, "CHI ERA LA MENTE?"), ("court", 1420, 260, "MARSIGLIA 2018")], "expert"),
 13: ("IL VERDETTO · SCHEMA", [("sewer", 560, 260, "LE FOGNE"), ("window", 1000, 260, "LA FINESTRA"), ("question", 1420, 250, "LA TUA OPINIONE")], "man"),
}
ROTTA = [("filiale", "LA BANCA", "SOPRA"), ("sewer", "LE FOGNE", "SOTTO"), ("tunnel", "IL TUNNEL", "8 M CIRCA"), ("vaultdoor", "IL MURO", "1 M+"), ("boxes_open", "LE CASSETTE", "371?"), ("wallmsg", "LA FRASE", "SUL MURO"), ("rain", "L'USCITA", "LA PIOGGIA"), ("motorbike", "LA FUGA", "1977")]
def rotta(sc, n, t0, t1, i):
    """SCENOGRAFIA PRINCIPALE: il percorso del colpo, tappa dopo tappa"""
    sc.add(Pill("IL PERCORSO DEL COLPO · SCHEMA", (960, 210), t0, t1, size=34))
    xs = [190 + 220 * j for j in range(8)]
    for j, (ic, nm, yy) in enumerate(ROTTA):
        on = j <= n
        tt = t0 + (0.18 * j if on else 0)
        sc.add(Icon(ic if on else "question", (xs[j], 430), tt, t1, size=(170 if on else 110), label=(nm if on else None)), "pop")
        sc.add(Text(yy if on else "?", (xs[j], 570), tt + 0.1, t1, size=28, fnt=OSW, color=(GOLD if on else GREY), anchor="mm"))
        if j < 7: sc.add(Arrow((xs[j] + 90, 430), (xs[j + 1] - 90, 430), tt + 0.2, t1, color=(RED if j < n else (90, 90, 96))))
    x = xs[max(0, n)]
    sc.add(Figure(walk([(x - 140, FY), (x, FY)], t0 + 0.3, 200), t0, t1, kind="worker", s=0.7), "pop")
    sc.add(Pill("LA BANDA · SAGOMA", (960, 835), t0 + 0.4, t1, size=30))
    sc.add(Text("schema · luoghi e persone come sagome stilizzate, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI (13)"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
        if ic == "crowd":
            sc.add(Crowd((1200, 420, 1640, 780), 10, t0 + 0.6, t1, s=0.4, seed=n)); continue
        sc.add(Icon(IC(ic), (x, 560), t0 + 0.3 * k, t1, size=sz, label=(lab or None)), "pop"); k += 1
    if fig == "none":
        pass
    elif fig == "judge":
        sc.add(Figure([(t0, 1720, FY)], t0 + 0.3, t1, kind="judge", s=0.8, flip=-1), "pop")
    else:
        sc.add(Figure(walk([(1800, FY), (1660, FY)], t0, 160), t0, t1, kind=fig, s=0.8, flip=-1), "pop")
    sc.add(Text("schema · luoghi, oggetti e persone come sagome stilizzate, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

def build(i, dur, a, words):
    used = {}
    def T(p, n=None):
        cs = lambda s: re.sub(r"[^\w']", "", s.lower())
        el = lambda s: re.sub(r"^\w*'", "", cs(s))
        parts = lambda s: [cs(s)] + [el(x) for x in s.split()] + [cs(x) for x in s.split()]
        q = cs(p)
        hits = [w for w in words if q in parts(w[0])] or [w for w in words if el(p) in parts(w[0])] or [w for w in words if any(x.startswith(el(p)) for x in parts(w[0]))]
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
    bg = make_bg(63).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Il colpo\ndalle *fogne*", SERIF, 180, color=WHITE, lh=1.0)
    place(lay, im, (90, 140), "la")
    f2 = font(OSW, 330, 700); d.text((1420, 470), "46", font=f2, fill=(230, 190, 40, 255), anchor="mm")
    f3 = font(OSW, 120, 700); d.text((1420, 690), "MILIONI", font=f3, fill=WHITE + (255,), anchor="mm")
    place(lay, fx.icon("sewer", 300), (1420, 900), "mm")
    st2 = stamp_img("CASO 063", size=60, rot=-8); place(lay, st2, (1760, 110), "mm")
    f = font(OSW, 100, 700); s_ = "1976"; tw = tl(d, s_, f)
    d.rectangle([90, 640, 90 + tw + 60, 770], fill=(230, 190, 40, 255))
    d.text((120, 705), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
