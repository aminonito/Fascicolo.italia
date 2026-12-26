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
from g88 import *
import g88, g87, g86, g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WK = "Wikipedia"; AO = "Atlas Obscura (2019)"; EP = "Edwardian Promenade"; SP = "The Spectator (1902-1903)"; AS = "Auckland Star (1902)"; KB = "Konbini (2022)"
MS = "M. Smith, Cambridge (2025)"; AN = "Assemblée nationale"; PZ = "M. Puzzo, RHFD (1988)"; CC = "Criminocorpus"; GEN = "storia generale"
_f = {0: [AO, WK, MS, AN, SP], 1: [GEN, WK, MS], 2: [WK, AO, EP, KB, SP], 3: [PZ, AN, WK, KB, EP, SP], 4: [WK, AO, EP, MS, SP, CC], 5: [AO, KB, MS, EP, WK],
      6: [SP, EP, KB, MS, AN, WK], 7: [WK, EP, MS, SP, AO, KB], 8: [WK, EP, SP, KB, MS, AO], 9: [AN, KB, MS, AS, AO, SP, EP, WK], 10: [AN, WK, MS, AO, CC, EP],
      11: [AN, KB, SP, MS, WK, EP, AO], 12: [AO, MS, WK, EP, AN, KB], 13: [MS, WK, EP, AO, KB, AN], 14: [GEN, MS], 15: []}
F = {k: "Fonti: " + " · ".join(v) for k, v in _f.items()}
F[15] = "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"

CHT = {1: "La Francia\ndei *milioni*", 2: "La ragazza\ndi *Tolosa*", 3: "La famiglia\n*Humbert*", 4: "L'americano\ndel *treno*", 5: "La *cassaforte*", 6: "La vita da\n*milionari*", 7: "I nipoti\n*Crawford*", 8: "Le prime\n*crepe*", 9: "Il *9 maggio*\n1902", 10: "La fuga\na *Madrid*", 11: "Il *processo*", 12: "Dopo la\n*cassaforte*", 13: "Le domande\n*aperte*", 14: "La *lezione*", 15: "Il *verdetto*"}
LASTCH = 15

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("THÉRÈSE DAURIGNAC", "nata nel 1856", "x"), ("ROMAIN DAURIGNAC", "fratello", "x"), ("ÉMILE DAURIGNAC", "fratello", "x"), ("MARIE DAURIGNAC", "sorella minore", "x"),
         ("GUSTAVE HUMBERT", "ministro nel 1882", "x"), ("FRÉDÉRIC HUMBERT", "il marito", "x"), ("«R. H. CRAWFORD»", "mai esistito", "x")]
