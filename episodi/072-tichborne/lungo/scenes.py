import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g72 import *
import g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WP = "Wikipedia"; VW = "Victorian Web"; ADB = "Australian Dictionary of Biography"; SL = "State Library NSW"; BM = "Brighton Museums"; EB = "EBSCO"; MF = "Mental Floss"; LG = "Law Gazette"
F = {0: "Fonti: " + " · ".join([WP, VW, BM, MF, SL]),
     1: "Fonti: " + " · ".join([WP, BM, SL, VW]),
     2: "Fonti: " + " · ".join([WP, VW, SL, ADB, MF]),
     3: "Fonti: " + " · ".join([WP, VW, SL, MF, BM, EB]),
     4: "Fonti: " + " · ".join([WP, VW, SL, MF, BM, ADB]),
     5: "Fonti: " + " · ".join([WP, VW, MF, BM, LG]),
     6: "Fonti: " + " · ".join([WP, VW, BM, LG]),
     7: "Fonti: " + " · ".join([WP, VW, ADB, MF, BM]),
     8: "Fonti: " + " · ".join([WP, VW, SL, MF, BM, LG]),
     9: "Fonti: " + " · ".join([WP, VW, SL, MF, BM, EB]),
     10: "Fonti: " + " · ".join([WP, VW, ADB, SL, MF, BM, LG, EB]),
     11: "Fonti: " + " · ".join([WP, VW, BM, MF, LG, EB]),
     12: "Fonti: " + " · ".join([WP, VW, MF]),
     13: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "L'*epoca*", 2: "I *protagonisti*", 3: "Il *naufragio*", 4: "Gli *annunci*", 5: "Il *viaggio*", 6: "*Parigi*", 7: "I *dubbi*", 8: "Il processo\n*civile*", 9: "Il processo\n*penale*", 10: "Dopo il\n*verdetto*", 11: "Le domande\n*aperte*", 12: "La *lezione*", 13: "Il *verdetto*"}
