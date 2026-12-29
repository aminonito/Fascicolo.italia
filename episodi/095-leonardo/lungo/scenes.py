import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "085-demara"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "084-christie"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "083-gand"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "042-cupido"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "082-madoff"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "081-corona"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "080-diari"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "079-hatton"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "086-codice"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "087-dome"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "088-humbert"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "089-goya"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "090-edalji"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "091-tiara"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "092-bakerstreet"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "093-law"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "094-leprince"))
from g95 import *
import g95, g94, g93, g92, g91, g90, g89, g88, g87, g86, g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WK = "Wikipedia"; AN = "The Art Newspaper"; IT = "Irish Times"; RT = "RTÉ"; NZ = "NZ Herald"; AB = "ABA Journal"; DM = "Scottish Daily Mail"; DB = "Daily Beast"; TM = "TIME"
SL = "Scottish Legal News"; ITV = "ITV"; NG = "National Galleries of Scotland"; AR = "Artribune"; ASM = "Archivio di Stato di Mantova"; TR = "Trizio"; SX = "Scottish Daily Express"; SC_ = "SCMP"; CD = "China Daily"; GEN = "storia generale"
_f = {0: [IT, AN, NZ, SL], 1: [GEN, ASM], 2: [ASM, TR, WK], 3: [WK, NG, AR, TR, TM], 4: [AN, IT, WK, SC_], 5: [IT, DM, SX, CD, SC_, WK], 6: [AN, SC_, DM, TM, RT],
      7: [NZ, DM, SL, AN], 8: [AN, RT, IT, SX, DM, WK], 9: [NZ, AB, AN, SL], 10: [SL, ITV, DM, WK], 11: [DB, NG, AR, SX], 12: [DM, DB, NZ, AB, WK], 13: [GEN, AN, AB], 14: []}
F = {k: "Fonti: " + " · ".join(v) for k, v in _f.items()}
F[14] = "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"

CHT = {1: "*Leonardo*\na Firenze", 2: "La *lettera*", 3: "Due *versioni*", 4: "Il *castello*", 5: "Il *27 agosto*", 6: "La *caccia*", 7: "La *trattativa*", 8: "*Glasgow*", 9: "Il *processo*", 10: "La *causa*", 11: "Il *ritorno*", 12: "Le *domande*", 13: "La *lezione*", 14: "Il *verdetto*"}
LASTCH = 14

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("CALUM JONES", "uomo di legge · assolto", "x"), ("ROBERT GRAHAM", "investigatore · assolto", "x"), ("JOHN DOYLE", "investigatore · assolto", "x"), ("MARSHALL RONALD", "avvocato · assolto", "x"), ("DAVID BOYCE", "uomo di legge · assolto", "x")]
BXY = [(330, 400), (760, 400), (1190, 400), (1600, 400), (330, 725), (760, 720), (1190, 725), (1600, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 1), (3, 0), (4, 3)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=230)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"boat75": "cutter85", "book78": "bookc85", "book81": "bookc85", "books84": "openbook", "car79": "car78", "cash80": "cash82", "clapper75": "film85", "commission81": "commission85",
         "diploma": "cert85", "fakepass": "dossier85", "flag74": "destroyer85", "hand80": "hand", "magazine": "weekly85", "magazine37": "weekly85", "medal": "medal0", "prison69": "cell", "hourglass78": "hourglass82", "phone84": "phone2",
         "screen82": "albo85", "ship81": "ship", "theater84": "theater", "treaty1947": "law", "tv80": "tv85", "uniform80": "uniform", "versions73": "versions83", "war84": "destroyer85",
         "globe84": "globe82", "lastletter83": "signal85", "drops": "pharm84", "door": "door78", "hammer": "gavel", "wallet": "wallet78", "police": "cops78", "register": "notebook46", "man": "person51", "suit": "person51b", "handshake": "shake", "money": "coin", "car": "jeep"}
def IC(n): return ALIAS.get(n, n)


