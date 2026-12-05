import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g47 import *
import g47, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WIK = "Wikipedia (Obelisk of Axum)"; MAE = "Farnesina (From Italy to Ethiopia)"; UNE = "UNESCO (schede 2007-2009)"; UNN = "UNESCO / UN News (2005-2008)"
AFP = "AFP/Al Jazeera (2005)"; UPI = "UPI (2005)"; AP = "AP (Gulf News, NBC, 2005)"; ARC = "Archaeology (2005)"; TAN = "The Art Newspaper (1992, 1997)"; HW = "History Workshop (2021)"
TRE = "Trattato di pace (1947, art. 37)"; WH = "World History Encyclopedia"; EBS = "EBSCO"; FMC = "Ministère de la Culture (Aksum)"; WKA = "Wikipedia (Kingdom of Aksum)"; CGU = "Claremont CPDR"
F = {0: "Fonti: " + " · ".join([TRE, WIK, AFP, UPI, UNE, HW]),
     1: "Fonti: " + " · ".join([WH, WKA, EBS, FMC, UNE]),
     2: "Fonti: " + " · ".join([EBS, FMC, WH, WKA, MAE, UNE, AP, HW]),
     3: "Fonti: " + " · ".join([TAN, HW, AFP, AP, UNE, WIK]),
     4: "Fonti: " + " · ".join([WIK, HW, AP, AFP, MAE]),
     5: "Fonti: " + " · ".join([WIK, TAN, HW, AP, MAE]),
     6: "Fonti: " + " · ".join([TRE, TAN, HW]),
     7: "Fonti: " + " · ".join([UNE, HW, TAN, WIK, MAE, ARC]),
     8: "Fonti: " + " · ".join([WIK, ARC, HW, AP, MAE, UNE]),
     9: "Fonti: " + " · ".join([MAE, ARC, WIK, AFP, UPI, UNN]),
     10: "Fonti: " + " · ".join([AFP, UPI, AP, MAE, WIK, HW, UNE, ARC]),
     11: "Fonti: " + " · ".join([UNE, UNN, MAE, WIK]),
     12: "Fonti: archivio Fascicolo Italia (casi 019, 024, 036: Trafficking Culture, Regione Siciliana, CEDU, Getty) · " + TRE,
     13: "Fonti: " + " · ".join([HW, MAE, UNE, WIK, AFP, AP, TAN]),
     14: "Fonti: ricostruzione divulgativa · " + " · ".join([UNE, "Convenzione UNESCO 1970", "D.lgs. 42/2004"]),
     15: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "*Axum*", 2: "La *stele*", 3: "La *presa*", 4: "Il *viaggio*", 5: "Roma,\n*1937*", 6: "Il *trattato*", 7: "L'*attesa*",
       8: "Il *fulmine*", 9: "Il *problema*", 10: "Il ponte\n*aereo*", 11: "Di nuovo\n*in piedi*", 12: "Le altre\n*restituzioni*", 13: "Le domande\n*aperte*", 14: "La *lezione*", 15: "Il *verdetto*"}
LASTCH = 15

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("LA STELE 2", "Axum · III-IV sec.", "x"), ("HAILÉ SELASSIÉ", "imperatore d'Etiopia", "x"),
         ("LATTANZI", "impresa · Roma", "x"), ("GIORGIO CROCI", "ingegnere · La Sapienza", "x"),
         ("TESHOME TOGA", "ministro · 2005", "x"), ("UNESCO", "guida la rierezione", "x")]
