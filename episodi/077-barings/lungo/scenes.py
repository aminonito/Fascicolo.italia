import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g77 import *
import g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WK = "Wikipedia"; NL = "Infopedia (Singapore)"; MW = "MoneyWeek"; CA = "City A.M."; TJ = "TheJournal.ie"; UT = "Ethics Unwrapped (UT Austin)"; RBA = "Reserve Bank of Australia (1995)"; KF = "Korn Ferry"; CI = "Crime+Investigation"; TM = "TIME"; SG = "SAGE (Encycl. of Corporate Crime)"
_f = {0: [WK, NL, CA, MW, UT, TM], 1: [CA, KF, SG, UT, TM, RBA], 2: [WK, MW, TJ, CA, NL], 3: [WK, NL, TJ, RBA, SG], 4: [WK, NL, TJ, SG, CI, MW, UT], 5: [WK, MW, CA, TJ, SG, RBA, NL, UT],
      6: [WK, CA, CI, TJ, NL, MW], 7: [CA, CI, WK, NL, RBA, TM, TJ], 8: [WK, NL, TJ, CA, CI, KF, MW], 9: [WK, NL, RBA, SG, MW, CA, TJ, KF, CI], 10: [WK, NL, TJ, CI, KF, UT, CA, MW],
      11: [RBA, NL, WK, CI, TJ, KF], 12: [WK, MW, TJ, CA, NL, CI, UT], 13: [WK, NL, CA, MW]}
F = {k: "Fonti: " + " · ".join(v) for k, v in _f.items()}
F[13] = "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"