BXY = [(330, 400), (760, 400), (1190, 400), (1600, 400), (330, 725), (760, 720), (1190, 725), (1600, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 0), (3, 0), (4, 5), (5, 0), (6, 0)]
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
        TL = ["1856: Thérèse Daurignac, vicino a Tolosa", "I primi castelli inventati", "Sposa il figlio di un futuro ministro", "1879: il milionario del treno", "100 milioni e due testamenti",
              "La cassaforte sigillata e i prestiti", "Vent'anni di cause con i finti nipoti", "1883-1901: i dubbi e le cause", "9 maggio 1902: la cassaforte è vuota",
              "21 dicembre 1902: arresto a Madrid", "1903: cinque anni di condanna", "Un finale che nessuno conosce"]
        ICS = ["therese88", "chateau88", "couple88", "train88", "will88_two", "safe88_seal", "nephews88", "matin88", "safe88_open", "handcuffs", "gavel", "therese88_q"]
        if n <= 15:
            j0 = max(0, n - 5)
            sc.add(Check([(t0 - 5 if j < n - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(j0, n)], (200, 240), t0, t1, size=36, width=1140))
            sc.add(Icon(ICS[n - 1], (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        else:
            k_ = n - 20
            items = ["Thérèse sposa il figlio di un ministro", "Inventa Crawford e 100 milioni", "20 anni di prestiti sulla cassaforte", "9 maggio 1902: l'eredità non c'è", "Madrid, poi 5 anni di condanna", "Cifre e finale: versioni diverse"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1060))
            ics = ["couple88", "crawford88", "safe88_seal", "safe88_open", "gavel", "versions83"]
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
        sc.add(Icon("safe88_seal", (960, 560), t0, t1, size=520, label=None), "paper")
        sc.add(Stamp("CASO 088", (1240, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "pl":
        sc.add(Img(plan88_img(int(arg)), (960, 570), t0, t1, anim="drop", rot=0), "paper")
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
 1: ("PARIGI · FINE OTTOCENTO · SCHEMA", [("eiffel", 560, 260, ""), ("bank69", 1000, 250, ""), ("rente88", 1420, 240, "")], "none"),
 2: ("TOLOSA · 1856 · SCHEMA", [("house", 560, 240, ""), ("therese88", 1000, 260, ""), ("chateau88", 1420, 240, "")], "worker"),
 3: ("GLI HUMBERT · TOLOSA-PARIGI · SCHEMA", [("university", 560, 240, ""), ("law", 1000, 240, ""), ("couple88", 1420, 240, "")], "suit"),
 4: ("1879-1881 · IL RACCONTO DI THÉRÈSE · SCHEMA", [("train88", 560, 260, ""), ("crawford88", 1000, 260, ""), ("will88_two", 1420, 240, "")], "none"),
 5: ("AVENUE DE LA GRANDE-ARMÉE · SCHEMA", [("hotel88", 560, 250, ""), ("safe88_seal", 1000, 260, ""), ("lenders88", 1420, 240, "")], "none"),
 6: ("LA VITA DA MILIONARI · SCHEMA", [("chateau88", 560, 250, ""), ("yacht88", 1000, 240, ""), ("jewels", 1420, 240, "")], "none"),
 7: ("LA CAUSA INFINITA · SCHEMA", [("nephews88", 560, 250, ""), ("court88", 1000, 250, ""), ("rente88", 1420, 240, "")], "judge"),
 8: ("1883-1901 · I DUBBI · SCHEMA", [("matin88", 560, 250, ""), ("magnifier", 1000, 240, ""), ("lenders88", 1420, 240, "")], "suit"),
 9: ("PARIGI · MAGGIO 1902 · SCHEMA", [("hotel88", 560, 250, ""), ("safe88_open", 1000, 260, ""), ("crowd", 0, 0, "")], "police"),
 10: ("LA FUGA · 1902 · SCHEMA", [("suitcase88", 560, 240, ""), ("train88", 1000, 250, ""), ("handcuffs", 1420, 240, "")], "police"),
 11: ("CORTE D'ASSISE · AGOSTO 1903 · SCHEMA", [("court88", 560, 250, ""), ("jury", 1000, 250, ""), ("gavel", 1420, 240, "")], "judge"),
 12: ("DOPO IL 1903 · SCHEMA", [("prison82", 560, 240, ""), ("therese88_q", 1000, 250, ""), ("song88", 1420, 240, "")], "none"),
 13: ("LE DOMANDE APERTE · SCHEMA", [("question81", 560, 240, ""), ("safe88_q", 1000, 250, ""), ("versions83", 1420, 240, "")], "expert"),
 14: ("LA LEZIONE · SCHEMA", [("magnifier", 560, 240, ""), ("safe88_seal", 1000, 240, ""), ("envelope", 1420, 240, "")], "none"),
}

def plan88_img(n):
    """schema del meccanismo: eredità -> cassaforte <- causa, creditori -> prestiti. n = passo evidenziato"""
    W_, H_ = 1400, 640
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fo = font(OSW, 30, 700); fs = font(COURR, 22)
    def box(x, y, w, h, t, on, col=(60, 66, 76, 255)):
        d.rectangle([x - w // 2, y - h // 2, x + w // 2, y + h // 2], fill=(col if on else (44, 48, 56, 255)), outline=((230, 190, 60, 255) if on else (90, 90, 90, 255)), width=4)
        d.multiline_text((x, y), t, font=fo, fill=(WHITE + (255,)) if on else (130, 130, 130, 255), anchor="mm", align="center")
    def arr(p, q, on, lab=""):
        col = RED + (255,) if on else (90, 90, 90, 255)
        d.line([p, q], fill=col, width=7 if on else 4)
        ang = math.atan2(q[1] - p[1], q[0] - p[0])
        d.polygon([q, (q[0] - 22 * math.cos(ang - .4), q[1] - 22 * math.sin(ang - .4)), (q[0] - 22 * math.cos(ang + .4), q[1] - 22 * math.sin(ang + .4))], fill=col)
        if lab: d.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 24), lab, font=fs, fill=col, anchor="mm")
    sf = spic88("safe88_open" if n >= 7 else "safe88_seal", 260); im.alpha_composite(sf, (570, 170))
    box(230, 320, 300, 130, "EREDITÀ\n«CRAWFORD»", n >= 1)
    arr((380, 320), (580, 320), n >= 1, "100 MLN?")
    box(700, 90, 360, 90, "LA CAUSA · 20 ANNI", n >= 4, (90, 60, 50, 255))
    arr((700, 135), (700, 175), n >= 4)
    box(1170, 320, 300, 130, "CREDITORI\nBANCHIERI", n >= 2)
    arr((1020, 290), (830, 290), n >= 2, "PRESTITI")
    box(1170, 530, 300, 100, "RENTE VIAGÈRE", n >= 5)
    arr((1020, 530), (830, 450), n >= 5)
    box(230, 530, 300, 100, "«NIPOTI» =\nFRATELLI", n >= 6, (110, 40, 40, 255))
    arr((380, 520), (580, 450), n >= 6)
    if n >= 3:
        d.text((700, 470), "THÉRÈSE INCASSA", font=fo, fill=GOLD + (255,), anchor="mm")
    if n >= 7:
        d.text((700, 520), "LA CASSAFORTE È VUOTA", font=font(OSW, 40, 700), fill=RED + (255,), anchor="mm")
    if n >= 8:
        d.text((700, 580), "PRESTITI TOTALI: DA 20 A 250 MILIONI (STIME)", font=fo, fill=WHITE + (255,), anchor="mm")
    labs = {1: "1 · L'EREDITÀ BLOCCATA", 2: "2 · I PRESTITI", 3: "3 · CHI INCASSA", 4: "4 · LA CAUSA CHE NON FINISCE", 5: "5 · DENARO NUOVO", 6: "6 · I FINTI NIPOTI", 7: "7 · 9 MAGGIO 1902", 8: "8 · IL CONTO"}
    d.text((W_ - 20, 20), labs.get(n, ""), font=font(OSW, 36, 700), fill=GOLD + (255,), anchor="ra")
    d.text((20, H_ - 14), "schema semplificato · ricostruzione a scopo divulgativo", font=fs, fill=(170, 160, 140, 255), anchor="ls")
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
            if act and act[-1][1].split(":")[0] in ("pl", "plan", "sec", "card", "board", "check", "news", "doc", "map", "lmap", "bars", "tl"): continue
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
    bg = make_bg(88).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("La cassaforte\nera *vuota*", SERIF, 150, color=WHITE, lh=1.0)
    place(lay, im, (90, 200), "la")
    d.rectangle([1060, 150, 1820, 810], fill=(20, 18, 16, 255))
    d.text((1440, 250), "100 MLN", font=font(OSW, 170, 700), fill=(226, 182, 60, 255), anchor="mm")
    place(lay, spic88("safe88_open", 420), (1440, 600), "mm")
    st2 = stamp_img("CASO 088", size=60, rot=-8); place(lay, st2, (1760, 100), "mm")
    f = font(OSW, 66, 700); s_ = "L'EREDITÀ CHE NON ESISTEVA · 1902"; tw = tl(d, s_, f)
    d.rectangle([90, 880, 90 + tw + 60, 975], fill=(230, 190, 40, 255))
    d.text((120, 927), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1035), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