BXY = [(420, 360), (960, 345), (1500, 360), (420, 690), (960, 700), (1500, 690)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (1, 2), (0, 3), (0, 4), (4, 5), (5, 1)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=250)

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
    elif k == "map" and all(12.0 <= WPL[q][0] <= 16.0 and 36.4 <= WPL[q][1] <= 38.5 for q in ((p[2].split(",") if len(p) > 2 and p[2] else [p[0]]))):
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
        n = int(p[0]); items = ["Le promesse scritte si mantengono", "Restituire si può", "Documentare tutto", "Ogni opera ha il suo luogo", "Provenienza: chiedi i documenti"]
        sc.add(Check([(t0 - 5 if j < n - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(max(1, n))] if n else [(t0, "Cinque idee")], (500, 300), t0, t1, size=40, width=920))
    elif k == "check2":
        n = int(p[0]); items = ["Un uomo sparito", "Tracce di sangue e un berretto", "Nessun testimone del delitto", "Nessun corpo", "Vestiti macchiati e una perizia"]
        sc.add(Pill("CHE COSA SAPPIAMO", (960, 250), t0, t1, size=40, accent=True))
        sc.add(Check([(t0 - 5 if j < n else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(n + 1)], (560, 330), t0, t1, size=42, width=820))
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
        sc.add(Img(cover_folder47(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 047", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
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
    d.text((20, 16), "SICILIA SUD-ORIENTALE · SCHEMA", font=font(OSW, 30, 700), fill=GOLD + (255,), anchor="la")
    return im

SETS = {
 0: ("IL FASCICOLO · AXUM-ROMA-AXUM · SCHEMA", [("obelisk", 560, 320, "LA STELE"), ("treaty1947", 1000, 280, "LA PROMESSA"), ("plane", 1420, 260, "IL RITORNO")], "man"),
 1: ("AXUM · L'ALTOPIANO · SCHEMA", [("highland", 560, 300, "L'ALTOPIANO"), ("stelefield", 1000, 300, "IL REGNO"), ("coinax", 1420, 230, "LE MONETE")], "worker"),
 2: ("IL CAMPO DELLE STELE · SCHEMA", [("stelefield", 560, 320, "LE STELE"), ("obelisk_big", 1000, 320, "LA STELE 2"), ("corridor", 1420, 230, "LE TOMBE")], "expert"),
 3: ("1935-1937 · SCHEMA", [("obelisk_pieces", 560, 300, "A TERRA"), ("medal0", 1000, 260, "UN TROFEO"), ("truck", 1420, 260, "LA PARTENZA")], "police"),
 4: ("AXUM › MASSAUA › NAPOLI › ROMA · SCHEMA", [("truck", 560, 280, "I CAMION"), ("steamer", 1000, 300, "LA NAVE"), ("pipes", 1420, 230, "LE BARRE")], "worker"),
 5: ("ROMA · PORTA CAPENA · SCHEMA", [("obelisk_rome", 560, 330, "LA PIAZZA"), ("palazzo44", 1000, 280, "IL MINISTERO"), ("column", 1420, 240, "IL CIRCO MASSIMO")], "man"),
 6: ("PARIGI · 1947 · SCHEMA", [("treaty1947", 560, 320, "IL TRATTATO"), ("calendar", 1000, 260, "18 MESI"), ("stopwatch", 1420, 240, "IL RITARDO")], "suit"),
 7: ("DECENNI DI ATTESA · SCHEMA", [("obelisk_rome", 560, 300, "ANCORA A ROMA"), ("envelope", 1000, 260, "LE RICHIESTE"), ("crowd", 0, 0, "")], "man"),
 8: ("ROMA · 2002-2004 · SCHEMA", [("lightning", 560, 300, "IL FULMINE"), ("scaffold_man", 1000, 280, "LO SMONTAGGIO"), ("obelisk_pieces", 1420, 260, "TRE BLOCCHI")], "worker"),
 9: ("IL PROBLEMA · SCHEMA", [("steamer", 560, 260, "LA NAVE? NO"), ("runway", 1000, 300, "LA PISTA"), ("plane", 1420, 260, "L'AEREO")], "expert"),
 10: ("AXUM · APRILE 2005 · SCHEMA", [("plane", 560, 300, "IL VOLO"), ("plane_cargo", 1000, 300, "IL CARICO"), ("truck", 1420, 240, "IL CAMION")], "guard"),
 11: ("AXUM · 2007-2008 · SCHEMA", [("towercrane", 560, 330, "LA TORRE"), ("kevlar", 1000, 260, "LE BARRE"), ("obelisk", 1420, 300, "IN PIEDI")], "worker"),
 15: ("LE ALTRE RESTITUZIONI · SCHEMA", [("cup45", 560, 260, "EUFRONIO"), ("goddess", 1000, 300, "MORGANTINA"), ("goddess3", 1420, 260, "L'ATLETA")], "expert"),
 12: ("IL FASCICOLO APERTO · SCHEMA", [("question", 560, 300, "LE DOMANDE"), ("obelisk_pieces", 1000, 280, "I PEZZI"), ("folder", 1420, 250, "LE FONTI")], "expert"),
 13: ("LA LEZIONE · SCHEMA", [("treaty1947", 560, 300, "LE PROMESSE"), ("towercrane", 1000, 300, "LA TECNICA"), ("folder", 1420, 250, "I DOCUMENTI")], "man"),
 14: ("IL VERDETTO · SCHEMA", [("obelisk", 560, 320, "LA STELE"), ("plane", 1000, 280, "IL RITORNO"), ("question", 1420, 250, "LA TUA OPINIONE")], "judge"),
}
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
    sc.footer = F[h] + (" · documenti e schemi ricostruiti" if h not in (14, 15) else "")
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(47).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("L'obelisco\n*promesso*", SERIF, 200, color=WHITE, lh=1.0)
    place(lay, im, (90, 140), "la")
    place(lay, fx.icon("obelisk", 700), (1500, 420), "mm")
    f2 = font(OSW, 250, 700)
    d.text((1430, 820), "58 ANNI", font=f2, fill=GOLD + (255,), anchor="mm", stroke_width=14, stroke_fill=(20, 18, 16, 255))
    st2 = stamp_img("CASO 047", size=60, rot=-8); place(lay, st2, (1760, 110), "mm")
    f = font(OSW, 96, 700); s_ = "ROMA › AXUM"; tw = tl(d, s_, f)
    d.rectangle([90, 640, 90 + tw + 60, 775], fill=(230, 190, 40, 255))
    d.text((120, 708), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