CHT = {1: "La banca\ndella *regina*", 2: "I *protagonisti*", 3: "*Singapore*, 1992", 4: "Il conto\n*88888*", 5: "Il *campione*", 6: "La scommessa\nsulla *calma*", 7: "*Kobe*", 8: "La *fuga*", 9: "Il *crollo*", 10: "Francoforte\ne il *processo*", 11: "*Dopo*", 12: "Domande\ne *lezione*", 13: "Il *verdetto*"}
LASTCH = 13

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("NICK LEESON", "nato nel 1967 · Watford", "x"), ("LISA SIMS", "la moglie · sposati nel 1992", "x"), ("LA BARINGS", "banca d'affari · dal 1762", "x"), ("IL SIMEX", "la borsa di Singapore", "x"), ("CONTO 88888", "il conto «errori»", "x"), ("I REVISORI", "i controlli sui conti", "x"), ("ING", "gruppo olandese · compra per £1", "x"), ("I GIUDICI", "Singapore · dicembre 1995", "x")]
BXY = [(330, 410), (760, 400), (1190, 410), (1600, 400), (330, 720), (760, 725), (1190, 715), (1600, 725)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 4), (6, 2), (7, 0)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=250)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"register": "notebook46", "man": "person51", "suit": "person51b", "medal": "medal0", "handshake": "shake", "money": "coin", "car": "jeep"}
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
        TL = ["1992: Leeson a Singapore, opera e controlla da solo", "1992-1994: perdite nel conto 88888 fino a £208 mln", "Gennaio 1995: Kobe, il Nikkei scende, lui raddoppia", "23-26/2/1995: fuga, biglietto, crollo della Barings", "1995-1999: Francoforte, condanna, carcere"]
        if n <= 8:
            k_ = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}[n]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(k_)], (200, 240), t0, t1, size=36, width=1120))
            sc.add(Icon({1: "twohats77", 2: "acct77", 3: "quake", 4: "note77", 5: "jail77"}[n], (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        elif n == 10:
            items = ["Fiducia cieca nel «campione»", "Dirigenti che non capivano i derivati", "Un controllo interno ignorato (1994)", "Soldi a Singapore senza domande", "Una persona su due scrivanie", "Un primo errore nascosto"]
            sc.add(Pill("PERCHÉ NESSUNO SE NE ACCORGE?", (960, 230), t0, t1, size=40, accent=True))
            sc.add(Check([(t0 + 0.45 * j, f"{j + 1}. {items[j]}") for j in range(6)], (220, 310), t0, t1, size=35, width=1060))
            sc.add(Icon("question76", (1600, 560), t0 + 0.5, t1, size=240, label=None), "pop")
        else:
            k_ = n - 20
            items = ["1992: Leeson a Singapore, opera e controlla", "1992: il conto 88888, il primo errore nascosto", "1994: £208 mln nascosti, controllo ignorato", "1995: Kobe, il Nikkei scende, lui raddoppia", "26/2/1995: crollo, £827 mln, venduta per £1", "1995: arresto, 6 anni e mezzo di carcere"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1060))
            ics = ["twohats77", "acct77", "nikkei77", "quake", "onepound77", "jail77"]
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
        sc.add(Img(cover_folder77(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 077", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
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
 1: ("LONDRA · LA CITY · SCHEMA", [("barings77", 560, 260, ""), ("crown", 1000, 220, "TRA I CLIENTI"), ("contract", 1420, 220, "")], "suit"),
 2: ("I PROTAGONISTI · SCHEMA", [("trader77", 560, 260, "NICK LEESON · SAGOMA"), ("barings77", 1000, 240, ""), ("pit77", 1420, 260, "")], "none"),
 3: ("SINGAPORE · 1992 · SCHEMA", [("pit77", 560, 260, ""), ("twohats77", 1000, 260, ""), ("nikkei77", 1420, 240, "")], "suit"),
 4: ("LUGLIO 1992 · SCHEMA", [("acct77", 560, 260, ""), ("desk", 1000, 220, ""), ("telex", 1420, 220, "VERSO LONDRA")], "none"),
 5: ("1992-1994 · SCHEMA", [("nikkei77_up", 560, 240, ""), ("wreath", 1000, 220, "IL CAMPIONE"), ("acct77", 1420, 240, "")], "suit"),
 6: ("GENNAIO 1995 · SCHEMA", [("straddle77", 560, 260, ""), ("nikkei77", 1000, 240, ""), ("insurance", 1420, 220, "")], "none"),
 7: ("17 GENNAIO 1995 · SCHEMA", [("quake", 560, 260, ""), ("nikkei77", 1000, 240, ""), ("margin77", 1420, 240, "")], "expert"),
 8: ("23 FEBBRAIO 1995 · SCHEMA", [("note77", 560, 240, ""), ("plane", 1000, 220, "LA FUGA"), ("acct77", 1420, 240, "")], "none"),
 9: ("26 FEBBRAIO 1995 · SCHEMA", [("barings77", 560, 260, ""), ("cbank", 1000, 240, ""), ("onepound77", 1420, 240, "")], "suit"),
 10: ("1995 · SCHEMA", [("plane", 560, 220, "FRANCOFORTE"), ("handcuffs", 1000, 220, "L'ARRESTO"), ("jail77", 1420, 240, "")], "police"),
 11: ("DOPO · SCHEMA", [("report30", 560, 240, "LE INCHIESTE"), ("openbook", 1000, 220, "IL LIBRO"), ("film54", 1420, 220, "IL FILM")], "expert"),
 12: ("LE DOMANDE · SCHEMA", [("question76", 560, 240, ""), ("twohats77", 1000, 260, ""), ("acct77", 1420, 240, "")], "expert"),
}

_deck = {}
ROWS = [("LUGLIO 1992", "nessuna traccia", "un errore da £20.000"), ("FINE 1992", "la filiale va bene", "– £2 milioni"),
        ("FINE 1993", "utili per circa £10 mln", "– £23 milioni"), ("FINE 1994", "ancora in utile", "– £208 milioni"),
        ("GENNAIO 1995", "un documento falso", "il buco cresce"), ("23 FEB 1995", "Leeson sparisce", "il conto viene aperto"), ("26 FEB 1995", "la banca crolla", "– £827 milioni")]
def deck_img(n):
    """SCENOGRAFIA PRINCIPALE: il doppio registro, che si riempie riga dopo riga"""
    if n in _deck: return _deck[n]
    W_, H_ = 1500, 640
    im = paper(W_, H_, (214, 200, 170), 77 + n, 0.5); d = ImageDraw.Draw(im)
    f = font(OSW, 32, 700); ft = font(TYPE, 28); fh = font(SERIF, 42, 700)
    d.text((40, 30), "IL DOPPIO REGISTRO · RICOSTRUZIONE", font=font(OSW, 28, 700), fill=(120, 40, 30), anchor="la")
    d.text((680, 90), "COSA VEDE LONDRA", font=fh, fill=(40, 30, 25), anchor="mm"); d.text((1180, 90), "IL CONTO 88888", font=fh, fill=(120, 30, 30), anchor="mm")
    d.line([(40, 135), (W_ - 40, 135)], fill=(60, 40, 30), width=3); d.line([(930, 60), (930, H_ - 50)], fill=(60, 40, 30), width=2)
    for j in range(min(n + 1, len(ROWS))):
        y = 175 + j * 62; lab, a_, b_ = ROWS[j]
        if j == n: d.rectangle([40, y - 26, W_ - 40, y + 28], fill=(240, 220, 150))
        d.text((60, y), lab, font=f, fill=(120, 40, 30), anchor="lm")
        d.text((680, y), a_, font=ft, fill=(30, 26, 22), anchor="mm"); d.text((1180, y), b_, font=ft, fill=(150, 30, 30), anchor="mm")
    recon_label(d, W_, H_)
    _deck[n] = im
    return im

def deck_el(sc, n, t0, t1):
    tit = {0: "IL PRIMO ERRORE", 1: "FINE 1992", 2: "FINE 1993", 3: "FINE 1994", 4: "GENNAIO 1995", 5: "23 FEBBRAIO 1995", 6: "26 FEBBRAIO 1995"}.get(n, "IL DOPPIO REGISTRO")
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
            act = [b for b in st if b[0] <= t + 0.05]
            if act and act[-1][1].split(":")[0] in ("deck", "board", "check", "news", "doc", "map", "lmap", "bars", "tl"): continue
            ns = [b[0] for b in beats if b[0] > t + 0.3 and b[1].split(":")[0] == "stamp"]
            if ns: t1 = min([x for x in [t1, ns[0] - 0.05] if x is not None])
            sc.add(Stamp(arg, (1380, 320), t, t1, size=(96 if len(arg) <= 16 else int(96 * 16 / len(arg))), rot=-9))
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
    bg = make_bg(77).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Fece\n*fallire*\nla banca", SERIF, 165, color=WHITE, lh=1.0)
    place(lay, im, (90, 150), "la")
    d.text((1390, 470), "£827", font=font(OSW, 330, 700), fill=(230, 190, 40, 255), anchor="mm")
    d.text((1390, 720), "MILIONI", font=font(OSW, 130, 700), fill=(238, 234, 226, 255), anchor="mm")
    st2 = stamp_img("CASO 077", size=60, rot=-8); place(lay, st2, (1760, 80), "mm")
    f = font(OSW, 76, 700); s_ = "SINGAPORE · 1995"; tw = tl(d, s_, f)
    d.rectangle([90, 880, 90 + tw + 60, 975], fill=(230, 190, 40, 255))
    d.text((120, 927), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1035), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