LASTCH = 13

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("ROGER TICHBORNE", "l'erede scomparso", "x"), ("HENRIETTE", "la madre", "x"), ("IL PRETENDENTE", "Tom Castro, Wagga Wagga", "x"), ("ARTHUR ORTON", "il figlio del macellaio", "x"), ("ANDREW BOGLE", "il vecchio servitore", "x"), ("LA FAMIGLIA", "il fronte del no", "x"), ("I SOSTENITORI", "Onslow, Rivers, la folla", "x"), ("I GIUDICI", "Bovill e Cockburn", "x")]
BXY = [(330, 410), (760, 400), (1190, 410), (1600, 400), (330, 720), (760, 725), (1190, 715), (1600, 725)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 0), (3, 2), (4, 2), (5, 0), (6, 2), (7, 2)]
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
        pins = p[0].split(","); route = p[1].split(">") if len(p) > 1 and p[1] else []
        ship = p[2] if len(p) > 2 and p[2] else None
        sc.add(Img(atl_img(pins, route, 1400, 620, ship_at=ship), (960, 560), t0, t1, anim="drop", rot=0), "paper")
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
        TL = ["Come si prova chi sei: testimoni, ricordi, calligrafia, segni, registri", "1854: Roger sparisce con la Bella; 1865: il macellaio di Wagga Wagga", "1867: la madre lo riconosce a Parigi", "1867-70: il francese, il pacchetto, i registri di Foster", "1872: causa civile persa, arresto per spergiuro", "1874-1898: 14 anni, la confessione, il nome sulla bara"]
        if n <= 8:
            k_ = n
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(k_)], (200, 240), t0, t1, size=36, width=1120))
            sc.add(Icon({1: "magnifier", 2: "pipe72", 3: "lady72", 4: "packet72", 5: "handcuffs", 6: "card72"}[n], (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        elif n == 10:
            items = ["La Bella: diretta in Giamaica o a New York?", "Parigi: 10 o 11 gennaio 1867?", "Hobart: arrivo nel 1852 o nel 1853?", "Processo penale: dal 21 o dal 23 aprile 1873?", "La rendita: 1.000 sterline l'anno o al mese?", "La confessione: centinaia o 3.000 sterline?"]
            sc.add(Pill("LE VERSIONI CHE NON COINCIDONO", (960, 230), t0, t1, size=40, accent=True))
            sc.add(Check([(t0 + 0.45 * j, f"{j + 1}. {items[j]}") for j in range(6)], (220, 310), t0, t1, size=35, width=1060))
            sc.add(Icon("question70", (1600, 560), t0 + 0.5, t1, size=240, label=None), "pop")
        else:
            k_ = n - 20
            items = ["Aprile 1854: Roger sparisce con la Bella", "1865: un macellaio di Wagga Wagga dice «sono io»", "1867: la madre lo riconosce, la famiglia no", "1872: causa civile persa, niente tatuaggio", "1874: è Arthur Orton, 14 anni per spergiuro", "1895-1898: confessa, ritratta; «Sir Roger» sulla bara"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1060))
            ics = ["wreck70", "butcher72", "lady72", "arm_plain", "gavel", "card72"]
            sc.add(Icon(ics[k_ - 1], (1620, 560), t0 + 0.5, t1, size=260, label=None), "pop")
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
            sc.add(Text(f"{v:,.0f}".replace(",", "."), (1660, y + 20), t0 + 0.2 * j + 0.8, t1, size=56, fnt=OSW, color=WHITE, anchor="lm"))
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
    elif k == "lmap":
        pins = p[0].split(","); route = p[1].split(">") if len(p) > 1 and p[1] else []
        sc.add(Img(lmap_img(pins, route), (960, 560), t0, t1, anim="drop", rot=0), "paper")
    elif k == "cover":
        sc.add(Img(cover_folder72(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 072", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "deck":
        deck_el(sc, int(arg), t0, t1)
    elif k == "path":
        rotta(sc, int(arg), t0, t1, i)
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("OGNI GIORNO UN NUOVO CASO", (960, 640), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fp":
        sc.add(Img(fingerprint_img(420, seed=i, color=(200, 60, 40)), (960, 560), t0, t1, anim="pop"), "pop")
        sc.add(Pill("IMPRONTE DIGITALI · SCHEMA", (960, 820), t0 + 0.3, t1, size=36))
    elif k == "fig":
        lab_ = (p[1] if len(p) > 1 and p[1] else None)
        if lab_:
            lab_ = lab_.replace(" · SAGOMA", "")
            if len(lab_) > 14: lab_ = lab_.split()[-1]
        fx_ = min(1720, 1900 - 13 * len(lab_ or "") - 30)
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
 1: ("INGHILTERRA VITTORIANA · SCHEMA", [("crown", 560, 240, "IL TITOLO"), ("manor72", 1000, 300, "LA TENUTA"), ("pounds", 1420, 240, "LE RENDITE")], "suit"),
 3: ("SUD AMERICA · 1853-1854 · SCHEMA", [("brig", 560, 260, "LA PAULINE"), ("highland", 1000, 260, "LE ANDE"), ("wreck70", 1420, 260, "LA BELLA")], "man"),
 5: ("SYDNEY - LONDRA · 1866 · SCHEMA", [("bogle72", 560, 240, "BOGLE"), ("steamship", 1000, 280, "LA RAKAIA"), ("docks72", 1420, 260, "WAPPING")], "suit"),
 6: ("PARIGI · GENNAIO 1867 · SCHEMA", [("hotel72", 560, 280, "L'ALBERGO"), ("lady72", 1000, 260, "LA MADRE"), ("newspaper", 1420, 240, "LA NOTIZIA")], "man"),
 7: ("I DUBBI · 1867-1870 · SCHEMA", [("packet72", 560, 240, "IL PACCHETTO"), ("logbook", 1000, 240, "I REGISTRI"), ("bonds", 1420, 240, "LE OBBLIGAZIONI")], "expert"),
 8: ("LONDRA · 1871-1872 · SCHEMA", [("jury", 560, 260, "LA GIURIA"), ("arm_tattoo", 1000, 280, "IL TATUAGGIO"), ("handcuffs", 1420, 220, "L'ARRESTO")], "judge"),
 9: ("LONDRA · 1873-1874 · SCHEMA", [("rally", 560, 240, "I COMIZI"), ("hand72", 1000, 280, "LA GRAFIA"), ("osprey72", 1420, 240, "IL REGISTRO")], "judge"),
 10: ("1874-1898 · SCHEMA", [("cell", 560, 240, "IL CARCERE"), ("theater", 1000, 260, "I TEATRI"), ("card72", 1420, 260, "IL NOME")], "man"),
 11: ("LE DOMANDE APERTE · SCHEMA", [("wreck70", 560, 240, "LA BELLA?"), ("question70", 1000, 240, "CHI ERA?"), ("oldbook", 1420, 240, "GLI STORICI")], "expert"),
 12: ("LA LEZIONE · SCHEMA", [("mind", 560, 240, "L'EMOZIONE"), ("logbook", 1000, 240, "I FATTI"), ("phone2", 1420, 240, "LA VERIFICA")], "expert"),
 13: ("IL VERDETTO · SCHEMA", [("wreck70", 560, 240, "LA BELLA"), ("gavel", 1000, 240, "LA SENTENZA"), ("question70", 1420, 240, "LA TUA OPINIONE")], "man"),
}

_deck = {}
def deck_img(n):
    """SCENOGRAFIA PRINCIPALE: Rio -> Wagga Wagga -> Parigi -> Londra, che si riempie tappa dopo tappa"""
    if n in _deck: return _deck[n]
    W_, H_ = 1500, 620
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(H_):
        c = int(22 + 16 * y / H_); d.line([(0, y), (W_, y)], fill=(c, c + 2, c + 8, 255))
    fw = (236, 226, 200, 255); f = font(OSW, 30, 700)
    xs = [190, 560, 940, 1310]; names = ["RIO", "WAGGA WAGGA", "PARIGI", "LONDRA"]; ics = ["wreck70", "butcher72", "hotel72", "jury"]
    yrs = ["APRILE 1854", "1865", "GENNAIO 1867", "1871-1874"]
    for j in range(4):
        d.rounded_rectangle([xs[j] - 165, 20, xs[j] + 165, H_ - 50], 16, fill=(40, 44, 54, 255) if j != 2 else (30, 34, 50, 255), outline=(84, 90, 104, 255), width=2)
        d.text((xs[j], 40), names[j], font=f, fill=fw, anchor="ma")
        place(im, fx.icon(ics[j], 170), (xs[j], 180), "mm")
        if n >= j + 1:
            d.text((xs[j], 290), yrs[j], font=font(OSW, 26, 700), fill=(230, 190, 60, 255), anchor="ma")
    def arrow(j):
        x0, x1 = xs[j] + 110, xs[j + 1] - 110
        d.line([(x0, 180), (x1, 180)], fill=(200, 50, 40, 255), width=7); d.polygon([(x1, 166), (x1 + 22, 180), (x1, 194)], fill=(200, 50, 40, 255))
    if n >= 1: place(im, fx.icon("lifebuoy", 170), (xs[0], 440), "mm")
    if n >= 2:
        arrow(0); place(im, fx.icon("pipe72", 190), (xs[1], 440), "mm")
    if n >= 3:
        arrow(1); place(im, fx.icon("lady72", 190), (xs[2], 440), "mm")
    if n >= 4:
        st = stamp_img("«È LUI»", size=44, rot=-8); place(im, st, (xs[2], 330), "mm")
    if n >= 5:
        arrow(2); place(im, fx.icon("arm_plain", 190), (xs[3], 430), "mm")
    if n >= 6: place(im, fx.icon("hand72", 170), (xs[3], 520), "mm")
    if n >= 7:
        st = stamp_img("ORTON", size=50, rot=-10); place(im, st, (xs[3], 330), "mm")
    if n >= 8:
        place(im, fx.icon("card72", 220), (W_ // 2, 540), "mm")
    d.text((W_ - 10, H_ - 12), "schema non in scala · luoghi, oggetti e persone stilizzati · ricostruzione", font=font(COURR, 22), fill=(220, 210, 190, 255), anchor="rs")
    _deck[n] = im
    return im

def deck_el(sc, n, t0, t1):
    """SCENOGRAFIA PRINCIPALE che torna e si arricchisce: deck:0 tappe vuote ... deck:7 il fiume"""
    tit = {0: "IL VIAGGIO DEL PRETENDENTE · SCHEMA", 1: "RIO · LA BELLA SCOMPARE", 2: "WAGGA WAGGA · IL MACELLAIO", 3: "PARIGI · LA MADRE", 4: "PARIGI · «È LUI»", 5: "LONDRA · LA CAUSA CIVILE", 6: "LONDRA · IL PROCESSO PENALE", 7: "IL VERDETTO: ARTHUR ORTON", 8: "1898 · IL NOME SULLA BARA"}.get(n, "SCHEMA")
    sc.add(Pill(tit, (960, 205), t0, t1, size=34))
    sc.add(Img(deck_img(n), (960, 570), t0, t1, anim="drop", rot=0), "paper")

def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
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
            nf = [b[0] for b in beats if b[0] > t + 0.3 and b[1].split(":")[0] in ("fig",)]
            tf = min([x for x in [t1] + [q - 0.05 for q in nf] if x is not None], default=None)
            stage(sc, cmd, t, tf, a, dur, i)
    for w in words:
        if w[0].lower().startswith("iscrivit"):
            sc.add(SubBell((1480, 835), a + w[1] - 0.1, 4.0), "pop"); break
    sc.footer = F[h] + " · documenti e schemi ricostruiti"
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(72).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = font(SERIF, 330, 700); d.text((70, 250), "188", font=f, fill=(230, 190, 40, 255), anchor="lm")
    d.text((90, 450), "GIORNI", font=font(OSW, 120, 700), fill=(230, 190, 40, 255), anchor="lm")
    im = rich_img("«È *lui*»", SERIF, 170, color=WHITE, lh=1.0)
    place(lay, im, (90, 530), "la")
    place(lay, fx.icon("butcher72_nl", 700), (1440, 560), "mm")
    st2 = stamp_img("CASO 072", size=60, rot=-8); place(lay, st2, (1760, 80), "mm")
    f = font(OSW, 76, 700); s_ = "MACELLAIO?"; tw = tl(d, s_, f)
    d.rectangle([90, 860, 90 + tw + 60, 955], fill=(230, 190, 40, 255))
    d.text((120, 907), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1025), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
