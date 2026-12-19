import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g75 import *
import g75, g74, g73, g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

FBI = "FBI"; BOP = "Federal Bureau of Prisons"; HC = "History.com"; NPR = "NPR"; AH = "American Heritage"; HH = "History Hit"; US = "L'Unione Sarda"; WP = "Wikipedia"; CBS = "CBS News"; TIME = "Time"; TUD = "TU Delft"; NPS = "National Park Service"; GSA = "GSA"; KT = "KTVU"; ABC = "ABC7"; LOA = "Legends of America"; AFI = "AFI Catalog"
_f = {0: [FBI, BOP, NPR, AH, HC], 1: [BOP, FBI, AH, HC, GSA, HH], 2: [FBI, HC, HH, WP, US, LOA], 3: [FBI, HH, HC, AH, NPR, US], 4: [FBI, BOP, HC, HH, AH, WP, ABC], 5: [NPR, AH, FBI, BOP, HH],
      6: [FBI, BOP, HH, AH, HC, NPR], 7: [FBI, HC, HH, NPR, US], 8: [BOP, HC, GSA, AH, WP], 9: [NPS, GSA, HC, WP, AFI, TUD, CBS], 10: [HC, HH, US, CBS, TIME, ABC, KT, NPR, WP], 11: [FBI, BOP, GSA, AH], 12: [FBI, BOP, HC, NPR]}
F = {k: "Fonti: " + " · ".join(v) for k, v in _f.items()}
F[12] = "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"