def stage(sc, cmd, t0, t1, a, dur, i):
    h = SCENES_H[i][0]
    k, _, arg = cmd.partition(":"); p = arg.split("|") if arg else []
    if k == "wmap": k = "map"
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
        TL = ["1501: la lettera del frate", "1507: un quadretto a Blois?", "1767: la versione Buccleuch in Scozia", "27/8/2003: il furto a Drumlanrig", "2003-2007: nessuna traccia", "Luglio 2007: la trattativa", "4/10/2007: ritrovato a Glasgow", "2010: 5 imputati, tutti assolti", "2015: causa per il compenso respinta"]
        ICS = ["letter95", "madonna95_q", "drum95", "tourist95", "hour95", "sting95", "office95_raid", "gavel", "pound95"]
        if n <= 15:
            j0 = max(0, n - 5)
            sc.add(Check([(t0 - 5 if j < n - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(j0, n)], (200, 240), t0, t1, size=36, width=1140))
            sc.add(Icon(ICS[n - 1], (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        else:
            k_ = n - 20
            items = ["1501: Leonardo, la lettera del frate", "Due versioni: Buccleuch e Lansdowne", "27/8/2003: 2 finti turisti a Drumlanrig", "4/10/2007: ritrovato a Glasgow", "2010: 5 assolti · 2015: causa respinta", "Il furto: nessun condannato"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1060))
            ics = ["letter95", "madonna95_two", "tourist95", "office95_raid", "gavel", "tourist95_q"]
            sc.add(Icon(ics[k_ - 1], (1620, 560), t0 + 0.5, t1, size=260, label=None), "pop")
    elif k == "board":
        sc.add(board_el(int(p[0]), t0, t1))
    elif k == "crowd":
        sc.add(Crowd((200, 420, 1720, 860), 26, t0, t1, s=0.42, seed=i))
    elif k == "tl":
        evs = [e.split("|") for e in arg.split(";")]
        sc.add(Timeline(300, 1620, 600, [dict(top=e[0], bottom=e[1], t=t0 + 0.3 + 0.6 * j, hl=(j == len(evs) - 1)) for j, e in enumerate(evs)], t0, t1, size=46))
    elif k == "court":
        sc.add(Icon("gavel", (960, 470), t0, t1, size=380, label=arg), "pop")
        sc.add(Figure([(t0, 1420, FY)], t0 + 0.3, t1, kind="judge", s=0.9, flip=-1), "pop")
    elif k == "bars":
        vals = [(p[2 * j], float(p[2 * j + 1])) for j in range(len(p) // 2)]; mx = max(v for _, v in vals)
        gap = 150 if len(vals) <= 3 else 120
        for j, (lab, v) in enumerate(vals):
            y = 420 + j * gap
            sc.add(Text(lab, (300, y - 40), t0 + 0.2 * j, t1, size=40, fnt=OSW, color=GOLD))
            sc.add(Bar(300, y + 20, 1300, 60, [(t0 + 0.2 * j, 0.0), (t0 + 0.2 * j + 0.8, v / mx)], t0 + 0.2 * j, t1, color=(RED if j == len(vals) - 1 else (90, 110, 160))))
            sc.add(Text((f"{v:,.0f}".replace(",", ".") if float(v).is_integer() else f"{v:.1f}".replace(".", ",")), (1660, y + 20), t0 + 0.2 * j + 0.8, t1, size=56, fnt=OSW, color=WHITE, anchor="lm"))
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
        sc.add(Icon("madonna95", (960, 560), t0, t1, size=520, label=None), "paper")
        sc.add(Stamp("CASO 095", (1240, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "sec":
        sc.add(Img(sec95_img(int(arg)), (960, 570), t0, t1, anim="drop", rot=0), "paper")
    elif k == "map2":
        q = arg.split(">")
        sc.add(Img(lmap_img(q, q), (960, 560), t0, t1, anim="drop", rot=0), "paper")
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
    span_x = max(0.03, (max(los) - min(los)) * k * 1.5 + 0.012); span_y = max(0.02, (max(las) - min(las)) * 1.5 + 0.008)
    sc_ = min((W_ - 200) / span_x, (H_ - 160) / span_y)
    def P(q):
        lo, la = WPL[q]; return (W_ / 2 + (lo - cx) * k * sc_, H_ / 2 - (la - cy) * sc_)
    for gx in range(0, W_, 70): d.line([(gx, 0), (gx, H_)], fill=(38, 43, 50, 255))
    for gy in range(0, H_, 70): d.line([(0, gy), (W_, gy)], fill=(38, 43, 50, 255))
    km = 0.5 if span_x * 111 < 6 else 10 if span_x * 111 < 80 else (50 if span_x * 111 < 600 else (500 if span_x * 111 < 3000 else 1000)); px = km / 111 * sc_
    d.line([(40, H_ - 40), (40 + px, H_ - 40)], fill=(200, 190, 170, 255), width=4)
    d.text((40, H_ - 48), (f"{km} km circa" if km >= 1 else "500 m circa"), font=font(COURR, 22), fill=(200, 190, 170, 255), anchor="ls")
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
 1: ("FIRENZE · 1500-1501 · SCHEMA", [("leo95", 560, 260, ""), ("geometry95", 1000, 240, ""), ("isabella95", 1420, 250, "")], "none"),
 2: ("FIRENZE · 14 APRILE 1501 · SCHEMA", [("friar95", 560, 260, ""), ("letter95", 1000, 250, ""), ("madonna95", 1420, 240, "")], "none"),
 3: ("DUE VERSIONI · SCHEMA", [("madonna95", 560, 240, ""), ("yarn95", 1000, 240, ""), ("madonna95_q", 1420, 240, "")], "expert"),
 4: ("DRUMLANRIG · SCOZIA · SCHEMA", [("drum95", 560, 260, ""), ("stair95", 1000, 250, ""), ("duke95", 1420, 250, "")], "none"),
 6: ("LA CACCIA · 2003-2007 · SCHEMA", [("police84", 560, 250, ""), ("tv95", 1000, 240, ""), ("insur95", 1420, 240, "")], "none"),
 7: ("LA TRATTATIVA · 2007 · SCHEMA", [("lawyer83", 560, 250, ""), ("sting95", 1000, 250, ""), ("detective83", 1420, 240, "")], "none"),
 8: ("GLASGOW · 4 OTTOBRE 2007 · SCHEMA", [("office95", 560, 260, ""), ("office95_raid", 1000, 260, ""), ("madonna95", 1420, 240, "")], "police"),
 9: ("EDIMBURGO · 2010 · SCHEMA", [("jury95", 560, 260, ""), ("gavel", 1000, 240, ""), ("lawyer83", 1420, 240, "")], "judge"),
 10: ("CORTE DI SESSIONE · 2014-2015 · SCHEMA", [("lawyer83", 560, 250, ""), ("pound95", 1000, 240, ""), ("duke95", 1420, 240, "")], "judge"),
 11: ("EDIMBURGO E NEW YORK · SCHEMA", [("gallery95", 560, 260, ""), ("madonna95_two", 1000, 260, ""), ("museum", 1420, 240, "")], "none"),
 12: ("LE DOMANDE APERTE · SCHEMA", [("tourist95_q", 560, 260, ""), ("crate95", 1000, 240, ""), ("madonna95_q", 1420, 240, "")], "expert"),
 13: ("LA LEZIONE · SCHEMA", [("gilt78_empty", 560, 250, ""), ("lock", 1000, 220, ""), ("gavel", 1420, 240, "")], "none"),
}

def sec95_img(n, W_=1400, H_=640):
    """scenografia principale: Drumlanrig il 27/8/2003, pianta semplificata che si arricchisce (schema, non in scala)"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fo = font(OSW, 30, 700); fs = font(COURR, 22); fb = font(OSW, 40, 700)
    GL = (226, 182, 60, 255); PA = (236, 226, 200, 255); RR = (200, 50, 40, 255); DIM = (150, 140, 120, 255)
    # castello (pianta a quadrato con torri)
    X0, Y0, X1, Y1 = 120, 120, 620, 520
    d.rectangle([X0, Y0, X1, Y1], fill=(120, 80, 70, 255), outline=(20, 18, 16, 255), width=4)
    d.rectangle([X0 + 90, Y0 + 90, X1 - 90, Y1 - 90], fill=(60, 70, 60, 255), outline=(20, 18, 16, 255), width=3)
    for (x, y) in ((X0, Y0), (X1, Y0), (X0, Y1), (X1, Y1)):
        d.rectangle([x - 34, y - 34, x + 34, y + 34], fill=(140, 90, 80, 255), outline=(20, 18, 16, 255), width=3)
    d.text(((X0 + X1) / 2, Y0 - 50), "IL CASTELLO", font=fb, fill=PA, anchor="mm")
    ent = ((X0 + X1) / 2, Y1); stair = (X1 - 45, Y0 + 200); win = (X1, Y0 + 300)
    d.rectangle([ent[0] - 30, Y1 - 10, ent[0] + 30, Y1 + 10], fill=GL)
    d.text((ent[0], Y1 + 30), "INGRESSO", font=fo, fill=PA, anchor="ma")
    # esterno: strada e bosco
    d.line([(X1 + 60, 560), (1000, 520), (1250, 380), (1360, 200)], fill=(90, 86, 80, 255), width=18)
    for (x, y) in ((1120, 230), (1180, 280), (1250, 240), (1300, 300), (1060, 300)):
        d.polygon([(x - 26, y + 40), (x, y - 30), (x + 26, y + 40)], fill=(40, 80, 50, 255), outline=(20, 18, 16, 255))
    d.text((1190, 130), "BOSCO · CIRCA 3 KM", font=fo, fill=DIM, anchor="mm")
    col = lambda k: RR if k == n else GL
    if n >= 1:
        d.line([ent, ((X0 + X1) / 2, Y1 - 60), (X0 + 60, Y1 - 60), (X0 + 60, Y0 + 50), stair], fill=col(1), width=6)
        d.text(((X0 + X1) / 2 - 10, 400), "1 · IL GIRO CON LA GUIDA", font=fo, fill=col(1), anchor="mm")
    if n >= 2:
        d.rectangle([stair[0] - 30, stair[1] - 40, stair[0] + 30, stair[1] + 40], fill=(150, 110, 80, 255), outline=col(2), width=5)
        d.text((stair[0] - 40, stair[1] - 60), "2 · LA SCALINATA", font=fo, fill=col(2), anchor="rs")
    if n >= 3:
        d.rectangle([stair[0] - 12, stair[1] - 22, stair[0] + 12, stair[1] + 2], outline=GL, width=4)
        d.text(((X0 + X1) / 2 - 10, 340), "3 · IL QUADRO STACCATO", font=fo, fill=col(3), anchor="mm")
    if n >= 4:
        d.line([stair, win, (X1 + 70, win[1] + 60)], fill=col(4), width=6)
        d.rectangle([win[0] - 8, win[1] - 26, win[0] + 8, win[1] + 26], fill=(150, 190, 220, 255))
        d.text((X1 + 60, win[1] - 40), "4 · LA FINESTRA", font=fo, fill=col(4), anchor="la")
    if n >= 5:
        d.line([(X1 + 70, win[1] + 60), (X1 + 70, 560), (1000, 520), (1250, 380)], fill=col(5), width=6)
        d.rounded_rectangle([960, 490, 1040, 530], 8, fill=(236, 236, 232, 255), outline=(20, 18, 16, 255), width=3)
        d.text((820, 505), "5 · LA GOLF BIANCA", font=fo, fill=col(5), anchor="mm")
    if n >= 6:
        d.text((1380, 548), "6 · AUTO LASCIATA, CAMBIO DI MEZZO", font=fo, fill=col(6), anchor="rm")
        d.text((1300, 200), "?", font=font(OSW, 110, 700), fill=RR, anchor="mm")
    if n >= 7:
        d.rectangle([700, 40, W_ - 30, 110], fill=(20, 18, 16, 230))
        d.text((W_ - 50, 75), "4 ANNI DOPO: RITROVATO A GLASGOW", font=fb, fill=RR, anchor="rm")
    d.text((20, 20), "DRUMLANRIG · 27 AGOSTO 2003 · SCHEMA", font=font(OSW, 28, 700), fill=GL, anchor="la")
    d.text((W_ - 20, H_ - 16), "pianta semplificata · non in scala · percorso ricostruito dalle cronache", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im

def plan91_img(n):
    """scenografia ricorrente: la tiara come schema, con le note che si aggiungono capitolo dopo capitolo (non in scala, ricostruzione)"""
    W_, H_ = 1400, 640
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    key = {1: "tiara91", 2: "tiara91", 3: "tiara91", 4: "tiara91", 5: "tiara91", 6: "tiara91_parts", 7: "tiara91_dent", 8: "tiara91_shine", 9: "tiara91_x"}[n]
    ti = spic91(key, 560); im.alpha_composite(ti, (40, 50))
    fo = font(OSW, 32, 700); fs = font(COURR, 22)
    notes = [(1, 130, "FORMA: CUPOLA APPUNTITA, CIRCA 18 CM"), (2, 190, "IN ALTO: SERPENTE A SPIRALE"), (3, 250, "FASCIA GRANDE: SCENE DELL'ILIADE"),
             (4, 310, "FASCIA BASSA: VITA DEGLI SCITI"), (5, 370, "BORDO: ISCRIZIONE IN GRECO"), (6, 430, "TRE PEZZI SALDATI (1903)"),
             (7, 490, "AMMACCATURE SOLO DOVE NON CONTA"), (8, 550, "NIENTE PATINA · ATTREZZI MODERNI"), (9, 610, "1903: UN PEZZO RIFATTO A PARIGI")]
    anc = {1: (330, 100), 2: (330, 150), 3: (340, 260), 4: (340, 380), 5: (330, 470), 6: (440, 300), 7: (420, 420), 8: (250, 250), 9: (330, 330)}
    for (k, y, txt) in notes:
        if k > n: continue
        col = GOLD + (255,) if k == n else (200, 190, 170, 255)
        ax, ay = anc[k]
        d.line([(ax, ay), (650, y - 12)], fill=(col if k == n else (90, 86, 80, 255)), width=(4 if k == n else 2))
        d.ellipse([ax - 7, ay - 7, ax + 7, ay + 7], fill=col)
        d.text((660, y - 12), txt, font=fo, fill=col, anchor="lm")
    d.text((20, 20), "SCHEMA · NON IN SCALA · RICOSTRUZIONE", font=font(OSW, 28, 700), fill=GOLD + (255,), anchor="la")
    return im

def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
        if ic == "crowd":
            sc.add(Crowd((780, 470, 1220, 760), 10, t0, t1, s=0.4, seed=n)); k += 1; continue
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
            if act and act[-1][1].split(":")[0] in ("pl", "sec", "plan", "sec", "card", "board", "check", "news", "doc", "map", "lmap", "bars", "tl"): continue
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
    bg = make_bg(95).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("2 finti\nturisti e un\n*Leonardo*", SERIF, 150, color=WHITE, lh=1.0)
    place(lay, im, (90, 170), "la")
    d.rectangle([1100, 90, 1830, 860], fill=(20, 18, 16, 255))
    ti = spic95("madonna95", 760); place(lay, ti, (1465, 470), "mm")
    st2 = stamp_img("CASO 095", size=60, rot=-8); place(lay, st2, (1760, 100), "mm")
    st3 = stamp_img("RUBATO", size=90, rot=-12); place(lay, st3, (1600, 640), "mm")
    f = font(OSW, 66, 700); s_ = "SPARITO PER 4 ANNI"; tw = tl(d, s_, f)
    d.rectangle([90, 880, 90 + tw + 60, 975], fill=(230, 190, 40, 255))
    d.text((120, 927), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1035), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