CHT = {1: "L'*isola*", 2: "I *protagonisti*", 3: "Il *piano*", 4: "La *notte*", 5: "La *scoperta*", 6: "La *caccia*", 7: "Le *conclusioni*", 8: "La fine di\n*Alcatraz*", 9: "*Dopo*", 10: "Le domande\n*aperte*", 11: "La *lezione*", 12: "Il *verdetto*"}
LASTCH = 12

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("FRANK LEE MORRIS", "cella 138 · nato nel 1926", "x"), ("JOHN W. ANGLIN", "nato nel 1930", "x"), ("CLARENCE ANGLIN", "nato nel 1931", "x"), ("ALLEN WEST", "rimasto in cella", "x"), ("L'FBI", "indagine 1962-1979", "x"), ("LA FAMIGLIA ANGLIN", "interrogata", "x"), ("US MARSHALS", "il caso resta aperto", "x"), ("ROBERT CHECCHI", "la barca senza luci", "x")]
BXY = [(330, 410), (760, 400), (1190, 410), (1600, 400), (330, 720), (760, 725), (1190, 715), (1600, 725)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 1), (3, 0), (4, 3), (5, 2), (6, 4), (7, 4)]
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
        TL = ["Alcatraz: 12 conte al giorno, acqua a 10-13 °C", "Dicembre 1961: comincia il lavoro sulle griglie", "Teste finte, oltre 50 impermeabili, una zattera", "11 giugno 1962: partono in tre, West resta in cella", "Nella baia: pagaie, giubbotti, lettere", "1979: l'FBI chiude il caso, i Marshals no"]
        if n <= 8:
            k_ = {1: 2, 2: 4, 3: 6}[n]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(k_)], (200, 240), t0, t1, size=36, width=1120))
            sc.add(Icon({1: "raft75", 2: "dummy75", 3: "folder"}[n], (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        elif n == 10:
            items = ["Ce la fecero ad attraversare la baia?", "A che ora partirono?", "Angel Island o un'altra riva?", "Chi c'era sulla barca senza luci?", "Chi scrisse la lettera del 2013?", "La foto del «1975» è autentica?"]
            sc.add(Pill("LE VERSIONI CHE NON COINCIDONO", (960, 230), t0, t1, size=40, accent=True))
            sc.add(Check([(t0 + 0.45 * j, f"{j + 1}. {items[j]}") for j in range(6)], (220, 310), t0, t1, size=35, width=1060))
            sc.add(Icon("question75", (1600, 560), t0 + 0.5, t1, size=240, label=None), "pop")
        else:
            k_ = n - 20
            items = ["1934-1963: Alcatraz, il carcere «inespugnabile»", "Mesi di lavoro: cucchiai, trapano, teste finte", "11/6/1962: zattera di oltre 50 impermeabili", "Nella baia pagaie, giubbotti, lettere: loro no", "1979: l'FBI chiude, i Marshals continuano", "Lettere, foto e studi: domanda ancora aperta"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1060))
            ics = ["rock75", "dummy75", "raft75", "paddle75", "folder", "question75"]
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
        sc.add(Img(cover_folder75(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 075", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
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
 1: ("ALCATRAZ · 1934-1963 · SCHEMA", [("rock75", 560, 260, ""), ("counts75", 1000, 240, ""), ("thermo75", 1420, 240, "")], "police"),
 2: ("I PROTAGONISTI · SCHEMA", [("wanted75", 560, 260, ""), ("prison", 1000, 220, "LE PRIGIONI"), ("handcuffs", 1420, 220, "I PRECEDENTI")], "man"),
 3: ("IL PIANO · 1961-1962 · SCHEMA", [("vent75", 560, 260, ""), ("spoon75", 1000, 240, ""), ("raincoat75", 1420, 240, "")], "man"),
 4: ("11 GIUGNO 1962 · SCHEMA", [("rock75_night", 560, 260, ""), ("roof75", 1000, 260, ""), ("raft75", 1420, 260, "")], "none"),
 5: ("12 GIUGNO 1962 · SCHEMA", [("counts75", 560, 240, ""), ("dummy75", 1000, 260, ""), ("siren75", 1420, 240, "")], "police"),
 6: ("LA CACCIA · GIUGNO 1962 · SCHEMA", [("ship", 560, 220, "LA GUARDIA COSTIERA"), ("binoculars", 1000, 200, "LE RICERCHE"), ("letters75", 1420, 240, "")], "police"),
 7: ("L'FBI · 1962-1979 · SCHEMA", [("folder", 560, 220, "IL FASCICOLO"), ("magnifier", 1000, 200, "LE PISTE"), ("tide75", 1420, 240, "")], "expert"),
 8: ("1962-1963 · SCHEMA", [("rock75", 560, 260, ""), ("cost75", 1000, 240, ""), ("lock", 1420, 200, "LA CHIUSURA")], "police"),
 9: ("DOPO LA CHIUSURA · SCHEMA", [("ferry75", 560, 260, ""), ("clapper75", 1000, 240, ""), ("tide75", 1420, 240, "")], "man"),
 10: ("LE DOMANDE APERTE · SCHEMA", [("letter2013_75", 560, 260, ""), ("question75", 1000, 220, ""), ("photo75", 1420, 260, "")], "expert"),
 11: ("LA LEZIONE · SCHEMA", [("counts75", 560, 240, ""), ("magnifier", 1000, 200, "VERIFICARE"), ("rock75_nl", 1420, 240, "")], "expert"),
}

_deck = {}
def deck_img(n):
    """SCENOGRAFIA PRINCIPALE: sezione schematica dell'edificio delle celle e della riva; si riempie scena dopo scena"""
    if n in _deck: return _deck[n]
    W_, H_ = 1500, 620
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(H_):
        c = int(18 + 14 * y / H_); d.line([(0, y), (W_, y)], fill=(c, c + 4, c + 16, 255))
    f = font(OSW, 26, 700); fs_ = font(COURR, 20); RED_ = (200, 50, 40, 255); GOLD_ = (226, 182, 60, 255); PAP_ = (236, 226, 200, 255)
    # edificio
    d.rectangle([60, 150, 900, 540], fill=(150, 146, 136, 255), outline=(20, 18, 16, 255), width=3)
    d.polygon([(40, 150), (480, 70), (920, 150)], fill=(110, 106, 100, 255), outline=(20, 18, 16, 255))
    d.text((480, 120), "TETTO", font=f, fill=PAP_, anchor="mm")
    # blocco B: celle su due piani, corridoio di servizio dietro
    d.rectangle([120, 230, 660, 520], fill=(120, 118, 112, 255), outline=(20, 18, 16, 255), width=2)
    names = ["MORRIS", "WEST", "J. ANGLIN", "C. ANGLIN"]
    for j in range(4):
        x0 = 140 + j * 128
        d.rectangle([x0, 400, x0 + 110, 510], fill=(170, 166, 156, 255), outline=(20, 18, 16, 255), width=2)
        for b in range(5): d.line([(x0 + 10 + b * 22, 400), (x0 + 10 + b * 22, 510)], fill=(60, 64, 72, 255), width=3)
        d.text((x0 + 55, 388), names[j], font=font(OSW, 22, 700), fill=PAP_, anchor="mm")
        if n >= 2:
            d.rectangle([x0 + 80, 480, x0 + 104, 504], fill=(RED_ if not (j == 1 and n >= 6) else (90, 90, 96, 255)), outline=(20, 18, 16, 255), width=2)
    d.text((390, 250), "BLOCCO B", font=f, fill=PAP_, anchor="mm")
    if n >= 1:
        d.rectangle([680, 230, 760, 520], fill=(70, 70, 76, 255), outline=GOLD_, width=3)
        for x in (695, 720, 745): d.line([(x, 236), (x, 516)], fill=(140, 140, 146, 255), width=4)
        d.text((720, 545), "CORRIDOIO", font=font(OSW, 20, 700), fill=GOLD_, anchor="mm")
    if n >= 2:
        d.rectangle([200, 180, 560, 225], fill=(90, 80, 60, 255), outline=GOLD_, width=2)
        d.text((380, 202), "LABORATORIO NASCOSTO", font=font(OSW, 22, 700), fill=GOLD_, anchor="mm")
    if n >= 3:
        d.rectangle([450, 92, 510, 150], fill=(60, 60, 66, 255), outline=RED_, width=3)
        d.text((440, 98), "VENTILATORE", font=font(OSW, 20, 700), fill=RED_, anchor="rm")
    if n >= 4:
        pts = [(190, 480), (720, 480), (720, 205), (480, 150), (480, 92)]
        d.line(pts, fill=RED_, width=7, joint="curve")
    if n >= 5:
        d.line([(480, 92), (880, 150), (930, 150), (930, 540), (1000, 540)], fill=RED_, width=7, joint="curve")
        for x in (980, 1030):
            d.line([(x, 470), (x, 545)], fill=(170, 170, 176, 255), width=4)
            for y in (485, 505, 525): d.line([(x - 18, y), (x + 18, y)], fill=(170, 170, 176, 255), width=2)
        d.text((1005, 450), "RECINZIONI", font=font(OSW, 20, 700), fill=PAP_, anchor="mm")
    # riva e acqua
    d.polygon([(900, 545), (1180, 545), (1240, 580), (900, 580)], fill=(120, 108, 92, 255))
    d.rectangle([1180, 560, W_, H_], fill=(40, 80, 130, 255))
    d.rectangle([0, 580, 1180, H_], fill=(120, 108, 92, 255))
    if n >= 6:
        d.line([(1000, 540), (1180, 548)], fill=RED_, width=7)
        d.rounded_rectangle([1200, 545, 1330, 575], 14, fill=(214, 176, 60, 255), outline=(20, 18, 16, 255), width=2)
        d.line([(1340, 560), (1470, 470)], fill=GOLD_, width=5)
        d.polygon([(1470, 470), (1446, 474), (1460, 492)], fill=GOLD_)
        d.text((1390, 440), "ANGEL ISLAND?", font=font(OSW, 24, 700), fill=GOLD_, anchor="mm")
        st = stamp_img("WEST RESTA", size=30, rot=-6); place(im, st, (270, 560), "mm")
    d.text((W_ - 10, H_ - 12), "sezione schematica · non in scala · ricostruzione", font=fs_, fill=PAP_, anchor="rs")
    _deck[n] = im
    return im

def deck_el(sc, n, t0, t1):
    tit = {0: "IL BLOCCO B · SCHEMA", 1: "IL CORRIDOIO DI SERVIZIO", 2: "LE GRIGLIE E IL LABORATORIO", 3: "IL VENTILATORE SUL TETTO", 4: "LA SALITA", 5: "LA DISCESA E LE RECINZIONI", 6: "LA RIVA E LA ZATTERA"}.get(n, "SCHEMA")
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
    bg = make_bg(75).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = font(SERIF, 380, 700); d.text((70, 250), "50", font=f, fill=(230, 190, 40, 255), anchor="lm")
    im = rich_img("impermeabili,\n3 *spariti*", SERIF, 150, color=WHITE, lh=1.0)
    place(lay, im, (90, 470), "la")
    place(lay, fx.icon("raft75_nl", 760), (1480, 600), "mm")
    st2 = stamp_img("CASO 075", size=60, rot=-8); place(lay, st2, (1760, 80), "mm")
    f = font(OSW, 76, 700); s_ = "ALCATRAZ · 1962"; tw = tl(d, s_, f)
    d.rectangle([90, 880, 90 + tw + 60, 975], fill=(230, 190, 40, 255))
    d.text((120, 927), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1035), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
